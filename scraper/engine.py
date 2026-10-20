"""
Bharat Job Portal - Multi-threaded Scraping Engine
Handles concurrency, error recovery, saving structured JSON datasets, and master indexing.
"""

import os
import json
import time
import random
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

from scraper.config import CATEGORIES, USER_AGENTS, DEFAULT_HEADERS
from scraper.parser import parse_post_details

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")

class BharatJobEngine:
    def __init__(self, max_workers: int = 5, request_delay: float = 0.4):
        self.max_workers = max_workers
        self.request_delay = request_delay
        self.session = requests.Session()

    def _get_headers(self):
        headers = DEFAULT_HEADERS.copy()
        headers["User-Agent"] = random.choice(USER_AGENTS)
        return headers

    def fetch_url(self, url: str, retries: int = 3) -> str:
        for attempt in range(retries):
            try:
                time.sleep(self.request_delay + random.uniform(0.1, 0.3))
                resp = self.session.get(url, headers=self._get_headers(), timeout=15)
                if resp.status_code == 200:
                    return resp.text
            except Exception as e:
                if attempt == retries - 1:
                    print(f"[-] Failed to fetch {url} after {retries} attempts: {e}")
                time.sleep(1.0)
        return ""

    def discover_category_links(self, category_key: str, max_links: int = 100) -> list:
        cat_info = CATEGORIES.get(category_key)
        if not cat_info:
            print(f"[-] Unknown category: {category_key}")
            return []

        url = cat_info["url"]
        print(f"[*] Discovering links for [{cat_info['name']}] from {url}...")
        html = self.fetch_url(url)
        if not html:
            return []

        soup = BeautifulSoup(html, 'html.parser')
        discovered = []
        seen = set()

        keyword_filter = cat_info.get("keyword_filter", [])

        for a in soup.find_all('a'):
            href = a.get('href', '').strip()
            title = a.get_text(' ', strip=True)

            if not href.startswith('https://www.sarkariresult.com/'):
                continue
            
            # Post links usually have path structure like /category/slug/
            path_parts = [p for p in urlparse(href).path.split('/') if p]
            if len(path_parts) < 2:
                continue

            # Skip main directory/category index links
            if href.rstrip('/') in [c["url"].rstrip('/') for c in CATEGORIES.values()]:
                continue
            
            if href in seen:
                continue

            # Apply keyword filter if specified (e.g. for Army/Paramilitary on general page)
            if keyword_filter:
                combined_text = (title + " " + href).lower()
                if not any(k in combined_text for k in keyword_filter):
                    continue

            seen.add(href)
            discovered.append({
                "url": href,
                "title": title,
                "category_id": category_key
            })

            if len(discovered) >= max_links:
                break

        print(f"[+] Found {len(discovered)} post links for {cat_info['short_name']}")
        return discovered

    def scrape_single_post(self, post_meta: dict) -> dict:
        url = post_meta["url"]
        category_id = post_meta["category_id"]

        html = self.fetch_url(url)
        if not html:
            return None

        try:
            details = parse_post_details(html, url, category_id)
            if not details["title"] and post_meta.get("title"):
                details["title"] = post_meta["title"]
            return details
        except Exception as e:
            print(f"[-] Error parsing {url}: {e}")
            return None

    def scrape_category(self, category_key: str, limit: int = 50) -> list:
        cat_info = CATEGORIES.get(category_key)
        if not cat_info:
            return []

        folder_name = cat_info.get("folder", category_key)
        cat_dir = os.path.join(DATA_DIR, folder_name)
        posts_dir = os.path.join(cat_dir, "posts")
        os.makedirs(posts_dir, exist_ok=True)

        links = self.discover_category_links(category_key, max_links=limit)
        results = []

        print(f"[*] Scraping {len(links)} posts for {cat_info['name']} using {self.max_workers} threads...")

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_url = {executor.submit(self.scrape_single_post, meta): meta for meta in links}

            for future in as_completed(future_to_url):
                data = future.result()
                if data and data.get("title"):
                    results.append(data)
                    # Save individual post file
                    post_id = data["id"]
                    file_path = os.path.join(posts_dir, f"{post_id}.json")
                    with open(file_path, "w", encoding="utf-8") as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)

                    print(f"  [+] Saved: {data['title'][:60]} ({data['status']})")

        # Save category master list
        cat_all_path = os.path.join(cat_dir, f"{category_key}_all.json")
        with open(cat_all_path, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        print(f"[OK] Completed {cat_info['name']}: {len(results)} posts saved to {cat_all_path}")
        return results

    def build_master_index(self):
        """Scans all data folders and builds a master search index and stats file."""
        print("[*] Rebuilding Master Index & System Statistics...")
        all_posts = []
        stats = {
            "total_jobs": 0,
            "total_categories": len(CATEGORIES),
            "categories": {},
            "status_counts": {},
            "total_pdf_links": 0,
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        for root, dirs, files in os.walk(DATA_DIR):
            for file in files:
                if file.endswith(".json") and not file.endswith("_all.json") and file not in ["master_index.json", "stats.json", "categories.json"]:
                    full_p = os.path.join(root, file)
                    try:
                        with open(full_p, "r", encoding="utf-8") as f:
                            pdata = json.load(f)
                            if isinstance(pdata, dict) and pdata.get("title"):
                                all_posts.append(pdata)
                                
                                # Category stat
                                c_id = pdata.get("category_id", "general")
                                stats["categories"][c_id] = stats["categories"].get(c_id, 0) + 1
                                
                                # Status stat
                                st = pdata.get("status", "Active")
                                stats["status_counts"][st] = stats["status_counts"].get(st, 0) + 1
                                
                                # PDF link counts
                                for l in pdata.get("all_links", []):
                                    if l.get("is_pdf"):
                                        stats["total_pdf_links"] += 1
                    except Exception:
                        pass

        stats["total_jobs"] = len(all_posts)

        # Write master index
        master_path = os.path.join(DATA_DIR, "master_index.json")
        with open(master_path, "w", encoding="utf-8") as f:
            json.dump(all_posts, f, ensure_ascii=False, indent=2)

        # Write stats
        stats_path = os.path.join(DATA_DIR, "stats.json")
        with open(stats_path, "w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)

        # Write categories list
        cat_path = os.path.join(DATA_DIR, "categories.json")
        with open(cat_path, "w", encoding="utf-8") as f:
            json.dump(CATEGORIES, f, ensure_ascii=False, indent=2)

        print(f"[OK] Master index saved: {len(all_posts)} total posts indexed.")
        print(f"[OK] Total Official PDF links indexed: {stats['total_pdf_links']}")
        return stats
