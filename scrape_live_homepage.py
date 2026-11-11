"""

Scrape Live Homepage from SarkariResult

Directly captures real-time columns:

- Latest Jobs

- Admit Cards

- Results

- Answer Keys

- Syllabus

- Admission

And keeps frontend/home_data.js, frontend/data.js, and app.js 100% in sync with exact 1-to-1 ordering.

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
from datetime import datetime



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

    if not s: return ''

    s = str(s).replace('\u2013', '-').replace('\u2014', '-').replace('&#8211;', '-').replace('&#8212;', '-').replace('&amp;', '&')

    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', s, flags=re.IGNORECASE)

    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)

    s = re.sub(r'Sarkari\s*Result\s*Android\s*App', '', s, flags=re.IGNORECASE)

    s = re.sub(r'Sarkari\s*Result', '', s, flags=re.IGNORECASE)

    s = re.sub(r'SarkariResult\.Com', '', s, flags=re.IGNORECASE)

    s = re.sub(r'SarkariResult', '', s, flags=re.IGNORECASE)

    s = re.sub(r'\|\s*Official Portal', '', s, flags=re.IGNORECASE)

    s = re.sub(r'\|\s*$', '', s)

    return s.strip(' -|:\n\r\t')



def extract_columns_from_soup(soup):
    columns = {
        'results': [],
        'admit_cards': [],
        'latest_jobs': [],
        'answer_keys': [],
        'documents': [],
        'admission': [],
        'tenth_iti_jobs': [],
        'outsourcing_jobs': [],
        'syllabus': []
    }

    # Strategy 1: GenerateBlocks / WordPress Block Columns (modern SarkariResult layout)
    cols = soup.find_all('div', class_=lambda c: c and ('gb-grid-column' in c or 'wp-block-column' in c))
    for col in cols:
        h = col.find(['p', 'h1', 'h2', 'h3', 'h4', 'strong', 'b'], class_=lambda c: c and 'headline' in c)
        if not h:
            for tag in col.find_all(['p', 'h2', 'h3', 'h4', 'strong', 'b', 'div']):
                t = tag.get_text(' ', strip=True).lower()
                if any(k in t for k in ['result', 'admit', 'latest job', 'answer key', 'document', 'certificate', 'admission', '10th', 'iti', 'outsourcing', 'syllabus']):
                    h = tag
                    break
        if not h:
            continue

        h_txt = h.get_text(' ', strip=True).lower()

        target_key = None
        if 'document' in h_txt or 'certificate' in h_txt:
            target_key = 'documents'
        elif '10th' in h_txt or 'iti' in h_txt:
            target_key = 'tenth_iti_jobs'
        elif 'outsourcing' in h_txt:
            target_key = 'outsourcing_jobs'
        elif 'admission' in h_txt:
            target_key = 'admission'
        elif 'syllabus' in h_txt:
            target_key = 'syllabus'
        elif 'answer' in h_txt and 'key' in h_txt:
            target_key = 'answer_keys'
        elif 'result' in h_txt and 'admit' not in h_txt:
            target_key = 'results'
        elif 'admit' in h_txt:
            target_key = 'admit_cards'
        elif 'latest' in h_txt and 'job' in h_txt:
            target_key = 'latest_jobs'

        if not target_key or len(columns[target_key]) > 0:
            continue

        for a in col.find_all('a', href=True):
            raw_title = clean_text(a.get_text(strip=True))
            href = a['href'].strip()
            if not raw_title or len(raw_title) < 4:
                continue
            if raw_title.lower() in ['result', 'admit card', 'latest job', 'latest jobs', 'answer key', 'syllabus', 'admission', 'documents', 'view more', 'view all', 'more', 'click here']:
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

    # Strategy 2: Legacy fallback (lists with ul.sarkari-quick-list)
    if not any(len(v) > 0 for v in columns.values()):
        lists = soup.find_all('ul', class_='sarkari-quick-list')
        for ul in lists:
            heading = ul.find_previous(['h2', 'h1', 'div', 'b', 'strong'])
            heading_text = heading.text.strip().lower() if heading else ''
            target_key = None
            if 'document' in heading_text or 'certificate' in heading_text: target_key = 'documents'
            elif '10th' in heading_text or 'iti' in heading_text: target_key = 'tenth_iti_jobs'
            elif 'outsourcing' in heading_text: target_key = 'outsourcing_jobs'
            elif 'result' in heading_text: target_key = 'results'
            elif 'admit' in heading_text: target_key = 'admit_cards'
            elif 'latest job' in heading_text: target_key = 'latest_jobs'
            elif 'answer key' in heading_text: target_key = 'answer_keys'
            elif 'syllabus' in heading_text: target_key = 'syllabus'
            elif 'admission' in heading_text: target_key = 'admission'

            if not target_key:
                continue
            for a in ul.find_all('a', href=True):
                raw_title = clean_text(a.text.strip())
                href = a['href'].strip()
                if not raw_title or len(raw_title) < 4:
                    continue
                parsed = urlparse(href)
                path_slug = re.sub(r'\.html?$', '', os.path.basename(parsed.path.strip('/')))
                if not path_slug or len(path_slug) < 3:
                    path_slug = re.sub(r'[^a-zA-Z0-9]+', '-', raw_title.lower()).strip('-')[:70]
                columns[target_key].append({'title': raw_title, 'href': href, 'slug': path_slug})

    return columns

def scrape_homepage_live():

    print("[*] Fetching live homepage from SarkariResult...")

    headers = {

        'User-Agent': random.choice(USER_AGENTS),

        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',

        'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8',

        'Referer': 'https://www.google.com/'

    }

    portal_sources = [
        ('https://sarkariresult.com.cm', 4),
        ('https://www.sarkariresult.com', 12),
        ('https://www.sarkariresults.org.in', 10)
    ]

    r = None

    for src, t_out in portal_sources:

        try:

            res = requests.get(src, headers=headers, timeout=t_out)

            if res.status_code == 200 and len(res.text) > 5000:

                r = res

                print(f"[OK] Live homepage reached from {src}")

                break

        except Exception as e:

            print(f"[-] {src} unreachable ({type(e).__name__}). Trying next...")

        except Exception as e:

            print(f"[-] Could not reach {src}: {e}")

            continue



    if not r:

        print("[-] Could not reach primary or backup homepage sources.")

        return False



    soup = BeautifulSoup(r.text, 'html.parser')

    columns = extract_columns_from_soup(soup)



    print(f"[OK] Extracted live columns: Latest Jobs={len(columns['latest_jobs'])}, Admit Cards={len(columns['admit_cards'])}, Results={len(columns['results'])}")



    # Update auxiliary data (answer keys & syllabus)

    if len(columns.get('answer_keys', [])) > 0 or len(columns.get('syllabus', [])) > 0:

        update_aux_data(columns['answer_keys'], columns['syllabus'])

        print("[OK] Auxiliary answer keys and syllabus synchronized cleanly.")



    # Update home_data.js and app.js ordering if columns are extracted

    if len(columns['latest_jobs']) > 0:

        sync_homepage_datasets(columns)



    return True



def sync_homepage_datasets(columns):

    home_data_path = os.path.join(FRONTEND_DIR, 'home_data.js')

    if not os.path.exists(home_data_path): return



    try:

        with open(home_data_path, 'r', encoding='utf-8') as f:

            t = f.read()

        prefix = '// RozgarOne Home Feed - Auto-synced strictly from sarkariresult.com.cm\nwindow.BHARAT_HOME_JOBS = '

        existing_home = []

        p = t.find('[')

        rp = t.rfind(']')

        if p != -1 and rp != -1:

            try:

                existing_home = json.loads(t[p:rp+1])

            except Exception:

                existing_home = []

        existing_map = {j.get('id') or j.get('slug'): j for j in existing_home}



        # Also merge master_index map so newly scraped jobs are immediately included in home_data

        master_posts = []

        if os.path.exists(MASTER_INDEX_FILE):

            try:

                with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as mf:

                    master_posts = json.load(mf)

                    for mp in master_posts:

                        mid = mp.get('id') or mp.get('slug')

                        if mid:

                            if mid not in existing_map:

                                existing_map[mid] = mp

                            else:

                                for key in ['important_dates', 'last_date', 'deadline', 'official_url', 'apply_online', 'total_vacancies']:

                                    if key in mp and (key not in existing_map[mid] or not existing_map[mid][key]):

                                        existing_map[mid][key] = mp[key]

            except Exception as mex:

                print("[-] Could not merge master_index:", mex)



        ordered_latest = [item['slug'] for item in columns.get('latest_jobs', [])]

        ordered_admit = [item['slug'] for item in columns.get('admit_cards', [])]

        ordered_result = [item['slug'] for item in columns.get('results', [])]



        new_home_list = []

        seen = set()



        def extract_deadline_info(j):

            last_d = j.get('last_date')

            if not last_d and isinstance(j.get('important_dates'), dict):

                for k, v in j['important_dates'].items():

                    if 'last date' in k.lower():

                        last_d = v

                        break

            if not last_d:

                return j.get('deadline'), last_d

            m1 = re.search(r'(\d{1,2})[\/\.-](\d{1,2})[\/\.-](\d{4})', str(last_d))

            dt = None

            if m1:

                try:

                    dt = datetime(int(m1.group(3)), int(m1.group(2)), int(m1.group(1))).date()

                except Exception:

                    pass

            if not dt:

                m2 = re.search(r'(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', str(last_d))

                if m2:

                    try:

                        dt = datetime.strptime(f"{m2.group(1)} {m2.group(2)} {m2.group(3)}", '%d %B %Y').date()

                    except Exception:

                        try:

                            dt = datetime.strptime(f"{m2.group(1)} {m2.group(2)[:3]} {m2.group(3)}", '%d %b %Y').date()

                        except Exception:

                            pass

            if dt:

                return dt.strftime('%Y-%m-%d'), str(last_d)

            return j.get('deadline'), str(last_d)



        def sanitize_home_job(j):

            keys_to_keep = [

                'id', 'slug', 'title', 'short_title', 'organization', 'cat', 'category_id',

                'total_vacancies', 'post_date', 'update_date', 'status', 'last_date', 'deadline',

                'important_dates', 'is_trending', 'is_closing', 'is_expired', 'official_url',

                'apply_online', 'download_notification', 'source_url'

            ]

            d_str, l_str = extract_deadline_info(j)

            if d_str: j['deadline'] = d_str

            if l_str: j['last_date'] = l_str



            cleaned = {k: j[k] for k in keys_to_keep if k in j and j[k] is not None}

            if 'cat' not in cleaned and 'category_id' in cleaned:

                cleaned['cat'] = cleaned['category_id']

            return cleaned



        for s in ordered_latest + ordered_admit + ordered_result:

            if s not in seen and s in existing_map:

                new_home_list.append(sanitize_home_job(existing_map[s]))

                seen.add(s)



        # Ensure active closing-soon jobs (0 to 14 days left) are always included for the homepage card

        today_date = datetime.now().date()

        for mp in master_posts:

            s = mp.get('slug') or mp.get('id')

            if s and s not in seen and not mp.get('is_expired'):

                d_str, l_str = extract_deadline_info(mp)

                if d_str:

                    try:

                        dt = datetime.strptime(d_str, '%Y-%m-%d').date()

                        diff = (dt - today_date).days

                        if 0 <= diff <= 12:

                            mp['is_closing'] = True

                            new_home_list.append(sanitize_home_job(mp))

                            seen.add(s)

                    except Exception:

                        pass



        # Remaining active jobs (capped at 130 for instant mobile page load)

        for s, j in existing_map.items():

            if len(new_home_list) >= 130:

                break

            if s not in seen and not j.get('is_expired'):

                new_home_list.append(sanitize_home_job(j))

                seen.add(s)



        with open(home_data_path, 'w', encoding='utf-8') as f:

            f.write(prefix + json.dumps(new_home_list, separators=(',', ':'), ensure_ascii=False) + ';\n')



        # Update window.SARKARI_SLUG_ORDER in app.js

        app_js_path = os.path.join(FRONTEND_DIR, 'app.js')

        if os.path.exists(app_js_path):

            with open(app_js_path, 'r', encoding='utf-8') as f:

                app_content = f.read()



            new_order = {

                'latest_jobs': ordered_latest,

                'admit_cards': ordered_admit,

                'results': ordered_result,

                'answer_keys': [item['slug'] for item in columns.get('answer_keys', [])],

                'syllabus': [item['slug'] for item in columns.get('syllabus', [])],

                'admission': [item['slug'] for item in columns.get('admission', [])]

            }

            order_js = f"window.SARKARI_SLUG_ORDER = {json.dumps(new_order, ensure_ascii=False)};\n"

            if 'window.SARKARI_SLUG_ORDER' in app_content:

                app_content = re.sub(r'window\.SARKARI_SLUG_ORDER\s*=\s*\{.*?\};?\n?', order_js, app_content, flags=re.DOTALL)

            else:

                app_content = order_js + app_content



            with open(app_js_path, 'w', encoding='utf-8') as f:

                f.write(app_content)



            order_js_path = os.path.join(FRONTEND_DIR, 'sarkari_order.js')

            with open(order_js_path, 'w', encoding='utf-8') as f:

                f.write(f"window.SARKARI_SLUG_ORDER = {json.dumps(new_order, ensure_ascii=False, indent=2)};\n")



        print("[OK] Homepage datasets and exact SarkariResult order synchronized successfully.")

    except Exception as e:

        print("[-] sync_homepage_datasets error:", e)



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

