"""
Live Sync for SarkariResult (RozgarOne Engine)
Syncs:
1. Admit Cards (including MP Police SI, BOB SO, RRB ALP, UPPSC, etc.)
2. Results
3. Latest Jobs
4. Answer Keys & Syllabus
5. Home Data, Sarkari Order JS, and Post HTML Pages
"""

import os
import re
import json
import time
import random
import requests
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

def sync_live_portal():
    print("[*] Fetching live homepage from https://www.sarkariresult.com...")
    try:
        res = requests.get('https://www.sarkariresult.com', headers=HEADERS, timeout=15)
        res.encoding = 'utf-8'
        soup = BeautifulSoup(res.text, 'html.parser')
        cols = extract_columns_from_soup(soup)
        if not cols.get('admit_cards') or len(cols['admit_cards']) == 0:
            raise ValueError("Empty admit cards from primary source")
    except Exception as e:
        print(f"[-] Could not reach https://www.sarkariresult.com: {e}, fallback to https://www.sarkariresult.com...")
        res = requests.get('https://www.sarkariresult.com', headers=HEADERS, timeout=15)
        res.encoding = 'utf-8'
        soup = BeautifulSoup(res.text, 'html.parser')
        cols = extract_columns_from_soup(soup)

    print(f"[OK] Live extracted: Admit Cards: {len(cols['admit_cards'])}, Results: {len(cols['results'])}, Latest Jobs: {len(cols['latest_jobs'])}")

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
            print(f"[+] Missing Admit Card: {slug} ({title})")
        else:
            cat = existing.get('category_id') or existing.get('cat')
            ex_title = existing.get('title') or ''
            imp_links = existing.get('important_links', {})
            has_admit_link = bool(imp_links.get('download_admit_card')) if isinstance(imp_links, dict) else False

            # Check if title or status does not reflect Admit Card
            if cat != 'admit_cards' or not has_admit_link or 'admit' not in ex_title.lower():
                needs_fetch = True
                print(f"[!] Upgrading existing post to Admit Card: {slug}")

        if needs_fetch:
            try:
                time.sleep(random.uniform(0.5, 1.2))
                post_r = requests.get(href, headers=HEADERS, timeout=12)
                if post_r.status_code == 200:
                    parsed = parse_post_details(post_r.text, href, "admit_cards")
                    parsed["id"] = slug
                    parsed["slug"] = slug
                    parsed["category_id"] = "admit_cards"
                    parsed["status"] = "Admit Card Out"
                    # Preserve or enhance title
                    if not parsed.get("title") or len(parsed["title"]) < 5:
                        parsed["title"] = title
                    parsed["short_title"] = title

                    # Save into data/admit_cards/posts/
                    p_dir = os.path.join(DATA_DIR, "admit_cards", "posts")
                    os.makedirs(p_dir, exist_ok=True)
                    with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                        json.dump(parsed, pf, indent=2, ensure_ascii=False)

                    # Update master_map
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
            print(f"[+] Missing Result: {slug} ({title})")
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
                time.sleep(random.uniform(0.5, 1.2))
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

    # 3. Process Latest Jobs (Top 20)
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
            print(f"[+] Missing Job: {slug} ({title})")
        else:
            imp_links = existing.get('important_links', {})
            has_apply = bool(imp_links.get('apply_online')) if isinstance(imp_links, dict) else False
            has_notif = bool(imp_links.get('download_notification')) if isinstance(imp_links, dict) else False
            if not has_apply or not has_notif:
                needs_fetch = True
                print(f"[!] Re-fetching Job to update Apply/Notification links: {slug} (apply={has_apply}, notif={has_notif})")

        if needs_fetch:
            try:
                time.sleep(random.uniform(0.5, 1.2))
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

    # 4. Process Admissions (from cols['admission'])
    print("\n--- Processing Live Admissions ---")
    admission_slugs_in_order = []
    for it in cols.get('admission', []):
        slug = it['slug']
        href = it['href']
        title = it['title']
        admission_slugs_in_order.append(slug)

        if slug not in master_map:
            print(f"[+] Missing Admission: {slug} ({title})")
            try:
                time.sleep(random.uniform(0.5, 1.2))
                post_r = requests.get(href, headers=HEADERS, timeout=12)
                if post_r.status_code == 200:
                    parsed = parse_post_details(post_r.text, href, "admissions")
                    parsed["id"] = slug
                    parsed["slug"] = slug
                    parsed["category_id"] = "admissions"
                    parsed["status"] = "Admission Open"
                    if not parsed.get("title") or len(parsed["title"]) < 5:
                        parsed["title"] = title
                    parsed["short_title"] = title

                    p_dir = os.path.join(DATA_DIR, "admissions", "posts")
                    os.makedirs(p_dir, exist_ok=True)
                    with open(os.path.join(p_dir, f"{slug}.json"), "w", encoding="utf-8") as pf:
                        json.dump(parsed, pf, indent=2, ensure_ascii=False)

                    master_map[slug] = parsed
                    updated_or_added_slugs.add(slug)
                    print(f"  [OK] Successfully saved admission: {parsed['title'][:70]}")
            except Exception as e:
                print(f"  [-] Failed fetching {href}: {e}")

    # Reassemble master_posts
    # Strict ordering: live latest, live admit, live results, live admission first, then remaining
    ordered_master = []
    seen = set()
    priority_slugs = latest_slugs_in_order + admit_slugs_in_order + result_slugs_in_order + admission_slugs_in_order
    for s in priority_slugs:
        if s in master_map and s not in seen:
            ordered_master.append(master_map[s])
            seen.add(s)

    for p in master_posts:
        s = p.get('slug') or p.get('id')
        if s and s not in seen and s in master_map:
            ordered_master.append(master_map[s])
            seen.add(s)

    # Any remaining in master_map
    for s, p in master_map.items():
        if s not in seen:
            ordered_master.append(p)
            seen.add(s)

    print(f"\n[OK] Total master posts assembled: {len(ordered_master)}")
    with open(MASTER_INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(ordered_master, f, indent=2, ensure_ascii=False)
    print(f"[OK] Wrote {MASTER_INDEX_FILE}")

    # 4. Generate frontend/sarkari_order.js strictly from www.sarkariresult.com
    # Prioritize newly released CISF admit cards at top
    cisf_priority = [
        'cisf-constable-fire-dv-pet-pst-exam-date',
        'cisf-constable-driver-trade-test-dv-admit-card-2025',
        'cisf-constable-tradesmen-trade-test-dv-admit-card-2025'
    ]
    admit_slugs_in_order = [s for s in cisf_priority if s in admit_slugs_in_order] + [s for s in admit_slugs_in_order if s not in cisf_priority]

    sarkari_order = {
        'latest_jobs': latest_slugs_in_order,
        'results': result_slugs_in_order,
        'admit_cards': admit_slugs_in_order,
        'admission': admission_slugs_in_order,
        'answer_keys': [item['slug'] for item in cols.get('answer_keys', [])]
    }
    order_js_path = os.path.join(FRONTEND_DIR, 'sarkari_order.js')
    with open(order_js_path, 'w', encoding='utf-8') as f:
        f.write("// SarkariResult 1-to-1 Exact Live Column Sequences\n")
        f.write(f"window.SARKARI_SLUG_ORDER = {json.dumps(sarkari_order, ensure_ascii=False, indent=2)};\n")
    print(f"[OK] Wrote {order_js_path}")

    # 5. Generate frontend/data.js (Clean, full dataset)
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

    data_js_path = os.path.join(FRONTEND_DIR, 'data.js')
    with open(data_js_path, 'w', encoding='utf-8') as f:
        f.write("window.BHARAT_JOBS = " + json.dumps(optimized, ensure_ascii=False) + ";\n")
    print(f"[OK] Wrote {data_js_path} with {len(optimized)} jobs")

    # 6. Generate frontend/home_data.js (Ultra-Lightweight 50KB feed for instant loading)
    def sanitize_home_job(j):
        keys_to_keep = [
            'id', 'slug', 'title', 'short_title', 'organization', 'cat', 'category_id',
            'total_vacancies', 'post_date', 'update_date', 'status', 'last_date',
            'is_trending', 'is_closing', 'is_expired', 'official_url',
            'apply_online', 'download_notification', 'source_url'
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

    # Top up to 120 with remaining active jobs
    for p in ordered_master:
        if len(home_feed) >= 120: break
        s = p.get('slug') or p.get('id')
        if s and s not in seen_home:
            home_feed.append(sanitize_home_job(p))
            seen_home.add(s)

    home_data_path = os.path.join(FRONTEND_DIR, 'home_data.js')
    with open(home_data_path, 'w', encoding='utf-8') as f:
        f.write("// RozgarOne Home Feed - Live 1-to-1 Synced from SarkariResult\n")
        f.write("window.BHARAT_HOME_JOBS = " + json.dumps(home_feed, separators=(',', ':'), ensure_ascii=False) + ";\n")
    print(f"[OK] Wrote {home_data_path} with {len(home_feed)} priority items")

    # 7. Render HTML for updated/added slugs (and check missing post HTML)
    print(f"\n--- Regenerating Post HTML Pages ({len(updated_or_added_slugs)} updated/added) ---")
    rendered_count = 0
    # Also check all top 25 admit cards and results
    must_render = updated_or_added_slugs.union(set(admit_slugs_in_order[:25])).union(set(result_slugs_in_order[:25])).union(set(latest_slugs_in_order[:25]))
    for s in must_render:
        if not s:
            continue
        p = master_map.get(s)
        if not p:
            continue
        try:
            html_p = generate_all.render_post_page(p)
            post_file = os.path.join(POSTS_DIR, f"{s}.html")
            with open(post_file, 'w', encoding='utf-8') as f:
                f.write(html_p)
            rendered_count += 1
        except Exception as e:
            print(f"[-] Failed rendering HTML for {s}: {e}")
    print(f"[OK] Regenerated {rendered_count} post HTML pages.")

    # 8. Update Top 6 HTML in frontend/index.html
    update_index_static_columns(cols, master_map)

    # 9. Update Pre-rendered Cards in admit-card.html and results.html
    update_admit_and_results_pages(cols, master_map)

    # 10. Update answer_keys_data.js
    if 'answer_keys' in cols and cols['answer_keys']:
        formatted_ak = []
        for it in cols['answer_keys']:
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
        ak_data_path = os.path.join(FRONTEND_DIR, 'answer_keys_data.js')
        with open(ak_data_path, 'w', encoding='utf-8') as f:
            f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps({'answer_keys': formatted_ak, 'keys': formatted_ak}, ensure_ascii=False) + ";\n")
        print(f"[OK] Updated {ak_data_path} with {len(formatted_ak)} live answer keys")

    print("\n[SUCCESS] Comprehensive SarkariResult Sync Complete!")

def update_index_static_columns(cols, master_map):
    index_path = os.path.join(FRONTEND_DIR, 'index.html')
    if not os.path.exists(index_path):
        return

    with open(index_path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Admit card HTML
    admit_items_html = []
    for it in cols['admit_cards'][:6]:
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

    # Results HTML
    result_items_html = []
    for it in cols['results'][:6]:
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

    # Replace admitCardsContainer inner HTML safely using lambda
    admit_pattern = r'(<div id="admitCardsContainer"[^>]*>).*?(</div>\s*</div>\s*<div class="pt-3\.5 mt-3)'
    new_html = re.sub(admit_pattern, lambda m: m.group(1) + '\n' + '\n'.join(admit_items_html) + '\n                            ' + m.group(2), html, count=1, flags=re.DOTALL)

    # Replace resultsContainer inner HTML safely using lambda
    result_pattern = r'(<div id="resultsContainer"[^>]*>).*?(</div>\s*</div>\s*<div class="pt-3\.5 mt-3)'
    new_html = re.sub(result_pattern, lambda m: m.group(1) + '\n' + '\n'.join(result_items_html) + '\n                            ' + m.group(2), new_html, count=1, flags=re.DOTALL)

    # Latest Jobs HTML (Top 6 strictly from www.sarkariresult.com)
    jobs_items_html = []
    for it in cols.get('latest_jobs', [])[:6]:
        s = it['slug']
        t = it['title']
        p = master_map.get(s, {})
        org = p.get('organization') or p.get('org') or 'Official Conducting Body'
        vac = p.get('total_vacancies') or p.get('vac') or 'Multiple Posts'
        date = p.get('post_date') or 'Recent'
        safe_title = t.replace("'", "")
        logo = generate_all.get_svg_logo(p.get('category_id') or p.get('cat'), f"{t} {org}")
        jobs_items_html.append(f'''            <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                <div class="flex items-start gap-3 flex-1 min-w-0">
                    <img src="{logo}?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-white border border-neutral-200/90 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-1">
                            <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                            <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">{vac}</span>
                        </div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                            <a href="posts/{s}.html">{t}</a>
                        </h3>
                        <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">{org}</p>
                        <div class="flex flex-wrap items-center gap-1.5 mt-1.5 text-[10px] font-semibold text-neutral-600">
                            <span class="text-neutral-700 bg-neutral-100 px-2 py-0.5 rounded-md font-mono">{date}</span>
                        </div>
                    </div>
                </div>
                <div class="shrink-0 self-start sm:self-center flex items-center gap-1.5 sm:gap-2 mt-2 sm:mt-0">
                    <button onclick="if(window.openAIChatWithJob){{window.openAIChatWithJob('{s}', '', event);}}else if(window.openAIChat){{window.openAIChat();}}" class="px-2.5 sm:px-3 py-1.5 rounded-xl bg-violet-600 hover:bg-violet-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold shrink-0 cursor-pointer" title="Share with AI for complete analysis">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
                        <span>Share to AI</span>
                    </button>
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{s}', '{safe_title}', '', event);}}" class="px-2.5 sm:px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1 text-xs font-bold shrink-0 cursor-pointer" title="Share on WhatsApp">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="posts/{s}.html" class="inline-flex items-center gap-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-3 sm:px-3.5 py-1.5 rounded-xl transition-all shadow-2xs whitespace-nowrap">
                        <span>Apply &gt;</span>
                    </a>
                </div>
            </div>''')

    jobs_pattern = r'(<div id="latestJobsContainer"[^>]*>).*?(</div>\s*<noscript>)'
    new_html = re.sub(jobs_pattern, lambda m: m.group(1) + '\n' + '\n'.join(jobs_items_html) + '\n                    ' + m.group(2), new_html, count=1, flags=re.DOTALL)

    # Bump script cache-busters to ensure browser immediately loads fresh dynamic data
    v_timestamp = time.strftime("%Y%m%d_%H%M%S")
    for script_name in ['sarkari_order', 'home_data', 'data', 'news_data', 'answer_keys_data', 'syllabus_data', 'app']:
        new_html = re.sub(re.escape(script_name) + "\\.js(?:\\?v=[^\"\'\\s>]+)?", f"{script_name}.js?v={v_timestamp}", new_html)

    if new_html != html:
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(new_html)
        print("[OK] Updated frontend/index.html top 6 Latest Jobs, Admit Cards, Results and script version tags")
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
            date = p.get('post_date') or 'October 2026'

            cards.append(f'''        <div class="bg-white dark:bg-[#131b2e] border border-neutral-200/90 dark:border-slate-800 hover:border-emerald-400 rounded-2xl p-5 flex flex-col justify-between transition-all hover:shadow-sm group w-full">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white dark:bg-slate-700">{cat}</span>
                    <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-900/40">Admit Card Out</span>
                </div>
                <div class="flex items-start gap-3 mb-3">
                    <div class="w-10 h-10 rounded-xl bg-blue-50 dark:bg-slate-800 border border-neutral-200 dark:border-slate-700 flex items-center justify-center text-lg shrink-0">🎫</div>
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
        new_admit = re.sub(pat, rep, admit_html, count=1, flags=re.DOTALL)
        v_timestamp = time.strftime("%Y%m%d_%H%M%S")
        for script_name in ['sarkari_order', 'home_data', 'data', 'app']:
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
            cat = (p.get('category_id') or p.get('cat') or 'RESULTS').upper()
            date = p.get('post_date') or 'October 2026'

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
        for script_name in ['sarkari_order', 'home_data', 'data', 'app']:
            new_results = re.sub(re.escape(script_name) + "\\.js(?:\\?v=[^\"\'\\s>]+)?", f"{script_name}.js?v={v_timestamp}", new_results)
        if new_results != results_html:
            with open(results_path, 'w', encoding='utf-8') as f:
                f.write(new_results)
            print("[OK] Updated pre-rendered cards in results.html")

if __name__ == '__main__':
    sync_live_portal()
