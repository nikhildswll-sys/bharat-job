import requests
from bs4 import BeautifulSoup
import re
import json
import os
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}

def scrape_syllabus():
    urls = ['https://sarkariresult.com.cm/syllabus/', 'https://www.sarkariresult.com/syllabus/']
    resp = None
    for url in urls:
        print(f"Scraping official Exam Syllabus from {url}...")
        try:
            r = requests.get(url, headers=headers, timeout=15)
            if r.status_code == 200 and len(r.text) > 10000:
                r.encoding = 'utf-8'
                resp = r
                break
        except Exception as e:
            print(f"[-] Could not reach Syllabus URL {url}:", e)

    if not resp:
        return []

    soup = BeautifulSoup(resp.text, 'html.parser')
    syllabus_items = []
    seen = set()

    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        title = a.get_text(strip=True)

        if not href or len(title) < 8:
            continue

        if any(w in href.lower() for w in ['contact', 'disclaimer', 'privacy', 'about', 'terms', 'sarkariresult.com/$']):
            continue

        if not href.startswith('http'):
            continue

        title_lower = title.lower()
        if not any(k in title_lower for k in ['syllabus', 'exam pattern', 'curriculum', 'scheme']):
            continue

        if href in seen or title in seen:
            continue
        seen.add(href)
        seen.add(title)

        cat = "General"
        if any(k in title_lower for k in ['ssc', 'cgl', 'chsl', 'mts', 'cpo', 'gd']):
            cat = "SSC"
        elif any(k in title_lower for k in ['railway', 'rrb', 'ntpc', 'alp', 'technician', 'group d']):
            cat = "Railway"
        elif any(k in title_lower for k in ['bank', 'ibps', 'sbi', 'rbi']):
            cat = "Banking"
        elif any(k in title_lower for k in ['upsc', 'nda', 'cds', 'ias', 'civil services']):
            cat = "UPSC"
        elif any(k in title_lower for k in ['police', 'constable', 'si']):
            cat = "Police / Defence"
        elif any(k in title_lower for k in ['tet', 'teacher', 'tgt', 'pgt', 'super tet']):
            cat = "Teaching"

        m = re.search(r'sarkariresult\.com(?:\.cm)?/([^/]+)/?', href)
        if m and m.group(1) != "syllabus" and len(m.group(1)) > 3:
            slug = m.group(1)
        else:
            slug = re.sub(r'[^a-zA-Z0-9]+', '-', title_lower).strip('-')[:80]

        stages = "Tier 1 & Tier 2"
        if "tier i" in title_lower or "prelims" in title_lower:
            stages = "Preliminary Exam"
        elif "main" in title_lower:
            stages = "Mains Written Exam"

        syllabus_items.append({
            'title': title,
            'category': cat,
            'url': f"posts/{slug}.html",
            'slug': slug,
            'pattern': stages,
            'subjects': ["General Intelligence & Reasoning", "Quantitative Aptitude", "General Awareness", "English / Hindi Comprehension"],
            'date': datetime.now().strftime("%B %Y")
        })

        if len(syllabus_items) >= 40:
            break

    print(f"[OK] Successfully parsed {len(syllabus_items)} live exam syllabus topics.")

    payload = {
        'updated_at': datetime.now().strftime("%d %B %Y, %H:%M IST"),
        'total': len(syllabus_items),
        'syllabus': syllabus_items
    }

    data_file = os.path.join(BASE_DIR, "frontend", "syllabus_data.js")
    with open(data_file, 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_SYLLABUS = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n")

if __name__ == "__main__":
    scrape_syllabus()
