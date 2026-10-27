import requests
from bs4 import BeautifulSoup
import re
import json
import os
from datetime import datetime

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}

def scrape_answer_keys():
    urls = ['https://sarkariresult.com.cm/answer-key/', 'https://www.sarkariresult.com/answerkey/']
    resp = None
    for url in urls:
        print(f"Scraping official Answer Keys from {url}...")
        try:
            r = requests.get(url, headers=headers, timeout=15)
            if r.status_code == 200 and len(r.text) > 10000:
                r.encoding = 'utf-8'
                resp = r
                break
        except Exception as e:
            print(f"[-] Could not reach Answer Keys URL {url}:", e)

    if not resp:
        return []

    soup = BeautifulSoup(resp.text, 'html.parser')
    answer_keys = []
    seen = set()

    # Find candidate list items
    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        title = a.get_text(strip=True)

        if not href or len(title) < 8:
            continue

        # Filter out navigation / non-answer-key links
        if any(w in href.lower() for w in ['contact', 'disclaimer', 'privacy', 'about', 'terms', 'sarkariresult.com/$']):
            continue

        if not href.startswith('http'):
            continue

        # Must have relevant keyword
        title_lower = title.lower()
        if not any(k in title_lower for k in ['answer key', 'key', 'response sheet', 'objection', 'paper with answer']):
            continue

        # Deduplicate
        if href in seen or title in seen:
            continue
        seen.add(href)
        seen.add(title)

        # Categorize
        cat = "General"
        if any(k in title_lower for k in ['ssc', 'cgl', 'chsl', 'mts', 'cpo', 'gd']):
            cat = "SSC"
        elif any(k in title_lower for k in ['railway', 'rrb', 'ntpc', 'alp', 'technician', 'group d']):
            cat = "Railway"
        elif any(k in title_lower for k in ['bank', 'ibps', 'sbi', 'rbi']):
            cat = "Banking"
        elif any(k in title_lower for k in ['upsc', 'nda', 'cds', 'civil services']):
            cat = "UPSC"
        elif any(k in title_lower for k in ['police', 'constable', 'si', 'daroga']):
            cat = "Police / Defence"
        elif any(k in title_lower for k in ['tet', 'ctet', 'teacher', 'bpsc tre']):
            cat = "Teaching"

        # Safe slug
        slug = re.sub(r'[^a-zA-Z0-9]+', '-', title_lower).strip('-')[:80]

        status = "Active & Live"
        if "final" in title_lower:
            status = "Final Answer Key"
        elif "provisional" in title_lower or "objection" in title_lower:
            status = "Objection Window Open"

        answer_keys.append({
            'title': title,
            'category': cat,
            'url': href,
            'slug': slug,
            'status': status,
            'date': "October 2026",
            'is_live': True
        })

        if len(answer_keys) >= 40:
            break

    print(f"[OK] Successfully parsed {len(answer_keys)} live answer keys.")

    # Write to frontend/answer_keys_data.js
    payload = {
        'updated_at': "21 October 2026, 00:30 IST",
        'total': len(answer_keys),
        'keys': answer_keys
    }

    with open('frontend/answer_keys_data.js', 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n")

    return answer_keys

if __name__ == '__main__':
    scrape_answer_keys()
