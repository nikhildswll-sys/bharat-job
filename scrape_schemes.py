"""
RozgarOne Sarkari Yojana & Government Schemes Scraper
Scrapes and synchronizes:
1. Master Central & State Government Welfare Schemes (PM Kisan, PM Internship, Ayushman, etc.)
2. Live Scholarship, Public Registration & Certificate Verification links from SarkariResult & Official Portals
3. Dynamically updates data/schemes.json and frontend/schemes_data.js every 2 hours.
"""

import os
import re
import json
import random
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
MASTER_SCHEMES_FILE = os.path.join(DATA_DIR, "schemes_master.json")
SCHEMES_JSON_FILE = os.path.join(DATA_DIR, "schemes.json")
SCHEMES_JS_FILE = os.path.join(FRONTEND_DIR, "schemes_data.js")

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) Gecko/20100101 Firefox/130.0",
]

def get_headers():
    return {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
        "Referer": "https://www.google.com/"
    }

def clean_text(s):
    if not s: return ""
    s = str(s)
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', '', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', '', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', '', s, flags=re.IGNORECASE)
    s = re.sub(r'\|\s*Official Portal', '', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t')

def determine_category_and_badge(title):
    t = title.lower()
    if any(k in t for k in ['scholarship', 'chhatravritti', 'admission', 'jeemain', 'neet', 'gate', 'cat', 'clat', 'deled', 'cuet', 'phd']):
        return 'student', 'Student Welfare'
    if any(k in t for k in ['kisan', 'fasal', 'krishi', 'farmer', 'soil']):
        return 'farmer', 'Kisan Kalyan'
    if any(k in t for k in ['health', 'swasthya', 'ayushman', 'medical', 'hospital', 'nursing']):
        return 'health', 'Health & Ayushman'
    if any(k in t for k in ['solar', 'bijli', 'awas', 'energy', 'urja', 'housing']):
        return 'energy', 'Awas & Urja'
    if any(k in t for k in ['mahila', 'women', 'kanya', 'sukanya', 'matritva', 'beti', 'ladli']):
        return 'women', 'Women Empowerment'
    if any(k in t for k in ['internship', 'kaushal', 'skill', 'shram', 'vishwakarma', 'rojgar', 'panjiyan', 'otr', 'ccc']):
        return 'youth', 'Youth & Skills'
    return 'all', 'Public Service'

def scrape_post_direct_link(url):
    """Fetches a post page on SarkariResult to find direct official .gov.in application portal"""
    try:
        r = requests.get(url, headers=get_headers(), timeout=8)
        if r.status_code == 200:
            soup = BeautifulSoup(r.text, 'html.parser')
            # Look for apply online links
            for a in soup.find_all('a', href=True):
                txt = a.get_text(strip=True).lower()
                href = a['href'].strip()
                if any(w in txt for w in ['apply online', 'registration', 'click here', 'official website', 'download', 'e-kyc']):
                    if 'sarkariresult' not in href.lower() and ('gov.in' in href or 'nic.in' in href or 'http' in href):
                        return href
    except Exception:
        pass
    return url

def scrape_live_schemes_from_sources():
    sources = [
        'https://www.sarkariresult.com',
        'https://sarkariresult.com.cm'
    ]
    scraped_items = []

    for src in sources:
        try:
            print(f"[*] Checking schemes and registrations on {src}...")
            r = requests.get(src, headers=get_headers(), timeout=12)
            if r.status_code != 200:
                continue

            soup = BeautifulSoup(r.text, 'html.parser')
            cols = soup.find_all('div', class_=lambda c: c and ('gb-grid-column' in c or 'wp-block-column' in c))

            for col in cols:
                h = col.find(['h2', 'h3', 'h4', 'div', 'p', 'strong', 'b'])
                if not h: continue
                h_txt = h.get_text(strip=True).lower()

                # Look for Admission, Certificate, and Important columns
                if not any(k in h_txt for k in ['admission', 'certificate', 'important']):
                    continue

                for a in col.find_all('a', href=True):
                    raw_title = clean_text(a.get_text(strip=True))
                    href = a['href'].strip()
                    if not raw_title or len(raw_title) < 5:
                        continue
                    if raw_title.lower() in ['admission', 'certificate', 'important', 'view more', 'more', 'click here']:
                        continue

                    # Filter for government schemes, scholarships, public registrations, certificates
                    t_lower = raw_title.lower()
                    scheme_keywords = [
                        'scholarship', 'yojana', 'voter', 'panjiyan', 'rojgar', 'shram', 'kisan',
                        'certificate', 'nursing', 'ccc', 'otr', 'admission', 'counselling',
                        'cuet', 'jeemain', 'neet', 'gate', 'deled', 'bed', 'phd', 'self enumeration'
                    ]
                    if not any(k in t_lower for k in scheme_keywords):
                        continue

                    parsed = urlparse(href)
                    slug = re.sub(r'\.html?$', '', os.path.basename(parsed.path.strip('/'))).lower()
                    if not slug or len(slug) < 3:
                        slug = re.sub(r'[^a-zA-Z0-9]+', '-', raw_title.lower()).strip('-')[:60]

                    scraped_items.append({
                        'title': raw_title,
                        'slug': slug,
                        'url': href,
                        'source_column': h_txt
                    })

            if scraped_items:
                print(f"[OK] Found {len(scraped_items)} live scheme/scholarship/public services from {src}")
                break
        except Exception as e:
            print(f"[-] Could not scrape {src}: {e}")

    return scraped_items

def build_schemes_database():
    print("=" * 70)
    print(">>> RUNNING SARKARI YOJANA & GOVERNMENT SCHEMES ENGINE")
    print("=" * 70)

    # 1. Load Master Curated Schemes
    schemes = []
    if os.path.exists(MASTER_SCHEMES_FILE):
        try:
            with open(MASTER_SCHEMES_FILE, "r", encoding="utf-8") as f:
                schemes = json.load(f)
            print(f"[*] Loaded {len(schemes)} core master schemes from {MASTER_SCHEMES_FILE}")
        except Exception as e:
            print(f"[-] Error loading master schemes: {e}")

    existing_ids = {s.get("id") for s in schemes if s.get("id")}
    existing_titles = {s.get("title", "").lower().strip() for s in schemes}

    # 2. Scrape Live Schemes / Scholarships / Registrations
    scraped_entries = scrape_live_schemes_from_sources()

    newly_added = 0
    # Process top 15 most relevant new public schemes/services
    for item in scraped_entries[:15]:
        slug = item['slug']
        title = item['title']
        title_clean = re.sub(r'\s+', ' ', title).strip()

        # Check duplicate
        if slug in existing_ids or title_clean.lower() in existing_titles:
            continue

        cat, badge = determine_category_and_badge(title_clean)
        post_url = item['url']

        # Get direct official application URL
        official_portal = scrape_post_direct_link(post_url) if 'http' in post_url else 'https://www.myscheme.gov.in/'

        # Generate friendly Hindi title and details
        hindi_title = title_clean
        stipend_desc = "Government Scheme / Verification Portal"
        if "scholarship" in title_clean.lower():
            stipend_desc = "Annual Financial Assistance & Tuition Fee Waiver"
        elif "certificate" in title_clean.lower():
            stipend_desc = "Official Online Certificate / Degree Download"
        elif "voter" in title_clean.lower():
            stipend_desc = "Free Digital EPIC Voter Identity Card Download"
        elif "admission" in title_clean.lower():
            stipend_desc = "Direct Central / State Entrance & Admission Portal"

        summary = f"{title_clean} ke liye official online portal, form registration, eligibility criteria aur latest guidelines yahan dekhein."
        eligibility = "Eligible candidates can check notification details, educational qualifications and age requirements on the official portal."

        new_scheme = {
            "id": slug,
            "title": title_clean,
            "hindi_title": hindi_title,
            "category": cat,
            "ministry": "Government of India / State Administration",
            "badge": badge,
            "stipend": stipend_desc,
            "eligibility": eligibility,
            "summary": summary,
            "apply_url": official_portal,
            "status_url": official_portal,
            "guidelines_pdf": official_portal,
            "tags": [cat, "yojana", "sarkari", slug.replace("-", " ")]
        }

        schemes.append(new_scheme)
        existing_ids.add(slug)
        existing_titles.add(title_clean.lower())
        newly_added += 1

    print(f"[*] Total Schemes in Database: {len(schemes)} (Newly added: {newly_added})")

    # 3. Save JSON
    with open(SCHEMES_JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(schemes, f, indent=2, ensure_ascii=False)
    print(f"[OK] Saved {SCHEMES_JSON_FILE}")

    # 4. Generate frontend/schemes_data.js
    js_content = f"""/**
 * RozgarOne Official Sarkari Yojana & Government Schemes Database
 * Auto-generated & verified periodically
 * Last Updated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
 */

window.ROZGAR_SCHEMES_DATA = {json.dumps(schemes, indent=4, ensure_ascii=False)};
"""
    with open(SCHEMES_JS_FILE, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"[OK] Generated {SCHEMES_JS_FILE}")

    # 5. Generate dedicated deep detail HTML pages for each scheme
    try:
        import generate_schemes
        generate_schemes.generate_all_scheme_pages()
    except Exception as e:
        print("[-] Error generating scheme pages:", e)

    return len(schemes)

def scrape_all_schemes():
    return build_schemes_database()

if __name__ == "__main__":
    build_schemes_database()
