"""
RozgarOne State-Wise Government Jobs Scraper
Scrapes authentic, active state-level recruitments for major Indian states.
Outputs to frontend/state_jobs_data.js
"""

import urllib.request
import json
import re
import os
import sys
from bs4 import BeautifulSoup
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
OUTPUT_FILE = os.path.join(FRONTEND_DIR, "state_jobs_data.js")

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8'
}

STATE_CONFIGS = [
    {
        "id": "delhi",
        "name": "Delhi NCR",
        "badge": "Delhi",
        "color": "sky",
        "url": "https://www.freejobalert.com/delhi-government-jobs/"
    },
    {
        "id": "up",
        "name": "Uttar Pradesh",
        "badge": "UP",
        "color": "amber",
        "url": "https://www.freejobalert.com/up-government-jobs/"
    },
    {
        "id": "bihar",
        "name": "Bihar",
        "badge": "Bihar",
        "color": "rose",
        "url": "https://www.freejobalert.com/bihar-government-jobs/"
    },
    {
        "id": "rajasthan",
        "name": "Rajasthan",
        "badge": "Rajasthan",
        "color": "orange",
        "url": "https://www.freejobalert.com/rajasthan-government-jobs/"
    },
    {
        "id": "mp",
        "name": "Madhya Pradesh",
        "badge": "MP",
        "color": "emerald",
        "url": "https://www.freejobalert.com/mp-government-jobs/"
    },
    {
        "id": "haryana",
        "name": "Haryana",
        "badge": "Haryana",
        "color": "indigo",
        "url": "https://www.freejobalert.com/haryana-government-jobs/"
    },
    {
        "id": "maharashtra",
        "name": "Maharashtra",
        "badge": "Maharashtra",
        "color": "blue",
        "url": "https://www.freejobalert.com/maharashtra-government-jobs/"
    },
    {
        "id": "punjab",
        "name": "Punjab",
        "badge": "Punjab",
        "color": "yellow",
        "url": "https://www.freejobalert.com/punjab-government-jobs/"
    },
    {
        "id": "jharkhand",
        "name": "Jharkhand",
        "badge": "Jharkhand",
        "color": "teal",
        "url": "https://www.freejobalert.com/jharkhand-government-jobs/"
    },
    {
        "id": "uttarakhand",
        "name": "Uttarakhand",
        "badge": "Uttarakhand",
        "color": "purple",
        "url": "https://www.freejobalert.com/uttarakhand-government-jobs/"
    }
]

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def scrape_state(state):
    state_id = state["id"]
    state_name = state["name"]
    url = state["url"]
    
    print(f"[*] Fetching state: {state_name} ({url})...")
    req = urllib.request.Request(url, headers=HEADERS)
    
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"[-] Failed to fetch {state_name}: {e}")
        return []

    soup = BeautifulSoup(html, 'html.parser')
    table = soup.find('table')
    if not table:
        print(f"[-] No table found for {state_name}")
        return []

    jobs = []
    rows = table.find_all('tr')
    
    for r in rows[1:]:  # skip header
        cols = r.find_all(['td', 'th'])
        if len(cols) < 5:
            continue
            
        post_date = clean_text(cols[0].get_text())
        title_raw = clean_text(cols[1].get_text())
        post_name = clean_text(cols[2].get_text())
        vacancies = clean_text(cols[3].get_text())
        qualification = clean_text(cols[4].get_text()) if len(cols) > 4 else "Check Notification"
        last_date = clean_text(cols[5].get_text()) if len(cols) > 5 else "Check Notification"
        
        # Extract link
        link_elem = r.find('a', href=True)
        link = link_elem['href'] if link_elem else url
        
        # Clean title - remove repetition
        clean_title = re.sub(r'Posts.*$', '', title_raw, flags=re.IGNORECASE).strip()
        if not clean_title:
            clean_title = title_raw
        if len(clean_title) > 120:
            clean_title = clean_title[:120].strip() + "..."

        if not post_name or post_name.lower() in ['post name', 'job title']:
            continue

        job_id = f"{state_id}-{slugify(post_name)[:30]}-{slugify(post_date)}"

        jobs.append({
            "id": job_id,
            "state_id": state_id,
            "state_name": state_name,
            "state_badge": state["badge"],
            "state_color": state["color"],
            "post_date": post_date,
            "title": clean_title,
            "post_name": post_name,
            "vacancies": vacancies,
            "qualification": qualification,
            "last_date": last_date,
            "link": link
        })

    print(f"[OK] {state_name}: Found {len(jobs)} active jobs.")
    return jobs

def main():
    all_state_jobs = []
    state_summaries = {}

    for state in STATE_CONFIGS:
        jobs = scrape_state(state)
        # Keep top 15 freshest jobs per state
        fresh_jobs = jobs[:15]
        all_state_jobs.extend(fresh_jobs)
        state_summaries[state["id"]] = {
            "name": state["name"],
            "badge": state["badge"],
            "color": state["color"],
            "count": len(jobs)
        }

    # Sort all by recency
    print(f"\n[+] Total state jobs scraped: {len(all_state_jobs)}")

    output_content = f"""/**
 * RozgarOne Official State-Wise Government Jobs Database
 * Scraped across UP, Bihar, Rajasthan, Delhi, MP, Haryana, Maharashtra, etc.
 * Auto-synced for 24/7 accuracy.
 */

window.ROZGAR_STATE_SUMMARIES = {json.dumps(state_summaries, indent=4, ensure_ascii=False)};

window.ROZGAR_STATE_JOBS = {json.dumps(all_state_jobs, indent=4, ensure_ascii=False)};

if (typeof module !== 'undefined' && module.exports) {{
    module.exports = {{
        summaries: window.ROZGAR_STATE_SUMMARIES,
        jobs: window.ROZGAR_STATE_JOBS
    }};
}}
"""

    os.makedirs(FRONTEND_DIR, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(output_content)

    print(f"[SUCCESS] Written to {OUTPUT_FILE} ({os.path.getsize(OUTPUT_FILE)/1024:.1f} KB)")

if __name__ == "__main__":
    main()
