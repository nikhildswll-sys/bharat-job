"""
Live Sync for SarkariResult (RozgarOne Engine)
Syncs strictly from primary source https://sarkariresult.com.cm:
1. Admit Cards
2. Results
3. Latest Jobs
4. Answer Keys
5. Documents & Citizen Services (NIELIT, Scholarship, Aadhar, PAN, Caste/Income)
6. Admission & Entrance Exams (NTA UGC NET, CLAT, JEE Mains, BLET)
7. 10th & ITI Jobs (RRB NTPC 10+2, UPSSSC Inter Level, MP Police, Safai Karmchari)
8. Outsourcing & Contract Jobs (UP ECCE Educators, Contract Vacancies)
9. Exam Syllabus & Pattern (UPESSC, RRB NTPC, BPSC Teacher)
"""

import os
import sys
import re
import json
import time
import random
import requests
import subprocess
from bs4 import BeautifulSoup
from urllib.parse import urlparse

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")

from scraper.parser import parse_post_details, clean_text
from scrape_live_homepage import extract_columns_from_soup
import generate_all

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8'
}

def fetch_category_links(section_url, max_items=30):
    try:
        r = requests.get(section_url, headers=HEADERS, timeout=12)
        if r.status_code != 200:
            return []
        soup = BeautifulSoup(r.text, 'html.parser')
        content = soup.find('div', id='content') or soup
        items = []
        seen_slugs = set()
        
        for a in content.find_all('a', href=True):
            raw_title = clean_text(a.get_text(strip=True))
            href = a['href'].strip()
            if not raw_title or len(raw_title) < 5:
                continue
            if any(k in raw_title.lower() for k in ['sarkari result', 'telegram', 'whatsapp', 'youtube', 'apple', 'android', 'view more', 'click here', 'home', 'contact']):
                continue
            if not any(k in href for k in ['sarkariresult.com', '/2026/', '/2025/', '/2027/', '/ssc/', '/upsc/', '/railway/', '/force/', '/bank/']):
                continue

            parsed = urlparse(href)
            slug = re.sub(r'\.html?$', '', os.path.basename(parsed.path.rstrip('/')))
            if not slug or slug in seen_slugs or slug in ['latestjob', 'admitcard', 'result', 'answerkey', 'syllabus', 'admission', 'important']:
                continue

            clean_title = re.sub(r'\s*\|\s*Last Date\s*:\s*[\d/]+', '', raw_title, flags=re.I).strip()
            seen_slugs.add(slug)
            items.append({
                'title': clean_title,
                'href': href if href.startswith('http') else ('https://www.sarkariresult.com' + href),
                'slug': slug
            })
            if len(items) >= max_items:
                break
        return items
    except Exception as e:
        print(f"[-] Error fetching {section_url}: {e}")
        return []

def sync_live_portal():
    print("[*] Fetching live homepage strictly from official source https://www.sarkariresult.com...")
    cols = None
    try:
        official_jobs = fetch_category_links('https://www.sarkariresult.com/latestjob/', 30)
        official_admits = fetch_category_links('https://www.sarkariresult.com/admitcard/', 30)
        official_results = fetch_category_links('https://www.sarkariresult.com/result/', 30)
        
        if official_jobs and official_admits:
            cols = {
                'latest_jobs': official_jobs,
                'admit_cards': official_admits,
                'results': official_results,
                'admission': fetch_category_links('https://www.sarkariresult.com/admission/', 20),
                'syllabus': fetch_category_links('https://www.sarkariresult.com/syllabus/', 20),
                'answer_keys': fetch_category_links('https://www.sarkariresult.com/answerkey/', 20),
                'documents': fetch_category_links('https://www.sarkariresult.com/important/', 20),
                'tenth_iti_jobs': [],
                'outsourcing_jobs': []
            }
            for it in cols['latest_jobs']:
                t_low = it['title'].lower()
                if any(k in t_low for k in ['10th', '12th', 'iti', 'apprentice', 'driver', 'constable', 'safai', 'tradesman']):
                    cols['tenth_iti_jobs'].append(it)
                if any(k in t_low for k in ['ecce', 'educator', 'outsourcing', 'contract', 'contractual', 'guest teacher']):
                    cols['outsourcing_jobs'].append(it)
            print(f"[OK] Live official extracted: Admit Cards: {len(cols['admit_cards'])}, Results: {len(cols['results'])}, Latest Jobs: {len(cols['latest_jobs'])}, Documents: {len(cols.get('documents', []))}, Admission: {len(cols.get('admission', []))}, 10th/ITI: {len(cols.get('tenth_iti_jobs', []))}, Outsourcing: {len(cols.get('outsourcing_jobs', []))}, Syllabus: {len(cols.get('syllabus', []))}")
    except Exception as e:
        print(f"[-] Error reaching official www.sarkariresult.com: {e}")

    if not cols or not cols.get('admit_cards'):
        print("[*] Falling back to backup source https://sarkariresult.com.cm...")
        for attempt in range(3):
            try:
                res = requests.get('https://sarkariresult.com.cm', headers=HEADERS, timeout=15)
                res.encoding = 'utf-8'
                soup = BeautifulSoup(res.text, 'html.parser')
                cols = extract_columns_from_soup(soup)
                if cols.get('admit_cards') and len(cols['admit_cards']) > 0:
                    break
            except Exception as e:
                time.sleep(2)

    if not cols or not cols.get('admit_cards'):
        print("[-] Primary sources temporary network pause.")
        return

    # Load master index
    master_posts = []
    if os.path.exists(MASTER_INDEX_FILE):
        with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
            master_posts = json.load(f)

    master_map = {p.get('slug') or p.get('id'): p for p in master_posts}
    updated_or_added_slugs = set()

    # 1. Process Admit Cards (High Priority)
    print("\n--- Processing Live Admit Cards ---")
    admit_slugs_in_order = []
    for it in cols['admit_cards']:
        slug = it['slug']
        href = it['href']
        title = it['title']
        admit_slugs_in_order.append(slug)

        existing = master_map.get(slug)
        needs_fetch = False
        if not existing:
            needs_fetch = True
            print(f"[+] Missing Admit Card: {slug} ({title[:50]})")
        else:
            cat = existing.get('category_id') or existing.get('cat')
            ex_title = existing.get('title') or ''
            imp_links = existing.get('important_links', {})
            has_admit_link = bool(imp_links.get('download_admit_card')) if isinstance(imp_links, dict) else False
            if cat != 'admit_cards' or not has_admit_link or 'admit' not in ex_title.lower():
                needs_fetch = True
                print(f"[!] Upgrading existing post to Admit Card: {slug}")

        if needs_fetch:
            try:
                time.sleep(random.uniform(0.4, 0.9))
                post_r = requests.get(href, headers=HEADERS, timeout=12)
                if post_r.status_code == 200:
                    parsed = parse_post_details(post_r.text, href, "admit_cards")
                    parsed["id"] = slug
                    parsed["slug"] = slug
                    parsed["category_id"] = "admit_cards"
                    parsed["status"] = "Admit Card Out"
                    if not parsed.get("title") or len(parsed["title"]) < 5:
                        parsed["title"] = title
                    parsed["short_title"] = title

                    p_dir = os.path.join(DATA_DIR, "admit_cards", "posts")
                    os.makedirs(p_dir, exist_ok=True)
                    with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                        json.dump(parsed, pf, indent=2, ensure_ascii=False)

                    master_map[slug] = parsed
                    updated_or_added_slugs.add(slug)
                    print(f"  [OK] Successfully saved admit card: {parsed['title'][:70]}")
            except Exception as e:
                print(f"  [-] Failed fetching {href}: {e}")

    # 2. Process Results (High Priority)
    print("\n--- Processing Live Results ---")
    result_slugs_in_order = []
    for it in cols['results']:
        slug = it['slug']
        href = it['href']
        title = it['title']
        result_slugs_in_order.append(slug)

        existing = master_map.get(slug)
        needs_fetch = False
        if not existing:
            needs_fetch = True
            print(f"[+] Missing Result: {slug} ({title[:50]})")
        else:
            cat = existing.get('category_id') or existing.get('cat')
            ex_title = existing.get('title') or ''
            imp_links = existing.get('important_links', {})
            has_result_link = bool(imp_links.get('download_result')) if isinstance(imp_links, dict) else False
            if cat != 'results' or not has_result_link or ('result' not in ex_title.lower() and 'marks' not in ex_title.lower() and 'score' not in ex_title.lower()):
                needs_fetch = True
                print(f"[!] Upgrading existing post to Result: {slug}")

        if needs_fetch:
            try:
                time.sleep(random.uniform(0.4, 0.9))
                post_r = requests.get(href, headers=HEADERS, timeout=12)
                if post_r.status_code == 200:
                    parsed = parse_post_details(post_r.text, href, "results")
                    parsed["id"] = slug
                    parsed["slug"] = slug
                    parsed["category_id"] = "results"
                    parsed["status"] = "Result Declared"
                    if not parsed.get("title") or len(parsed["title"]) < 5:
                        parsed["title"] = title
                    parsed["short_title"] = title

                    p_dir = os.path.join(DATA_DIR, "results", "posts")
                    os.makedirs(p_dir, exist_ok=True)
                    with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                        json.dump(parsed, pf, indent=2, ensure_ascii=False)

                    master_map[slug] = parsed
                    updated_or_added_slugs.add(slug)
                    print(f"  [OK] Successfully saved result: {parsed['title'][:70]}")
            except Exception as e:
                print(f"  [-] Failed fetching {href}: {e}")

    # 3. Process Latest Jobs (Top 25)
    print("\n--- Processing Live Latest Jobs ---")
    latest_slugs_in_order = []
    for it in cols['latest_jobs'][:25]:
        slug = it['slug']
        href = it['href']
        title = it['title']
        latest_slugs_in_order.append(slug)

        existing = master_map.get(slug)
        needs_fetch = False
        if not existing:
            needs_fetch = True
            print(f"[+] Missing Job: {slug} ({title[:50]})")
        else:
            imp_links = existing.get('important_links', {})
            has_apply = bool(imp_links.get('apply_online')) if isinstance(imp_links, dict) else False
            has_notif = bool(imp_links.get('download_notification')) if isinstance(imp_links, dict) else False
            if not has_apply or not has_notif:
                needs_fetch = True

        if needs_fetch:
            try:
                time.sleep(random.uniform(0.4, 0.9))
                post_r = requests.get(href, headers=HEADERS, timeout=12)
                if post_r.status_code == 200:
                    parsed = parse_post_details(post_r.text, href, "latest_jobs")
                    parsed["id"] = slug
                    parsed["slug"] = slug
                    parsed["category_id"] = "latest_jobs"
                    parsed["status"] = "Application Open"
                    if not parsed.get("title") or len(parsed["title"]) < 5:
                        parsed["title"] = title
                    parsed["short_title"] = title

                    p_dir = os.path.join(DATA_DIR, "latest_jobs", "posts")
                    os.makedirs(p_dir, exist_ok=True)
                    with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                        json.dump(parsed, pf, indent=2, ensure_ascii=False)

                    master_map[slug] = parsed
                    updated_or_added_slugs.add(slug)
                    print(f"  [OK] Successfully saved job: {parsed['title'][:70]}")
            except Exception as e:
                print(f"  [-] Failed fetching {href}: {e}")

    # Helper function for new sections
    def process_generic_category(cat_key, category_id, default_status, max_items=25):
        print(f"\n--- Processing Live {cat_key} ({category_id}) ---")
        slugs_in_order = []
        for it in cols.get(cat_key, [])[:max_items]:
            slug = it['slug']
            href = it['href']
            title = it['title']
            slugs_in_order.append(slug)

            existing = master_map.get(slug)
            needs_fetch = False
            if not existing:
                needs_fetch = True
                print(f"[+] Missing {cat_key}: {slug} ({title[:50]})")
            else:
                if not existing.get('category_id'):
                    existing['category_id'] = category_id
                if not existing.get('status'):
                    existing['status'] = default_status

            if needs_fetch:
                try:
                    time.sleep(random.uniform(0.3, 0.8))
                    post_r = requests.get(href, headers=HEADERS, timeout=12)
                    if post_r.status_code == 200:
                        parsed = parse_post_details(post_r.text, href, category_id)
                        parsed["id"] = slug
                        parsed["slug"] = slug
                        parsed["category_id"] = category_id
                        parsed["status"] = default_status
                        if not parsed.get("title") or len(parsed["title"]) < 5:
                            parsed["title"] = title
                        parsed["short_title"] = title

                        p_dir = os.path.join(DATA_DIR, category_id, "posts")
                        os.makedirs(p_dir, exist_ok=True)
                        with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                            json.dump(parsed, pf, indent=2, ensure_ascii=False)

                        master_map[slug] = parsed
                        updated_or_added_slugs.add(slug)
                        print(f"  [OK] Saved {cat_key}: {parsed['title'][:60]}")
                except Exception as e:
                    print(f"  [-] Failed fetching {href}: {e}")
        return slugs_in_order

    # 4. Process Admission
    admission_slugs_in_order = process_generic_category('admission', 'admissions', 'Admission Open')

    # 5. Process Documents & Citizen Services
    documents_slugs_in_order = process_generic_category('documents', 'documents', 'Active Service')

    # 6. Process 10th / ITI Jobs
    tenth_slugs_in_order = process_generic_category('tenth_iti_jobs', '10th_iti_jobs', 'Application Open')

    # 7. Process Outsourcing Jobs
    outsourcing_slugs_in_order = process_generic_category('outsourcing_jobs', 'outsourcing_jobs', 'Application Open')

    # 8. Process Exam Syllabus
    syllabus_slugs_in_order = process_generic_category('syllabus', 'syllabus', 'Syllabus Available')

    # Reassemble master_posts
    # Strict ordering: priority slugs first, then remaining
    ordered_master = []
    seen = set()
    priority_slugs = (
        latest_slugs_in_order +
        admit_slugs_in_order +
        result_slugs_in_order +
        tenth_slugs_in_order +
        outsourcing_slugs_in_order +
        admission_slugs_in_order +
        documents_slugs_in_order +
        syllabus_slugs_in_order
    )
    for s in priority_slugs:
        if s in master_map and s not in seen:
            ordered_master.append(master_map[s])
            seen.add(s)

    for p in master_posts:
        s = p.get('slug') or p.get('id')
        if s and s not in seen and s in master_map:
            ordered_master.append(master_map[s])
            seen.add(s)

    for s, p in master_map.items():
        if s not in seen:
            ordered_master.append(p)
            seen.add(s)

    print(f"\n[OK] Total master posts assembled: {len(ordered_master)}")
    with open(MASTER_INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(ordered_master, f, indent=2, ensure_ascii=False)
    print(f"[OK] Wrote {MASTER_INDEX_FILE}")

    # Generate frontend/sarkari_order.js strictly from sarkariresult.com.cm
    sarkari_order = {
        'latest_jobs': latest_slugs_in_order,
        'results': result_slugs_in_order,
        'admit_cards': admit_slugs_in_order,
        'admission': admission_slugs_in_order,
        'answer_keys': [item['slug'] for item in cols.get('answer_keys', [])],
        'documents': documents_slugs_in_order,
        'tenth_iti_jobs': tenth_slugs_in_order,
        'outsourcing_jobs': outsourcing_slugs_in_order,
        'syllabus': syllabus_slugs_in_order
    }
    order_js_path = os.path.join(FRONTEND_DIR, 'sarkari_order.js')
    with open(order_js_path, 'w', encoding='utf-8') as f:
        f.write("// SarkariResult 1-to-1 Exact Live Column Sequences\n")
        f.write(f"window.SARKARI_SLUG_ORDER = {json.dumps(sarkari_order, ensure_ascii=False, indent=2)};\n")
    print(f"[OK] Wrote {order_js_path}")

    # Generate frontend/data.js (Clean, full dataset with preserved deadlines)
    optimized = []
    for p in ordered_master:
        slug = p.get('slug') or p.get('id')
        title = p.get('title') or p.get('short_title') or 'Recruitment Notification'
        org = p.get('organization') or p.get('org') or 'Government of India'
        cat = p.get('category_id') or p.get('cat') or 'general'
        date = p.get('post_date') or 'Recent'
        vac = p.get('total_vacancies') or p.get('vac') or 'Multiple Posts'
        status = p.get('status') or 'Application Open'

        apply_url = p.get('apply_url') or p.get('official_url')
        if not apply_url:
            imp = p.get('important_links', {})
            if isinstance(imp, dict):
                for l_list in imp.values():
                    if isinstance(l_list, list):
                        for l in l_list:
                            if isinstance(l, dict) and l.get('url'):
                                apply_url = l['url']
                                break
                    if apply_url: break
        if not apply_url:
            apply_url = f"posts/{slug}.html"

        # Deadline computation fallback
        d_str = p.get('deadline')
        d_disp = p.get('deadline_display')
        if not d_str and isinstance(p.get('important_dates'), dict):
            for k, v in p['important_dates'].items():
                if 'last date' in k.lower():
                    d_disp = v
                    m = re.search(r'(\d{1,2})[\/\.-](\d{1,2})[\/\.-](\d{4})', str(v))
                    if m:
                        d_str = f"{m.group(3)}-{m.group(2).zfill(2)}-{m.group(1).zfill(2)}"
                    break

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
            'is_closing': bool(p.get('is_closing')),
            'deadline': d_str,
            'deadline_display': d_disp
        })

    data_js_path = os.path.join(FRONTEND_DIR, 'data.js')
    with open(data_js_path, 'w', encoding='utf-8') as f:
        f.write("window.BHARAT_JOBS = " + json.dumps(optimized, ensure_ascii=False) + ";\n")
    print(f"[OK] Wrote {data_js_path} with {len(optimized)} jobs")

    # Generate frontend/home_data.js
    def sanitize_home_job(j):
        keys_to_keep = [
            'id', 'slug', 'title', 'short_title', 'organization', 'cat', 'category_id',
            'total_vacancies', 'post_date', 'update_date', 'status', 'last_date',
            'is_trending', 'is_closing', 'is_expired', 'official_url',
            'apply_online', 'download_notification', 'source_url', 'deadline', 'deadline_display'
        ]
        cleaned = {k: j[k] for k in keys_to_keep if k in j and j[k] is not None}
        if 'cat' not in cleaned and 'category_id' in cleaned:
            cleaned['cat'] = cleaned['category_id']
        return cleaned

    home_feed = []
    seen_home = set()
    for s in priority_slugs:
        if s in master_map and s not in seen_home:
            home_feed.append(sanitize_home_job(master_map[s]))
            seen_home.add(s)

    for p in ordered_master:
        if len(home_feed) >= 150: break
        s = p.get('slug') or p.get('id')
        if s and s not in seen_home:
            home_feed.append(sanitize_home_job(p))
            seen_home.add(s)

    home_data_path = os.path.join(FRONTEND_DIR, 'home_data.js')
    with open(home_data_path, 'w', encoding='utf-8') as f:
        f.write("// RozgarOne Home Feed - Live 1-to-1 Synced from SarkariResult\n")
        f.write("window.BHARAT_HOME_JOBS = " + json.dumps(home_feed, separators=(',', ':'), ensure_ascii=False) + ";\n")
    print(f"[OK] Wrote {home_data_path} with {len(home_feed)} priority items")

    # Regenerate Post HTML Pages for newly added or updated items
    print(f"\n--- Regenerating Post HTML Pages ({len(updated_or_added_slugs)} updated/added) ---")
    rendered_count = 0
    must_render = updated_or_added_slugs.union(set(priority_slugs[:50]))
    for s in must_render:
        if not s: continue
        p = master_map.get(s)
        if not p: continue
        try:
            html_p = generate_all.render_post_page(p)
            post_file = os.path.join(POSTS_DIR, f"{s}.html")
            with open(post_file, 'w', encoding='utf-8') as f:
                f.write(html_p)
            rendered_count += 1
        except Exception as e:
            print(f"[-] Failed rendering HTML for {s}: {e}")
    print(f"[OK] Regenerated {rendered_count} post HTML pages.")

    # Update HTML containers in index.html (Primary 3 columns + 5 Specialized Category Desks)
    update_index_static_columns(cols, master_map)

    # Update Pre-rendered Cards in admit-card.html and results.html
    update_admit_and_results_pages(cols, master_map)

    # Re-generate instant pre-loaded closing soon and trending files
    try:
        subprocess.run(["python", os.path.join(BASE_DIR, "scripts", "generate_closing_and_trending.py")], check=True)
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "scripts", "fix_mobile_trending_and_closing.py")], check=True)
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "scripts", "generate_category_pages.py")], check=True)
        print("[OK] Fresh closing_data.js and trending_data.js generated and injected.")
    except Exception as e:
        print(f"[-] Error re-generating closing/trending files: {e}")

    print("\n[SUCCESS] Live sync cycle completed successfully!")

def update_index_static_columns(cols, master_map):
    index_path = os.path.join(FRONTEND_DIR, 'index.html')
    if not os.path.exists(index_path):
        return

    with open(index_path, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Admit card HTML
    admit_items_html = []
    for it in cols.get('admit_cards', [])[:6]:
        s = it['slug']
        t = it['title']
        logo = generate_all.get_svg_logo('admit_cards', t)
        admit_items_html.append(f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="posts/{s}.html" class="flex items-center gap-3 min-w-0 flex-1">
                    <img src="{logo}?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-8 h-8 rounded-lg p-1 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 truncate">{t}</h4>
                        <span class="text-[10px] text-neutral-400">Admit Card Released</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <a href="posts/{s}.html" class="px-2.5 py-1 rounded-lg bg-blue-50 hover:bg-blue-100 text-blue-700 text-xs font-bold transition-colors">Download</a>
                </div>
            </div>''')

    # 2. Results HTML
    result_items_html = []
    for it in cols.get('results', [])[:6]:
        s = it['slug']
        t = it['title']
        logo = generate_all.get_svg_logo('results', t)
        result_items_html.append(f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="posts/{s}.html" class="flex items-center gap-3 min-w-0 flex-1">
                    <img src="{logo}?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-8 h-8 rounded-lg p-1 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 truncate">{t}</h4>
                        <span class="text-[10px] text-neutral-400">Result Declared</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <a href="posts/{s}.html" class="px-2.5 py-1 rounded-lg bg-blue-50 hover:bg-blue-100 text-blue-700 text-xs font-bold transition-colors">Check</a>
                </div>
            </div>''')

    # 3. Latest Jobs HTML
    jobs_items_html = []
    for it in cols.get('latest_jobs', [])[:6]:
        s = it['slug']
        t = it['title']
        p = master_map.get(s, {})
        org = p.get('organization') or p.get('org') or 'Official Conducting Body'
        vac = p.get('total_vacancies') or p.get('vac') or 'Multiple Posts'
        date = p.get('post_date') or 'Recent'
        logo = generate_all.get_svg_logo(p.get('category_id') or p.get('cat'), f"{t} {org}")
        jobs_items_html.append(f'''            <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group">
                <a href="posts/{s}.html" class="flex items-start gap-3.5 min-w-0 flex-1">
                    <img src="{logo}?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl p-1 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0">
                        <span class="text-[10px] font-extrabold uppercase tracking-wider text-blue-700 bg-blue-50 px-2 py-0.5 rounded-md inline-block mb-1">{org}</span>
                        <h4 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 leading-snug truncate">{t}</h4>
                        <div class="flex items-center gap-2 mt-1 text-[11px] text-neutral-500">
                            <span class="font-bold text-neutral-700">{vac}</span>
                            <span>&bull;</span>
                            <span class="text-neutral-400">{date}</span>
                        </div>
                    </div>
                </a>
                <div class="flex items-center gap-2 self-end sm:self-center shrink-0">
                    <a href="posts/{s}.html" class="px-3.5 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold transition-colors shadow-xs">Apply Now &rarr;</a>
                </div>
            </div>''')

    # Helper for 5 specialized desk columns
    def make_desk_card(it, default_cat, badge_text, action_text):
        slug = it['slug']
        title = it['title']
        p = master_map.get(slug, {})
        org = p.get('organization') or p.get('org') or 'Govt of India'
        logo = generate_all.get_svg_logo(p.get('category_id') or default_cat, f"{title} {org}")
        return f'''                    <div class="py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded-xl transition-colors group">
                        <a href="posts/{slug}.html" class="flex items-center gap-2.5 min-w-0 flex-1">
                            <img src="{logo}?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-7 h-7 rounded-lg p-0.5 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0">
                                <h4 class="text-xs font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 truncate">{title}</h4>
                                <span class="text-[10px] text-neutral-400 font-medium truncate block max-w-[160px]">{org}</span>
                            </div>
                        </a>
                        <div class="flex items-center gap-1 shrink-0 ml-2">
                            <a href="posts/{slug}.html" class="px-2 py-0.5 rounded-lg bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 text-[11px] font-bold transition-colors">{action_text}</a>
                        </div>
                    </div>'''

    def replace_container_inner(full_html, start_marker, end_marker, replacement_content):
        pos_start = full_html.find(start_marker)
        if pos_start == -1:
            return full_html
        content_start = pos_start + len(start_marker)
        pos_end = full_html.find(end_marker, content_start)
        if pos_end == -1:
            return full_html
        return full_html[:content_start] + '\n' + replacement_content + '\n' + full_html[pos_end:]

    new_html = replace_container_inner(html, 'id="admitCardsContainer">', '</div>\n</div>\n<div class="pt-3.5 mt-3', '\n'.join(admit_items_html))
    new_html = replace_container_inner(new_html, 'id="resultsContainer">', '</div>\n</div>\n<div class="pt-3.5 mt-3', '\n'.join(result_items_html))
    new_html = replace_container_inner(new_html, 'id="latestJobsContainer">', '</div>\n<noscript>', '\n'.join(jobs_items_html))

    # Replace 5 Specialized Desks Containers
    if 'id="documentsContainer"' in new_html:
        doc_html = '\n'.join([make_desk_card(it, 'documents', 'Active Service', 'Apply') for it in cols.get('documents', [])[:6]])
        new_html = replace_container_inner(new_html, 'id="documentsContainer" class="divide-y divide-neutral-100/80 dark:divide-slate-800/60">', '</div>\n            </div>\n            <div class="pt-3 mt-2 border-t border-neutral-100 dark:border-slate-800 text-center">\n                <a href="documents.html"', doc_html)

    if 'id="admissionContainer"' in new_html:
        adm_html = '\n'.join([make_desk_card(it, 'admissions', 'Admission Open', 'Apply') for it in cols.get('admission', [])[:6]])
        new_html = replace_container_inner(new_html, 'id="admissionContainer" class="divide-y divide-neutral-100/80 dark:divide-slate-800/60">', '</div>\n            </div>\n            <div class="pt-3 mt-2 border-t border-neutral-100 dark:border-slate-800 text-center">\n                <a href="admission.html"', adm_html)

    if 'id="tenthItiContainer"' in new_html:
        tenth_html = '\n'.join([make_desk_card(it, '10th_iti_jobs', '10th/ITI Pass', 'Apply') for it in cols.get('tenth_iti_jobs', [])[:6]])
        new_html = replace_container_inner(new_html, 'id="tenthItiContainer" class="divide-y divide-neutral-100/80 dark:divide-slate-800/60">', '</div>\n            </div>\n            <div class="pt-3 mt-2 border-t border-neutral-100 dark:border-slate-800 text-center">\n                <a href="10th-pass-jobs.html"', tenth_html)

    if 'id="outsourcingContainer"' in new_html:
        outsourcing_html = '\n'.join([make_desk_card(it, 'outsourcing_jobs', 'Contractual', 'Apply') for it in cols.get('outsourcing_jobs', [])[:6]])
        new_html = replace_container_inner(new_html, 'id="outsourcingContainer" class="divide-y divide-neutral-100/80 dark:divide-slate-800/60">', '</div>\n            </div>\n            <div class="pt-3 mt-2 border-t border-neutral-100 dark:border-slate-800 text-center">\n                <a href="outsourcing-jobs.html"', outsourcing_html)

    if 'id="syllabusContainer"' in new_html:
        syl_html = '\n'.join([make_desk_card(it, 'syllabus', 'Syllabus PDF', 'View') for it in cols.get('syllabus', [])[:6]])
        new_html = replace_container_inner(new_html, 'id="syllabusContainer" class="divide-y divide-neutral-100/80 dark:divide-slate-800/60">', '</div>\n            </div>\n            <div class="pt-3 mt-2 border-t border-neutral-100 dark:border-slate-800 text-center">\n                <a href="syllabus.html"', syl_html)

    # Bump script cache-busters
    v_timestamp = time.strftime("%Y%m%d_%H%M%S")
    for script_name in ['sarkari_order', 'home_data', 'data', 'news_data', 'answer_keys_data', 'syllabus_data', 'app', 'closing_data', 'trending_data']:
        new_html = re.sub(re.escape(script_name) + "\\.js(?:\\?v=[^\"\'\\s>]+)?", f"{script_name}.js?v={v_timestamp}", new_html)

    if new_html != html:
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(new_html)
        print("[OK] Updated frontend/index.html with static 3 primary columns + 5 Specialized Category Desks")
    else:
        print("[*] frontend/index.html top containers already identical to latest state")

def update_admit_and_results_pages(cols, master_map):
    # 1. admit-card.html
    admit_path = os.path.join(FRONTEND_DIR, 'admit-card.html')
    if os.path.exists(admit_path):
        with open(admit_path, 'r', encoding='utf-8') as f:
            admit_html = f.read()

        cards = []
        for it in cols.get('admit_cards', [])[:24]:
            s = it['slug']
            p = master_map.get(s, {})
            title = p.get('short_title') or p.get('title') or it.get('title') or s
            org = p.get('organization') or p.get('org') or 'Government Recruitment'
            cat = (p.get('category_id') or p.get('cat') or 'ADMIT CARD').upper()
            date = p.get('post_date') or 'Recent'

            cards.append(f'''        <div class="bg-white dark:bg-[#131b2e] border border-neutral-200/90 dark:border-slate-800 hover:border-emerald-400 rounded-2xl p-5 flex flex-col justify-between transition-all hover:shadow-sm group w-full">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white dark:bg-slate-700">{cat}</span>
                    <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-900/40">Admit Card Out</span>
                </div>
                <div class="flex items-start gap-3 mb-3">
                    <div class="w-10 h-10 rounded-xl bg-emerald-50 dark:bg-slate-800 border border-neutral-200 dark:border-slate-700 flex items-center justify-center text-lg shrink-0">🎫</div>
                    <h3 class="text-sm font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-emerald-600 transition-colors line-clamp-2 leading-snug">
                        <a href="posts/{s}.html">{title}</a>
                    </h3>
                </div>
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 mb-3">
                    <span class="truncate max-w-[200px]">{org}</span>
                    <span class="text-neutral-300">&bull;</span>
                    <span class="text-[11px] font-mono text-neutral-400">{date}</span>
                </div>
            </div>
            <div class="pt-4 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                <span class="text-[11px] font-bold text-emerald-600 dark:text-emerald-400 flex items-center gap-1"><span>⚡</span> Available</span>
                <a href="posts/{s}.html" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                    Download &rarr;
                </a>
            </div>
        </div>''')

        pat = r'(<div id="cardsGridContainer"[^>]*>).*?(</div>\s*</div>\s*<noscript>)'
        rep = r'\1\n' + '\n'.join(cards) + '\n        ' + r'\2'
        new_admit = re.sub(pat, rep, admit_html, count=1, flags=re.DOTALL)
        v_timestamp = time.strftime("%Y%m%d_%H%M%S")
        for script_name in ['sarkari_order', 'home_data', 'data', 'app', 'closing_data', 'trending_data']:
            new_admit = re.sub(re.escape(script_name) + "\\.js(?:\\?v=[^\"\'\\s>]+)?", f"{script_name}.js?v={v_timestamp}", new_admit)
        if new_admit != admit_html:
            with open(admit_path, 'w', encoding='utf-8') as f:
                f.write(new_admit)
            print("[OK] Updated pre-rendered cards in admit-card.html")

    # 2. results.html
    results_path = os.path.join(FRONTEND_DIR, 'results.html')
    if os.path.exists(results_path):
        with open(results_path, 'r', encoding='utf-8') as f:
            results_html = f.read()

        cards = []
        for it in cols.get('results', [])[:24]:
            s = it['slug']
            p = master_map.get(s, {})
            title = p.get('short_title') or p.get('title') or it.get('title') or s
            org = p.get('organization') or p.get('org') or 'Government Recruitment'
            cat = (p.get('category_id') or p.get('cat') or 'RESULT').upper()
            date = p.get('post_date') or 'Recent'

            cards.append(f'''        <div class="bg-white dark:bg-[#131b2e] border border-neutral-200/90 dark:border-slate-800 hover:border-blue-400 rounded-2xl p-5 flex flex-col justify-between transition-all hover:shadow-sm group w-full">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white dark:bg-slate-700">{cat}</span>
                    <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-900/40">Result Declared</span>
                </div>
                <div class="flex items-start gap-3 mb-3">
                    <div class="w-10 h-10 rounded-xl bg-blue-50 dark:bg-slate-800 border border-neutral-200 dark:border-slate-700 flex items-center justify-center text-lg shrink-0">🏆</div>
                    <h3 class="text-sm font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                        <a href="posts/{s}.html">{title}</a>
                    </h3>
                </div>
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 mb-3">
                    <span class="truncate max-w-[200px]">{org}</span>
                    <span class="text-neutral-300">&bull;</span>
                    <span class="text-[11px] font-mono text-neutral-400">{date}</span>
                </div>
            </div>
            <div class="pt-4 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                <span class="text-[11px] font-bold text-emerald-600 dark:text-emerald-400 flex items-center gap-1"><span>⚡</span> Verified Live</span>
                <a href="posts/{s}.html" class="bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                    View Details &rarr;
                </a>
            </div>
        </div>''')

        pat = r'(<div id="cardsGridContainer"[^>]*>).*?(</div>\s*</div>\s*<noscript>)'
        rep = r'\1\n' + '\n'.join(cards) + '\n        ' + r'\2'
        new_results = re.sub(pat, rep, results_html, count=1, flags=re.DOTALL)
        v_timestamp = time.strftime("%Y%m%d_%H%M%S")
        for script_name in ['sarkari_order', 'home_data', 'data', 'app', 'closing_data', 'trending_data']:
            new_results = re.sub(re.escape(script_name) + "\\.js(?:\\?v=[^\"\'\\s>]+)?", f"{script_name}.js?v={v_timestamp}", new_results)
        if new_results != results_html:
            with open(results_path, 'w', encoding='utf-8') as f:
                f.write(new_results)
            print("[OK] Updated pre-rendered cards in results.html")

if __name__ == '__main__':
    sync_live_portal()
