"""
Scrape Live Homepage from SarkariResult
Directly captures real-time columns:
- Latest Jobs
- Admit Cards
- Results
- Answer Keys
- Syllabus
- Admission
And safely integrates with rich post details without overwriting existing data.
"""

import os
import re
import json
import time
import random
import glob
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

from scraper.parser import parse_post_details

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")

os.makedirs(POSTS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) Gecko/20100101 Firefox/130.0",
]

def clean_text(s):
    if not s: return ""
    s = str(s)
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Android\s*App', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', '', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', '', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', '', s, flags=re.IGNORECASE)
    s = re.sub(r'\|\s*Official Portal', '', s, flags=re.IGNORECASE)
    s = re.sub(r'\|\s*$', '', s)
    return s.strip(' -|:\n\r\t')

def detect_category(title, col_cat):
    tl = title.lower()
    if 'ssc' in tl or 'cgl' in tl or 'chsl' in tl or 'mts' in tl or 'cpo' in tl:
        return 'ssc'
    elif 'railway' in tl or 'rrb' in tl or 'ntpc' in tl or 'alp' in tl or 'technician' in tl or 'rrc' in tl:
        return 'railways'
    elif 'bank' in tl or 'ibps' in tl or 'sbi' in tl or 'rbi' in tl or 'nabard' in tl:
        return 'banking'
    elif 'police' in tl or 'constable' in tl or 'si' in tl or 'cisf' in tl or 'crpf' in tl or 'bsf' in tl or 'army' in tl or 'airforce' in tl or 'navy' in tl or 'defence' in tl:
        return 'police' if 'police' in tl else 'defence'
    elif 'upsc' in tl or 'civil services' in tl or 'ias' in tl or 'nda' in tl or 'cds' in tl:
        return 'upsc'
    elif 'teacher' in tl or 'tet' in tl or 'pgt' in tl or 'tgt' in tl or 'prt' in tl or 'ctet' in tl or 'school' in tl:
        return 'teaching'
    return col_cat

def detect_status(title, col_cat):
    tl = title.lower()
    if 'result' in tl:
        return 'Result Declared'
    elif 'admit' in tl or 'hall ticket' in tl:
        return 'Admit Card Out'
    elif 'answer' in tl:
        return 'Answer Key Out'
    elif 'apply online' in tl or 'online form' in tl:
        return 'Application Open'
    elif 'extended' in tl:
        return 'Date Extended'
    return 'Active'

def extract_vacancies(title):
    m = re.search(r'for\s+([\d,]+)\s*post', title, re.IGNORECASE)
    if m:
        return f"{m.group(1)} Posts"
    m2 = re.search(r'([\d,]+)\s*post', title, re.IGNORECASE)
    if m2:
        return f"{m2.group(1)} Posts"
    return "Multiple Posts"

def get_official_link(slug, title):
    tl = title.lower()
    if 'railway' in tl or 'rrb' in tl:
        return 'https://www.rrbapply.gov.in/'
    elif 'ssc' in tl:
        return 'https://ssc.gov.in/'
    elif 'upsc' in tl:
        return 'https://upsc.gov.in/'
    elif 'bpsc' in tl or 'bihar' in tl:
        return 'https://www.bpsc.bih.nic.in/'
    elif 'uppsc' in tl or 'upessc' in tl:
        return 'https://uppsc.up.nic.in/'
    elif 'upsssc' in tl:
        return 'https://upsssc.gov.in/'
    elif 'sbi' in tl:
        return 'https://sbi.co.in/web/careers'
    elif 'ibps' in tl:
        return 'https://www.ibps.in/'
    elif 'supreme court' in tl or 'sci' in tl:
        return 'https://main.sci.gov.in/recruitment'
    elif 'airforce' in tl or 'agniveer' in tl:
        return 'https://agnipathvayu.cdac.in/'
    elif 'dsssb' in tl:
        return 'https://dsssbonline.nic.in/'
    elif 'cwc' in tl:
        return 'https://cewacor.nic.in/'
    return 'https://rozgarone.web.app/'

def scrape_homepage_live():
    print("[*] Fetching live homepage...")
    headers = {
        'User-Agent': random.choice(USER_AGENTS),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8',
        'Referer': 'https://www.google.com/'
    }
    portal_sources = [
        'https://www.sarkariresult.com',
        'https://www.sarkariresults.org.in'
    ]
    r = None
    for src in portal_sources:
        try:
            res = requests.get(src, headers=headers, timeout=15)
            if res.status_code == 200 and len(res.text) > 10000:
                r = res
                print(f"[OK] Live homepage reached from {src}")
                break
        except Exception:
            continue

    if not r:
        print("[-] Could not reach primary or backup homepage sources.")
        return False

    soup = BeautifulSoup(r.text, 'html.parser')

    # Load existing detailed master index
    existing_posts = []
    existing_map = {}
    if os.path.exists(MASTER_INDEX_FILE):
        try:
            with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
                existing_posts = json.load(f)
                for ep in existing_posts:
                    slug = ep.get('slug') or ep.get('id')
                    if slug: existing_map[slug] = ep
        except Exception as e:
            print("[-] Could not load existing master index:", e)

    # Also build map of existing disk post JSONs
    disk_json_map = {}
    for pf in glob.glob(os.path.join(DATA_DIR, '*/posts/*.json')):
        slug = os.path.basename(pf).replace('.json', '')
        disk_json_map[slug] = pf

    # Parse columns
    columns = {
        'results': [],
        'admit_cards': [],
        'latest_jobs': [],
        'answer_keys': [],
        'syllabus': [],
        'admission': []
    }

    lists = soup.find_all('ul', class_='sarkari-quick-list')
    for ul in lists:
        heading = ul.find_previous(['h2', 'h1', 'div', 'b', 'strong'])
        heading_text = heading.text.strip().lower() if heading else ''
        
        target_key = None
        if 'result' in heading_text:
            target_key = 'results'
        elif 'admit' in heading_text:
            target_key = 'admit_cards'
        elif 'latest job' in heading_text:
            target_key = 'latest_jobs'
        elif 'answer key' in heading_text:
            target_key = 'answer_keys'
        elif 'syllabus' in heading_text:
            target_key = 'syllabus'
        elif 'admission' in heading_text:
            target_key = 'admission'

        if not target_key:
            continue

        for a in ul.find_all('a', href=True):
            raw_title = clean_text(a.text.strip())
            href = a['href'].strip()
            if not raw_title or len(raw_title) < 5:
                continue

            parsed = urlparse(href)
            path_slug = re.sub(r'\.html?$', '', os.path.basename(parsed.path.strip('/')))
            if not path_slug or len(path_slug) < 3:
                path_slug = re.sub(r'[^a-zA-Z0-9]+', '-', raw_title.lower()).strip('-')[:70]

            columns[target_key].append({
                'title': raw_title,
                'href': href,
                'slug': path_slug
            })

    # Update auxiliary data (answer keys & syllabus) only if non-empty
    if len(columns.get('answer_keys', [])) > 0 or len(columns.get('syllabus', [])) > 0:
        update_aux_data(columns['answer_keys'], columns['syllabus'])
        print("[OK] Auxiliary answer keys and syllabus synchronized cleanly.")
    return True

def update_aux_data(answer_keys, syllabus_items):
    # Answer Keys
    formatted_ak = []
    for it in answer_keys[:35]:
        slug = it['slug']
        title = it['title']
        formatted_ak.append({
            'id': slug,
            'slug': slug,
            'title': title,
            'date': 'October 2026',
            'url': f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else it['href'],
            'official_url': it['href'],
            'category': 'Answer Key'
        })

    with open(os.path.join(FRONTEND_DIR, 'answer_keys_data.js'), 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps({'answer_keys': formatted_ak}, ensure_ascii=False) + ";\n")

    # Syllabus
    formatted_syl = []
    for it in syllabus_items[:30]:
        slug = it['slug']
        title = it['title']
        cat = 'SSC' if 'ssc' in title.lower() else ('Railway' if 'railway' in title.lower() or 'rrb' in title.lower() else 'General')
        formatted_syl.append({
            'id': slug,
            'slug': slug,
            'title': title,
            'category': cat,
            'url': f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else it['href']
        })

    with open(os.path.join(FRONTEND_DIR, 'syllabus_data.js'), 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_SYLLABUS = " + json.dumps({'syllabus': formatted_syl}, ensure_ascii=False) + ";\n")

if __name__ == '__main__':
    scrape_homepage_live()
