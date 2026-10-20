"""
Comprehensive Master Scraper for Bharat Job Portal
Scrapes:
1. Trending Section (Top marquee & featured cards)
2. Closing Soon / Last Chance forms
3. School Boards (HBSE, CBSE, UP Board, BSEB, MP Board)
4. University & Entrance Admissions (CUET, JEE, NEET, IIT JAM, GATE, B.Ed, Polytechnic, ITI)
5. Outsourcing & Offline Jobs (District Anganwadi, Field Assistants, Contract)
6. Exam Syllabus (All syllabus & pattern PDFs)
7. Certificate Verification & Scholarships (UP Scholarship, NSP, NIELIT CCC, Certificates)
8. Banking & Insurance (SBI, IBPS, BOB, PNB, RBI, LIC)
9. Government Jobs (UPSC, SSC, Defence, Railways, Police, State PSCs)
10. All Results, Admit Cards & Answer Keys
"""

import os
import re
import json
import time
import random
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

from scraper.parser import parse_post_details

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0"
]

DEFAULT_HEADERS = {
    "User-Agent": USER_AGENTS[0],
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
}

def clean_text_field(s):
    if not s:
        return ""
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', 'Official Portal', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t')

def filter_promotions(links_dict):
    unwanted = ['sarkariresultportal', 'sarkariresult.com/app', 't.me/', 'telegram', 'whatsapp', 'play.google', 'apple.com', 'signature resizer', 'age calculator', 'pdf compress']
    cleaned = {}
    for k, v in links_dict.items():
        kept = []
        for l in v:
            u = l.get('url', '').lower()
            lbl = l.get('label', '').lower()
            txt = l.get('text', '').lower()
            combined = f"{u} {lbl} {txt}"
            if any(w in combined for w in unwanted):
                continue
            if u.strip('/') in ['https://www.sarkariresult.com', 'http://www.sarkariresult.com']:
                continue
            l['label'] = clean_text_field(l.get('label'))
            l['text'] = clean_text_field(l.get('text'))
            kept.append(l)
        cleaned[k] = kept
    return cleaned

class MasterRecruitmentScraper:
    def __init__(self, max_workers=12):
        self.max_workers = max_workers
        self.session = requests.Session()
        # Find existing files to avoid re-fetching
        self.existing_posts = set()
        for root, _, files in os.walk(DATA_DIR):
            for f in files:
                if f.endswith('.json') and not f.endswith('_all.json') and f not in ['master_index.json', 'stats.json', 'categories.json']:
                    self.existing_posts.add(f[:-5])
        print(f"[*] Already have {len(self.existing_posts)} cached posts on disk.")

    def fetch(self, url, retries=3):
        for attempt in range(retries):
            try:
                time.sleep(random.uniform(0.1, 0.25))
                headers = DEFAULT_HEADERS.copy()
                headers["User-Agent"] = random.choice(USER_AGENTS)
                r = self.session.get(url, headers=headers, timeout=12)
                if r.status_code == 200:
                    return r.text
            except Exception:
                time.sleep(0.5)
        return ""

    def discover_all_targets(self):
        targets = []
        seen_urls = set()

        sources = [
            ("homepage", "https://www.sarkariresult.com/"),
            ("latest_jobs", "https://www.sarkariresult.com/latestjob/"),
            ("admissions", "https://www.sarkariresult.com/admission/"),
            ("outsourcing", "https://www.sarkariresult.com/outsourcing/"),
            ("syllabus", "https://www.sarkariresult.com/syllabus/"),
            ("important", "https://www.sarkariresult.com/important/"),
            ("board", "https://www.sarkariresult.com/board/"),
            ("cbse", "https://www.sarkariresult.com/cbse/"),
            ("hbse", "https://www.sarkariresult.com/hbse/"),
            ("upboard", "https://www.sarkariresult.com/upboard/"),
            ("bseb", "https://www.sarkariresult.com/bseb/"),
            ("mpboard", "https://www.sarkariresult.com/mpboard/"),
            ("banking", "https://www.sarkariresult.com/ibpsall/"),
            ("admit_cards", "https://www.sarkariresult.com/admitcard/"),
            ("results", "https://www.sarkariresult.com/result/"),
            ("answer_keys", "https://www.sarkariresult.com/answerkey/")
        ]

        for section_name, source_url in sources:
            print(f"[*] Discovering posts from section: {section_name.upper()} ({source_url})...")
            html = self.fetch(source_url)
            if not html:
                continue
            soup = BeautifulSoup(html, 'html.parser')
            
            section_count = 0
            for a in soup.find_all('a', href=True):
                href = a['href'].strip()
                title = a.get_text(' ', strip=True)

                if not href.startswith('https://www.sarkariresult.com/'):
                    continue

                # Filter out top index pages
                if href.rstrip('/') in ['https://www.sarkariresult.com', 'https://www.sarkariresult.com/latestjob', 'https://www.sarkariresult.com/admitcard', 'https://www.sarkariresult.com/result', 'https://www.sarkariresult.com/answerkey', 'https://www.sarkariresult.com/syllabus', 'https://www.sarkariresult.com/admission', 'https://www.sarkariresult.com/outsourcing', 'https://www.sarkariresult.com/important']:
                    continue

                path_parts = [p for p in urlparse(href).path.split('/') if p]
                if len(path_parts) < 2:
                    continue

                if href in seen_urls:
                    continue

                seen_urls.add(href)
                section_count += 1
                
                # Detect special flags
                is_trending = (section_name == "homepage" and section_count <= 25)
                is_closing = ("last date" in title.lower() or "closing" in title.lower())

                # Categorize intelligently
                cat_id = self.categorize(section_name, href, title)

                targets.append({
                    "url": href,
                    "title": title,
                    "section": section_name,
                    "category_id": cat_id,
                    "is_trending": is_trending,
                    "is_closing": is_closing
                })

            print(f"    -> Extracted {section_count} unique post links from {section_name}")

        print(f"\n[+] Total Unique Target Posts across ALL Sections: {len(targets)}")
        return targets

    def categorize(self, section, url, title):
        u = url.lower()
        t = title.lower()

        if section == "admission" or "admission" in u or any(w in t for w in ["admission", "cuet", "neet", "iit jam", "gate", "cat", "b.ed", "deled", "clat", "ph.d", "polytechnic", "iti"]):
            return "admission"
        if section in ["board", "cbse", "hbse", "upboard", "bseb", "mpboard"] or any(w in t for w in ["hbse", "cbse", "up board", "bihar board", "bseb", "mp board", "10th", "12th", "matric", "intermediate", "high school"]):
            return "school_board"
        if section == "outsourcing" or "outsourcing" in u or any(w in t for w in ["outsourcing", "anganwadi", "ecce educator", "safai karamchari"]):
            return "outsourcing"
        if section == "syllabus" or "syllabus" in u or "syllabus" in t:
            return "syllabus"
        if section == "important" or "scholarship" in t or "ccc" in t or "certificate" in t:
            return "important"
        if "banking" in section or "ibps" in u or any(w in t for w in ["ibps", "sbi", "bank of baroda", "pnb", "canara bank", "rbi", "lic"]):
            return "banking"
        if "upsc" in u or "upsc" in t:
            return "upsc"
        if "ssc" in u or "ssc" in t:
            return "ssc"
        if "railway" in u or "rrb" in t or "railway" in t:
            return "railways"
        if any(w in t for w in ["navy", "airforce", "army", "coast guard", "afcat", "agniveer", "nda", "cds"]):
            return "defence"
        if "police" in u or "police" in t:
            return "police"
        if section == "results" or "result" in t:
            return "results"
        if section == "admit_cards" or "admit card" in t:
            return "admit_cards"
        if section == "answer_keys" or "answer key" in t:
            return "answer_keys"
        return "latest_jobs"

    def process_post(self, meta):
        url = meta["url"]
        slug = urlparse(url).path.strip('/').split('/')[-1]
        cat_id = meta["category_id"]

        folder_map = {
            "upsc": "upsc",
            "ssc": "ssc",
            "defence": "defence",
            "railways": "railways",
            "police": "police",
            "banking": "banking",
            "admission": "admissions",
            "school_board": "school_boards",
            "outsourcing": "outsourcing",
            "syllabus": "syllabus",
            "important": "important",
            "results": "results",
            "admit_cards": "admit_cards",
            "answer_keys": "answer_keys",
            "latest_jobs": "latest_jobs"
        }
        folder_name = folder_map.get(cat_id, "general")
        post_dir = os.path.join(DATA_DIR, folder_name, "posts")
        os.makedirs(post_dir, exist_ok=True)
        file_path = os.path.join(post_dir, f"{slug}.json")

        # If already cached on disk, read and enhance with flags
        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                data["is_trending"] = meta.get("is_trending", False)
                data["is_closing"] = meta.get("is_closing", False)
                return data
            except Exception:
                pass

        # Fetch fresh
        html = self.fetch(url)
        if not html:
            return None

        try:
            details = parse_post_details(html, url, cat_id)
            if not details["title"] and meta.get("title"):
                details["title"] = meta["title"]

            # Clean fields
            details["title"] = clean_text_field(details.get("title"))
            details["short_title"] = clean_text_field(details.get("short_title"))
            details["short_info"] = clean_text_field(details.get("short_info"))
            
            pdate = clean_text_field(details.get("post_date"))
            m = re.search(r'(\d{1,2}\s+[A-Za-z]+\s+\d{4}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', pdate)
            details["post_date"] = m.group(1) if m else (pdate or "Recent")

            details["is_trending"] = meta.get("is_trending", False)
            details["is_closing"] = meta.get("is_closing", False) or ("last date" in details["title"].lower())
            details["important_links"] = filter_promotions(details.get("important_links", {}))

            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(details, f, ensure_ascii=False, indent=2)

            return details
        except Exception as e:
            return None

    def run(self):
        targets = self.discover_all_targets()
        print(f"\n[*] Starting multi-threaded scraping with {self.max_workers} concurrent workers...")

        all_posts = []
        done_count = 0
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_meta = {executor.submit(self.process_post, meta): meta for meta in targets}
            for future in as_completed(future_to_meta):
                res = future.result()
                if res and res.get("title"):
                    all_posts.append(res)
                    done_count += 1
                    if done_count % 50 == 0 or done_count == len(targets):
                        print(f"  [+] Progress: {done_count}/{len(targets)} posts parsed & saved")

        print(f"\n[OK] Scraped and validated {len(all_posts)} posts.")

        # Consolidate master_index
        print("[*] Generating master_index.json...")
        with open(os.path.join(DATA_DIR, "master_index.json"), "w", encoding="utf-8") as f:
            json.dump(all_posts, f, ensure_ascii=False, indent=2)

        # Update stats
        pdf_count = 0
        cats = {}
        for p in all_posts:
            c = p.get("category_id", "general")
            cats[c] = cats.get(c, 0) + 1
            for l_list in p.get("important_links", {}).values():
                for lnk in l_list:
                    if lnk.get("is_pdf") or "pdf" in lnk.get("url", "").lower():
                        pdf_count += 1

        stats = {
            "total_jobs": len(all_posts),
            "total_categories": len(cats),
            "categories": cats,
            "total_pdf_links": pdf_count,
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        with open(os.path.join(DATA_DIR, "stats.json"), "w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)

        print(f"[OK] Master index written: {len(all_posts)} total posts.")
        print(f"[OK] Total Official PDF links: {pdf_count}")

if __name__ == "__main__":
    scraper = MasterRecruitmentScraper(max_workers=14)
    scraper.run()
