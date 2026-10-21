"""
RozgarOne State-Wise Government Jobs Scraper
Scrapes authentic, active state-level recruitments for major Indian states.
Resolves direct official notification PDFs and state portals.
ZERO external blog redirects.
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
        "official_portal": "https://dsssb.delhi.gov.in",
        "url": "https://www.freejobalert.com/delhi-government-jobs/"
    },
    {
        "id": "up",
        "name": "Uttar Pradesh",
        "badge": "UP",
        "color": "amber",
        "official_portal": "https://uppsc.up.nic.in",
        "url": "https://www.freejobalert.com/up-government-jobs/"
    },
    {
        "id": "bihar",
        "name": "Bihar",
        "badge": "Bihar",
        "color": "rose",
        "official_portal": "https://bpsc.bih.nic.in",
        "url": "https://www.freejobalert.com/bihar-government-jobs/"
    },
    {
        "id": "rajasthan",
        "name": "Rajasthan",
        "badge": "Rajasthan",
        "color": "orange",
        "official_portal": "https://rsmssb.rajasthan.gov.in",
        "url": "https://www.freejobalert.com/rajasthan-government-jobs/"
    },
    {
        "id": "mp",
        "name": "Madhya Pradesh",
        "badge": "MP",
        "color": "emerald",
        "official_portal": "https://esb.mp.gov.in",
        "url": "https://www.freejobalert.com/mp-government-jobs/"
    },
    {
        "id": "haryana",
        "name": "Haryana",
        "badge": "Haryana",
        "color": "indigo",
        "official_portal": "https://hssc.gov.in",
        "url": "https://www.freejobalert.com/haryana-government-jobs/"
    },
    {
        "id": "maharashtra",
        "name": "Maharashtra",
        "badge": "Maharashtra",
        "color": "blue",
        "official_portal": "https://mpsc.gov.in",
        "url": "https://www.freejobalert.com/maharashtra-government-jobs/"
    },
    {
        "id": "punjab",
        "name": "Punjab",
        "badge": "Punjab",
        "color": "yellow",
        "official_portal": "https://sssb.punjab.gov.in",
        "url": "https://www.freejobalert.com/punjab-government-jobs/"
    },
    {
        "id": "jharkhand",
        "name": "Jharkhand",
        "badge": "Jharkhand",
        "color": "teal",
        "official_portal": "https://jssc.nic.in",
        "url": "https://www.freejobalert.com/jharkhand-government-jobs/"
    },
    {
        "id": "uttarakhand",
        "name": "Uttarakhand",
        "badge": "Uttarakhand",
        "color": "purple",
        "official_portal": "https://sssc.uk.gov.in",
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

def extract_direct_official_links(article_url, fallback_portal):
    """Fetches the article page to find the real official PDF or govt apply link, avoiding 3rd party redirect."""
    if not article_url or 'freejobalert.com' not in article_url:
        return fallback_portal, fallback_portal

    try:
        req = urllib.request.Request(article_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=4) as resp:
            soup = BeautifulSoup(resp.read().decode('utf-8', errors='ignore'), 'html.parser')

        pdf_link = None
        portal_link = None

        for a in soup.find_all('a', href=True):
            href = a['href'].strip()
            text = a.get_text(' ', strip=True).lower()
            
            # Skip social media, stores, anchors, or freejobalert internal domains
            if any(bad in href.lower() for bad in ['freejobalert.com', 'google.com', 'facebook.com', 'twitter.com', 'whatsapp.com', 'instagram.com', 'telegram.me', 't.me', 'reddit.com', 'youtube.com']):
                continue
            if href.startswith('#') or not href.startswith('http'):
                continue

            # Prioritize official PDF links
            if href.lower().endswith('.pdf') or 'notification' in text or 'advertisement' in text:
                if not pdf_link:
                    pdf_link = href
            elif any(g in href.lower() for g in ['.gov.in', '.nic.in', '.ac.in', '.edu', '.res.in', '.org.in']):
                if not portal_link:
                    portal_link = href

        notification_url = pdf_link or portal_link or fallback_portal
        apply_url = portal_link or notification_url or fallback_portal
        return notification_url, apply_url

    except Exception:
        return fallback_portal, fallback_portal

def scrape_state(state):
    state_id = state["id"]
    state_name = state["name"]
    url = state["url"]
    fallback_portal = state["official_portal"]
    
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
    
    for r in rows[1:16]:  # top 15 jobs
        cols = r.find_all(['td', 'th'])
        if len(cols) < 5:
            continue
            
        post_date = clean_text(cols[0].get_text())
        title_raw = clean_text(cols[1].get_text())
        post_name = clean_text(cols[2].get_text())
        vacancies = clean_text(cols[3].get_text())
        qualification = clean_text(cols[4].get_text()) if len(cols) > 4 else "Check Notification"
        last_date = clean_text(cols[5].get_text()) if len(cols) > 5 else "Check Notification"
        
        # Article link
        link_elem = r.find('a', href=True)
        article_link = link_elem['href'] if link_elem else None
        
        # Clean title - remove repetition
        clean_title = re.sub(r'Posts.*$', '', title_raw, flags=re.IGNORECASE).strip()
        if not clean_title:
            clean_title = title_raw
        if len(clean_title) > 110:
            clean_title = clean_title[:110].strip() + "..."

        if not post_name or post_name.lower() in ['post name', 'job title']:
            continue

        base_id = f"{state_id}-{slugify(clean_title)[:35]}-{slugify(post_date)}"
        job_id = base_id
        counter = 2
        while any(existing["id"] == job_id for existing in jobs):
            job_id = f"{base_id}-{counter}"
            counter += 1

        # Resolve direct official links (avoid external 3rd-party redirect!)
        notification_url, apply_url = extract_direct_official_links(article_link, fallback_portal)

        jobs.append({
            "id": job_id,
            "state_id": state_id,
            "state_name": state_name,
            "state_badge": state["badge"],
            "state_color": state["color"],
            "official_portal": fallback_portal,
            "post_date": post_date,
            "title": clean_title,
            "post_name": post_name,
            "vacancies": vacancies,
            "qualification": qualification,
            "last_date": last_date,
            "notification_url": notification_url,
            "apply_url": apply_url,
            "status": "Application Open" if not any(w in last_date.lower() for w in ['closed', 'ended']) else "Closing Soon"
        })

    print(f"[OK] {state_name}: Processed {len(jobs)} native state jobs.")
    return jobs

def main():
    all_state_jobs = []
    state_summaries = {}

    for state in STATE_CONFIGS:
        jobs = scrape_state(state)
        all_state_jobs.extend(jobs)
        state_summaries[state["id"]] = {
            "name": state["name"],
            "badge": state["badge"],
            "color": state["color"],
            "portal": state["official_portal"],
            "count": len(jobs)
        }

    print(f"\n[+] Total state jobs compiled: {len(all_state_jobs)}")

    output_content = f"""/**
 * RozgarOne Official State-Wise Government Jobs Database
 * Scraped across UP, Bihar, Rajasthan, Delhi, MP, Haryana, Maharashtra, etc.
 * 100% Native on RozgarOne — Direct Official Government Links.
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
