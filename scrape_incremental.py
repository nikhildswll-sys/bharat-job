"""
Fast Incremental Scraper for Bharat Job Portal
Runs periodically (via GitHub Actions or locally) to:
1. Check for any brand new recruitment postings, admit cards, or results.
2. If new postings found: parses them, updates data/master_index.json and frontend/data.js.
3. Generates dedicated HTML post pages for new jobs.
4. Refreshes real-time news via scrape_real_news.py.
"""

import os
import re
import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import random
import time

from scraper.parser import parse_post_details
import scrape_live_homepage
import scrape_real_news
import scrape_answer_keys
import scrape_syllabus
import scrape_schemes
import generate_all
import generate_sitemap

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")

# Rotating pool of modern realistic browser User-Agents
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:129.0) Gecko/20100101 Firefox/129.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.6533.103 Mobile Safari/537.36"
]

def get_stealth_headers():
    return {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Referer": "https://www.google.com/",
        "Sec-Ch-Ua": '"Not/A)Brand";v="8", "Chromium";v="128", "Google Chrome";v="128"',
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": '"Windows"',
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "cross-site",
        "Sec-Fetch-User": "?1",
        "Upgrade-Insecure-Requests": "1"
    }

def clean_text_field(s):
    if not s: return ""
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', 'Official Portal', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t')

def run_incremental_update():
    print("[*] Running Incremental Scraper Check...")

    # Step 0: Directly refresh live homepage columns from SarkariResult
    try:
        print("[*] Syncing live homepage tables (Latest Jobs, Admit Cards, Results, Answer Keys)...")
        scrape_live_homepage.scrape_homepage_live()
    except Exception as e:
        print("[-] Live homepage sync error:", e)

    # Load existing master index
    existing_slugs = set()
    master_posts = []
    if os.path.exists(MASTER_INDEX_FILE):
        with open(MASTER_INDEX_FILE, "r", encoding="utf-8") as f:
            master_posts = json.load(f)
            existing_slugs = {p.get("slug") or p.get("id") for p in master_posts if p.get("slug") or p.get("id")}

    print(f"[*] Current indexed posts: {len(existing_slugs)}")

    # Fetch homepage to find latest job links (with multi-portal fallback for cloud/GitHub Actions)
    portal_urls = [
        "https://www.sarkariresult.com",
        "https://sarkariresult.com.cm",
        "https://www.sarkariresults.org.in"
    ]
    resp = None
    active_portal = "https://www.sarkariresult.com"
    for p_url in portal_urls:
        try:
            print(f"[*] Trying recruitment source: {p_url}...")
            r = requests.get(p_url, headers=get_stealth_headers(), timeout=12)
            if r.status_code == 200 and len(r.text) > 10000:
                resp = r
                active_portal = p_url
                print(f"[OK] Successfully reached {p_url}")
                break
            else:
                print(f"[-] {p_url} responded with {r.status_code}")
        except Exception as e:
            print(f"[-] Could not reach {p_url}: {e}")

    if not resp:
        print("[-] Primary recruitment portals unavailable from this network environment. Continuing to refresh Google News RSS, Answer Keys & Syllabus...")
        soup = BeautifulSoup("", "html.parser")
    else:
        soup = BeautifulSoup(resp.text, "html.parser")
    found_links = []

    # Find candidate links from tables and lists
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        text = a.get_text(strip=True)
        if not href or len(text) < 4:
            continue

        # Skip irrelevant pages & top-level section pages
        section_slugs = {
            "contactus", "disclaimer", "privacy", "about-us", "tools",
            "result", "latestjob", "admitcard", "syllabus", "answerkey", "admission",
            "terms-and-conditions", "details", "certificate", "important", "outsourcing",
            "sscall", "railwayall", "policeall", "ibpsall", "upscall", "srofficial2012",
            "bpsc", "upsssc", "up-scholarship", "index", "haryana-hssc", "delhi-dsssb", "rpsc", "indian-navy", "indian-air-force"
        }
        if any(w in href.lower() for w in ["contactus", "disclaimer", "privacy", "about-us", "tools."]):
            continue

        parsed = urlparse(href)
        path = parsed.path.strip("/")
        if not path or path.endswith((".php", ".aspx", ".asp")):
            continue

        slug = re.sub(r'\.html?$', '', os.path.basename(path)).lower()
        if not slug or len(slug) < 3 or slug in section_slugs:
            continue

        if slug not in existing_slugs and not any(x["slug"] == slug for x in found_links):
            # Form complete URL
            full_url = href if href.startswith("http") else f"{active_portal.rstrip('/')}/{path}"
            found_links.append({
                "slug": slug,
                "url": full_url,
                "title": text
            })

    print(f"[*] Found {len(found_links)} potential new recruitment postings.")

    if not found_links:
        print("[OK] No new postings found. All jobs are up-to-date!")
        # Still refresh live news, answer keys & syllabus
        try:
            scrape_real_news.scrape_all_real_news()
        except Exception as e:
            print("[-] News error:", e)
        try:
            scrape_answer_keys.scrape_answer_keys()
        except Exception as e:
            print("[-] Answer keys error:", e)
        try:
            scrape_syllabus.scrape_syllabus()
        except Exception as e:
            print("[-] Syllabus error:", e)
        try:
            scrape_schemes.scrape_all_schemes()
        except Exception as e:
            print("[-] Schemes error:", e)
        return False

    # Scrape each new posting
    newly_added = 0
    for it in found_links[:30]: # Cap to top 30 newest
        slug = it["slug"]
        url = it["url"]
        try:
            print(f"  [+] Scraping new post: {slug}...")
            # Human jitter delay to avoid triggering anti-bot rate limits
            time.sleep(random.uniform(1.2, 2.8))
            post_resp = requests.get(url, headers=get_stealth_headers(), timeout=10)
            if post_resp.status_code == 200:
                parsed_data = parse_post_details(post_resp.text, url, "latest_jobs")
                if parsed_data and parsed_data.get("title"):
                    parsed_data["id"] = slug
                    parsed_data["slug"] = slug
                    parsed_data["title"] = clean_text_field(parsed_data["title"])
                    parsed_data["short_title"] = clean_text_field(parsed_data.get("short_title", ""))

                    # Save post JSON
                    post_dir = os.path.join(DATA_DIR, "latest_jobs", "posts")
                    os.makedirs(post_dir, exist_ok=True)
                    with open(os.path.join(post_dir, f"{slug}.json"), "w", encoding="utf-8") as f:
                        json.dump(parsed_data, f, indent=2, ensure_ascii=False)

                    master_posts.insert(0, parsed_data)
                    existing_slugs.add(slug)
                    newly_added += 1
        except Exception as e:
            print(f"  [-] Failed scraping {slug}: {e}")

    if newly_added > 0:
        print(f"[OK] Added {newly_added} new posts! Updating master index & generating HTML...")
        with open(MASTER_INDEX_FILE, "w", encoding="utf-8") as f:
            json.dump(master_posts, f, indent=2, ensure_ascii=False)

        # Generate clean, optimized frontend/data.js
        optimized = []
        for p in master_posts:
            slug = p.get('slug') or p.get('id')
            title = p.get('title') or p.get('short_title') or 'Recruitment Notification'
            org = p.get('organization') or p.get('org') or 'Government of India'
            cat = p.get('category_id') or p.get('cat') or 'general'
            date = p.get('post_date') or 'Recent'
            vac = p.get('total_vacancies') or p.get('vac') or 'Multiple Posts'
            status = p.get('status') or 'Application Open'

            apply_url = p.get('apply_url') or p.get('official_url')
            if not apply_url:
                for l_list in p.get('important_links', {}).values():
                    for l in l_list:
                        if l.get('url'):
                            apply_url = l['url']
                            break
                    if apply_url: break
            if not apply_url:
                apply_url = f"posts/{slug}.html"

            optimized.append({
                'id': slug,
                'title': title,
                'org': org,
                'cat': cat,
                'date': date,
                'vac': vac,
                'status': status,
                'apply_url': apply_url,
                'is_trending': bool(p.get('is_trending')),
                'is_closing': bool(p.get('is_closing'))
            })

        with open(os.path.join("frontend", "data.js"), "w", encoding="utf-8") as f:
            f.write("window.BHARAT_JOBS = " + json.dumps(optimized, ensure_ascii=False) + ";\n")

        # Update lightweight home_data.js
        latest = [j for j in master_posts if j.get('category_id') == 'latest_jobs'][:12]
        trend = [j for j in master_posts if j.get('is_trending')][:10]
        close = [j for j in master_posts if j.get('is_closing')][:10]
        admit = [j for j in master_posts if j.get('category_id') == 'admit_cards'][:10]
        results = [j for j in master_posts if j.get('category_id') == 'results'][:10]
        home_jobs = []
        seen = set()
        for l in [latest, trend, close, admit, results]:
            for it in l:
                iid = it.get('slug') or it.get('id')
                if iid and iid not in seen:
                    seen.add(iid)
                    if 'cat' not in it and 'category_id' in it:
                        it['cat'] = it['category_id']
                    home_jobs.append(it)
        with open(os.path.join("frontend", "home_data.js"), "w", encoding="utf-8") as f:
            f.write("window.BHARAT_HOME_JOBS = " + json.dumps(home_jobs, ensure_ascii=False) + ";\n")

        # Generate HTML pages for newly added posts
        for p in master_posts:
            pslug = p.get('slug') or p.get('id')
            if not pslug: continue
            post_html_path = os.path.join("frontend", "posts", f"{pslug}.html")
            if not os.path.exists(post_html_path):
                try:
                    html_p = generate_all.render_post_page(p)
                    with open(post_html_path, "w", encoding="utf-8") as f:
                        f.write(html_p)
                except Exception as ex:
                    print(f"Error rendering {pslug}: {ex}")

        generate_sitemap.generate_sitemap()

    # Refresh news, answer keys & syllabus
    try:
        scrape_real_news.scrape_all_real_news()
    except Exception as e:
        print("[-] News error:", e)
    try:
        scrape_answer_keys.scrape_answer_keys()
    except Exception as e:
        print("[-] Answer keys error:", e)
    try:
        scrape_syllabus.scrape_syllabus()
    except Exception as e:
        print("[-] Syllabus error:", e)
    try:
        scrape_schemes.scrape_all_schemes()
    except Exception as e:
        print("[-] Schemes error:", e)
    print("[OK] Incremental update complete!")
    return newly_added > 0

if __name__ == "__main__":
    run_incremental_update()
