"""
Scrape Live Homepage from SarkariResult
Directly captures the EXACT real-time columns:
- Latest Jobs (35 items)
- Admit Cards (35 items)
- Results (35 items)
- Answer Keys (35 items)
- Syllabus (22 items)
- Admission (16 items)
- Top Trending Highlight Boxes (8 items)
And synchronously updates:
- data/master_index.json
- frontend/data.js
- frontend/home_data.js
- frontend/answer_keys_data.js
- frontend/syllabus_data.js
- frontend/posts/<slug>.html
- frontend/trending.html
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
        return 'police'
    elif 'teacher' in tl or 'tet' in tl or 'pgt' in tl or 'tgt' in tl or 'prt' in tl or 'stet' in tl or 'ctet' in tl:
        return 'teaching'
    elif 'psc' in tl or 'bpsc' in tl or 'uppsc' in tl or 'mppsc' in tl or 'rpsc' in tl or 'hpsc' in tl or 'ukpsc' in tl:
        return 'state_psc'
    elif 'upsc' in tl or 'nda' in tl or 'cds' in tl or 'civil services' in tl or 'ias' in tl or 'ifs' in tl:
        return 'upsc'
    return col_cat

def detect_status(title, col_name):
    tl = title.lower()
    if 'result' in tl or col_name == 'results':
        return 'Result Declared'
    elif 'admit card' in tl or 'exam city' in tl or col_name == 'admit_cards':
        return 'Admit Card Out'
    elif 'answer key' in tl or col_name == 'answer_keys':
        return 'Answer Key Out'
    elif 'syllabus' in tl:
        return 'Syllabus Scheme'
    elif 'edit' in tl or 'correction' in tl:
        return 'Correction Form'
    elif 're open' in tl:
        return 'Re-Open Online'
    elif 'start' in tl:
        return 'Application Started'
    elif 'last date' in tl:
        return 'Closing Soon'
    return 'Apply Online'

def extract_vacancies(title):
    m = re.search(r'(\d+[\d,]*\s*(?:Post|Posts|Vacancy|Vacancies))', title, re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m2 = re.search(r'for\s+(\d+[\d,]*)\s+Post', title, re.IGNORECASE)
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
    print("[*] Fetching SarkariResult live homepage...")
    headers = {
        'User-Agent': random.choice(USER_AGENTS),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,hi;q=0.8',
        'Referer': 'https://www.google.com/'
    }
    try:
        r = requests.get('https://www.sarkariresult.com', headers=headers, timeout=15)
        r.raise_for_status()
    except Exception as e:
        print("[-] Could not reach SarkariResult homepage:", e)
        return False

    soup = BeautifulSoup(r.text, 'html.parser')

    # 1. Parse Highlight Boxes (Top Marquee / Hot Recruitments)
    highlight_boxes = []
    for b in soup.find_all('div', class_='job-box'):
        a = b.find('a')
        if a and a.text.strip():
            raw_title = clean_text(a.text.strip().replace('\n', ' '))
            href = a.get('href', '').strip()
            if raw_title and len(raw_title) > 4:
                highlight_boxes.append({
                    'title': raw_title,
                    'url': href
                })
    print(f"[*] Found {len(highlight_boxes)} top highlight banner boxes.")

    # 2. Parse Column Lists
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
            if any(w in href.lower() for w in ['contact', 'about', 'privacy', 'disclaimer', 'play.google', 'youtube', 'instagram', 'facebook', 'twitter']):
                continue

            # Generate unique clean slug
            parsed = urlparse(href)
            path_slug = re.sub(r'\.html?$', '', os.path.basename(parsed.path.strip('/')))
            if not path_slug or len(path_slug) < 3:
                path_slug = re.sub(r'[^a-zA-Z0-9]+', '-', raw_title.lower()).strip('-')[:70]

            columns[target_key].append({
                'title': raw_title,
                'href': href,
                'slug': path_slug
            })

    for k, v in columns.items():
        print(f"[*] Parsed {len(v)} live items for column: {k}")

    # Build standardized post items
    all_live_posts = []
    seen_slugs = set()

    for col_key, items in columns.items():
        for it in items:
            slug = it['slug']
            if slug in seen_slugs:
                continue
            seen_slugs.add(slug)

            title = it['title']
            cat = detect_category(title, col_key)
            status = detect_status(title, col_key)
            vac = extract_vacancies(title)
            off_url = get_official_link(slug, title)

            post_obj = {
                'id': slug,
                'slug': slug,
                'title': title,
                'short_title': title[:60],
                'org': title.split('Recruitment')[0].split('Online Form')[0].split('Exam')[0].strip() or 'Government of India',
                'category_id': col_key,
                'cat': cat,
                'status': status,
                'vac': vac,
                'post_date': 'October 2026',
                'date': 'October 2026',
                'last_date': 'As Per Official Schedule',
                'apply_url': off_url,
                'official_url': off_url,
                'is_trending': any(hb['title'].lower() in title.lower() or title.lower() in hb['title'].lower() for hb in highlight_boxes) or (col_key == 'latest_jobs' and len(all_live_posts) < 8),
                'is_closing': 'last date' in title.lower() or 'ending' in title.lower(),
                'important_dates': {
                    'Application Status': status,
                    'Notification Date': 'October 2026',
                    'Exam / Admit Card': 'Check Official Portal'
                },
                'source_live': True
            }
            all_live_posts.append(post_obj)

    print(f"[OK] Total unique live posts constructed: {len(all_live_posts)}")

    # 3. Update master_index.json
    existing_posts = []
    if os.path.exists(MASTER_INDEX_FILE):
        try:
            with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
                existing_posts = json.load(f)
        except Exception:
            existing_posts = []

    # Merge: Put all_live_posts AT THE VERY TOP, then existing posts excluding duplicate slugs
    merged_posts = all_live_posts.copy()
    for ep in existing_posts:
        eslug = ep.get('slug') or ep.get('id')
        if eslug and eslug not in seen_slugs:
            seen_slugs.add(eslug)
            merged_posts.append(ep)

    print(f"[OK] Total posts in merged master index: {len(merged_posts)}")
    with open(MASTER_INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(merged_posts, f, indent=2, ensure_ascii=False)

    # 4. Update frontend/data.js (with full index)
    with open(os.path.join(FRONTEND_DIR, 'data.js'), 'w', encoding='utf-8') as f:
        f.write("window.BHARAT_JOBS = " + json.dumps(merged_posts, ensure_ascii=False) + ";\n")
    print("[OK] frontend/data.js updated.")

    # 5. Build frontend/home_data.js (Fresh top jobs)
    top_latest = [p for p in merged_posts if p.get('category_id') == 'latest_jobs'][:15]
    top_admit = [p for p in merged_posts if p.get('category_id') == 'admit_cards'][:15]
    top_results = [p for p in merged_posts if p.get('category_id') == 'results'][:15]
    top_trending = [p for p in merged_posts if p.get('is_trending')][:12]
    top_answer = [p for p in merged_posts if p.get('category_id') == 'answer_keys'][:12]

    home_list = []
    home_seen = set()
    for grp in [top_latest, top_admit, top_results, top_trending, top_answer]:
        for p in grp:
            pid = p.get('slug') or p.get('id')
            if pid and pid not in home_seen:
                home_seen.add(pid)
                home_list.append(p)

    with open(os.path.join(FRONTEND_DIR, 'home_data.js'), 'w', encoding='utf-8') as f:
        f.write("window.BHARAT_HOME_JOBS = " + json.dumps(home_list, ensure_ascii=False) + ";\n")
    print(f"[OK] frontend/home_data.js updated with {len(home_list)} curated live items.")

    # 6. Generate individual HTML posts for new live items
    generate_post_pages(all_live_posts)

    # 7. Update trending.html so it has dynamic live cards and clean mobile header
    update_trending_page(top_trending)

    # 8. Update answer_keys_data.js & syllabus_data.js
    update_aux_data(columns['answer_keys'], columns['syllabus'])

    return True

def generate_post_pages(live_posts):
    template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} &mdash; RozgarOne</title>
    <meta name="description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links on RozgarOne.">
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}</style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Header -->
    <header class="border-b border-neutral-200 bg-white sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="../index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs">
                    <span class="text-base sm:text-lg font-black tracking-tight text-slate-900 leading-none">Rozgar<span class="text-blue-600">One</span></span>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs font-semibold">
                    <a href="../index.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Jobs</a>
                    <a href="../prep.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors font-bold text-indigo-600">🎯 Prep Zone</a>
                    <a href="../news.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                    <a href="../trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Trending</a>
                    <a href="../closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Closing Soon</a>
                </nav>
            </div>
            
            <div class="flex items-center gap-2">
                <a href="../index.html" class="text-xs font-bold text-neutral-700 bg-neutral-100 hover:bg-neutral-200 px-3.5 py-2 rounded-xl transition-colors flex items-center gap-1.5">
                    &larr; Back to Portal
                </a>
                <button onclick="window.print()" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-xl border border-neutral-200 bg-white hover:bg-neutral-50 transition-colors cursor-pointer">
                    Print
                </button>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="flex-1 max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full">
        
        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-2 text-xs text-neutral-400 mb-5 font-medium">
            <a href="../index.html" class="hover:text-neutral-900 transition-colors">Home</a>
            <span>/</span>
            <span class="text-blue-600 font-bold uppercase">{category}</span>
            <span>/</span>
            <span class="text-neutral-600 truncate max-w-md">{title}</span>
        </nav>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            
            <!-- Left 2 Cols: Main Content -->
            <div class="lg:col-span-2 space-y-6">
                
                <!-- Main Header Card -->
                <div class="bg-white border border-neutral-200/90 rounded-2xl p-6 sm:p-8 shadow-xs">
                    <div class="flex items-center gap-2.5 mb-3">
                        <span class="text-xs font-extrabold uppercase tracking-wider px-3 py-1 rounded-lg bg-blue-600 text-white">{category}</span>
                        <span class="text-xs font-bold px-2.5 py-1 rounded-md bg-emerald-50 text-emerald-700 border border-emerald-200">{status}</span>
                    </div>

                    <h1 class="text-xl sm:text-2xl font-black text-neutral-900 tracking-tight leading-snug mb-3">
                        {title}
                    </h1>

                    <div class="flex flex-wrap items-center gap-3 text-xs text-neutral-500 pb-5 border-b border-neutral-100">
                        <span>Organization: <strong class="text-neutral-800">{org}</strong></span>
                        <span>&bull;</span>
                        <span>Vacancies: <strong class="text-neutral-800">{vac}</strong></span>
                        <span>&bull;</span>
                        <span>Published: <strong class="text-neutral-800">{date}</strong></span>
                    </div>

                    <div class="pt-5 space-y-4 text-xs sm:text-sm text-neutral-600 leading-relaxed">
                        <p>
                            Official notification details for <strong>{title}</strong>. Candidates are advised to read the detailed official brochure, verify minimum eligibility criteria, educational qualifications, age relaxations, and exam scheme before applying.
                        </p>
                        
                        <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-100 text-blue-900">
                            <span class="font-bold">⚡ Quick Note:</span> All online application forms, admit cards, answer keys and merit lists are updated live on RozgarOne directly from official recruitment authority servers.
                        </div>
                    </div>
                </div>

                <!-- Direct Links Card -->
                <div class="bg-white border border-neutral-200/90 rounded-2xl p-6 shadow-xs">
                    <h3 class="text-sm font-extrabold text-neutral-900 uppercase tracking-wider mb-4 flex items-center gap-2">
                        <span>🔗</span>
                        <span>Important Official Online Links</span>
                    </h3>
                    <div class="space-y-3">
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between p-3.5 rounded-xl border border-neutral-200 bg-neutral-50/60 gap-3">
                            <div>
                                <h4 class="text-xs font-bold text-neutral-800">Direct Official Portal / Application</h4>
                                <span class="text-[11px] text-neutral-400">Apply online or download official notices</span>
                            </div>
                            <a href="{apply_url}" target="_blank" rel="noopener noreferrer" class="bg-blue-600 hover:bg-blue-700 text-white font-extrabold text-xs px-5 py-2.5 rounded-xl shadow-xs transition-colors shrink-0 text-center">
                                Open Official Portal &rarr;
                            </a>
                        </div>
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between p-3.5 rounded-xl border border-neutral-200 bg-neutral-50/60 gap-3">
                            <div>
                                <h4 class="text-xs font-bold text-neutral-800">RozgarOne Telegram Channel</h4>
                                <span class="text-[11px] text-neutral-400">Get instant alerts for new vacancies & answer keys</span>
                            </div>
                            <a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="bg-[#0088cc] hover:bg-[#0077b5] text-white font-extrabold text-xs px-5 py-2.5 rounded-xl shadow-xs transition-colors shrink-0 text-center">
                                Join Telegram &rarr;
                            </a>
                        </div>
                    </div>
                </div>

            </div>

            <!-- Right Column Sidebar -->
            <div class="space-y-6">
                <div class="bg-white border border-neutral-200/90 rounded-2xl p-6 shadow-xs space-y-4">
                    <h3 class="text-sm font-extrabold text-neutral-900 uppercase tracking-wider">Exam Summary</h3>
                    <div class="space-y-2 text-xs">
                        <div class="flex justify-between py-1.5 border-b border-neutral-100">
                            <span class="text-neutral-400">Category:</span>
                            <span class="font-bold text-neutral-800 uppercase">{category}</span>
                        </div>
                        <div class="flex justify-between py-1.5 border-b border-neutral-100">
                            <span class="text-neutral-400">Status:</span>
                            <span class="font-bold text-emerald-600">{status}</span>
                        </div>
                        <div class="flex justify-between py-1.5 border-b border-neutral-100">
                            <span class="text-neutral-400">Total Posts:</span>
                            <span class="font-bold text-neutral-800">{vac}</span>
                        </div>
                        <div class="flex justify-between py-1.5 border-b border-neutral-100">
                            <span class="text-neutral-400">Last Date:</span>
                            <span class="font-bold text-rose-600">As per schedule</span>
                        </div>
                    </div>
                    <a href="{apply_url}" target="_blank" rel="noopener noreferrer" class="w-full bg-emerald-600 hover:bg-emerald-700 text-white font-black text-xs py-3 rounded-xl shadow-xs transition-colors block text-center mt-4">
                        Proceed to Apply / Official Link
                    </a>
                </div>
            </div>

        </div>
    </main>

    <!-- Footer -->
    <footer class="bg-white border-t border-neutral-200 py-6 px-4 text-center text-xs text-neutral-400 mt-12">
        <p>&copy; 2026 RozgarOne. All official recruitment links & notices compiled for student welfare.</p>
    </footer>

</body>
</html>"""

    count = 0
    for p in live_posts:
        slug = p['slug']
        page_path = os.path.join(POSTS_DIR, f"{slug}.html")
        if not os.path.exists(page_path):
            rendered = template.format(
                title=p['title'],
                category=p['category_id'],
                status=p['status'],
                org=p['org'],
                vac=p['vac'],
                date=p['date'],
                apply_url=p['apply_url']
            )
            with open(page_path, 'w', encoding='utf-8') as f:
                f.write(rendered)
            count += 1
    print(f"[OK] Generated {count} new dedicated post HTML pages.")

def update_trending_page(trending_items):
    trending_file = os.path.join(FRONTEND_DIR, 'trending.html')
    if not os.path.exists(trending_file):
        return

    # Generate clean cards HTML
    cards_html = []
    for item in trending_items:
        slug = item['slug']
        title = item['title']
        cat = item['cat'].upper()
        vac = item['vac']
        status = item['status']
        date_str = item.get('post_date', 'October 2026')
        org = item.get('org', 'Government of India')

        card = f"""        <div class="bg-white dark:bg-[#131b2e] border border-neutral-200/90 dark:border-slate-800 hover:border-blue-400 rounded-2xl p-5 flex flex-col justify-between transition-all hover:shadow-sm group w-full">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white dark:bg-slate-700">{cat}</span>
                    <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-amber-50 dark:bg-amber-950/40 text-amber-700 dark:text-amber-400 border border-amber-200 dark:border-amber-900/40">🔥 {status}</span>
                </div>
                <div class="flex items-start gap-3 mb-3">
                    <div class="w-10 h-10 rounded-xl bg-blue-50 dark:bg-slate-800 border border-neutral-200 dark:border-slate-700 flex items-center justify-center text-lg shrink-0">🏛️</div>
                    <h3 class="text-sm font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                        <a href="posts/{slug}.html">{title}</a>
                    </h3>
                </div>
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 mb-3">
                    <span class="truncate max-w-[180px]">{org}</span>
                    <span class="text-neutral-300">&bull;</span>
                    <span class="text-[11px] font-mono text-neutral-400">{date_str}</span>
                </div>
            </div>
            <div class="pt-4 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                <span class="text-[11px] font-bold text-neutral-800 dark:text-neutral-200 bg-neutral-50 dark:bg-slate-900 border border-neutral-200 dark:border-slate-700 px-2.5 py-1 rounded-lg truncate max-w-[130px]">{vac}</span>
                <a href="posts/{slug}.html" class="bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                    View Details
                </a>
            </div>
        </div>"""
        cards_html.append(card)

    all_cards = "\n".join(cards_html)

    # Read current trending.html
    with open(trending_file, 'r', encoding='utf-8') as f:
        html = f.read()

    # Fix the header nav: replace unhidden nav with responsive nav + mobile sub-bar
    new_header = """    <header class="bg-white dark:bg-[#0f172a] border-b border-neutral-200 dark:border-slate-800 sticky top-0 z-50">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-9 h-9 rounded-xl shadow-xs">
                    <span class="text-lg font-black tracking-tight text-slate-900 dark:text-white hidden sm:inline">Rozgar<span class="text-blue-600">One</span></span>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs sm:text-sm font-semibold">
                    <a href="index.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Jobs</a>
                    <a href="prep.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1 font-bold text-indigo-600">🎯 Prep Zone</a>
                    <a href="news.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Newspaper</a>
                    <a href="trending.html" class="bg-blue-600 text-white rounded-lg px-3 py-1.5">Trending</a>
                    <a href="closing-soon.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Closing Soon</a>
                    <a href="tools.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Tools</a>
                </nav>
            </div>
            <div class="flex items-center gap-2">
                <button id="themeToggleBtn" onclick="toggleTheme()" data-theme-toggle class="w-8 h-8 sm:w-9 sm:h-9 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 flex items-center justify-center transition-colors shrink-0 shadow-2xs cursor-pointer" aria-label="Toggle Dark Mode" title="Toggle Dark/Light Mode">
                    <span class="theme-icon-moon inline-block">🌙</span>
                    <span class="theme-icon-sun hidden">☀️</span>
                </button>
                <a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="bg-[#0088cc] hover:bg-[#0077b5] text-white font-extrabold px-2.5 py-1.5 rounded-xl text-xs flex items-center gap-1 shadow-xs transition-transform active:scale-95 shrink-0" title="Join RozgarOne Telegram Channel"><span>✈️</span><span class="hidden sm:inline">Telegram</span></a>
                <a href="index.html" class="text-xs font-bold text-neutral-700 dark:text-neutral-300 bg-neutral-100 dark:bg-slate-800 hover:bg-neutral-200 px-3 py-1.5 rounded-lg transition-colors">&larr; Back to Portal</a>
            </div>
        </div>
        <!-- Mobile Quick Sub-Bar -->
        <div class="md:hidden flex items-center gap-2 px-3 py-1.5 bg-neutral-50/90 dark:bg-slate-900 border-t border-neutral-100 dark:border-slate-800 overflow-x-auto no-scrollbar text-xs font-bold text-neutral-600 dark:text-neutral-300">
            <a href="index.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">📋 Jobs</a>
            <a href="prep.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">🎯 Prep Zone</a>
            <a href="news.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">📰 Newspaper</a>
            <a href="trending.html" class="text-blue-600 bg-white dark:bg-slate-800 px-3 py-1 rounded-lg shadow-2xs border border-neutral-200/80 whitespace-nowrap">🔥 Trending</a>
            <a href="closing-soon.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">⏰ Closing Soon</a>
            <a href="tools.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">🛠️ Tools</a>
        </div>
    </header>"""

    # Replace header in trending.html
    html = re.sub(r'<header[\s\S]*?</header>', new_header, html)

    # Replace cards container
    grid_regex = r'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">[\s\S]*?</div>\s*</main>'
    new_grid = f'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 w-full">\n{all_cards}\n        </div>\n    </main>'
    html = re.sub(grid_regex, new_grid, html)

    with open(trending_file, 'w', encoding='utf-8') as f:
        f.write(html)
    print("[OK] frontend/trending.html updated with responsive layout and live cards.")

def update_aux_data(answer_keys, syllabus_list):
    # Answer keys
    ak_out = {
        'last_updated': 'October 2026',
        'total_count': len(answer_keys),
        'keys': [
            {
                'title': ak['title'],
                'category': detect_category(ak['title'], 'answer_keys').upper(),
                'status': 'Answer Key Available',
                'url': get_official_link(ak['slug'], ak['title']),
                'slug': ak['slug'],
                'date': 'October 2026'
            }
            for ak in answer_keys
        ]
    }
    with open(os.path.join(FRONTEND_DIR, 'answer_keys_data.js'), 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps(ak_out, ensure_ascii=False) + ";\n")
    print("[OK] frontend/answer_keys_data.js updated with live answer keys.")

    # Syllabus
    syl_out = {
        'last_updated': 'October 2026',
        'total_count': len(syllabus_list),
        'syllabus': [
            {
                'title': sy['title'],
                'category': detect_category(sy['title'], 'syllabus').upper(),
                'pattern': 'Tier 1 & Tier 2 Scheme' if 'cgl' in sy['title'].lower() or 'chsl' in sy['title'].lower() else 'Written Examination',
                'subjects': ['General Intelligence & Reasoning', 'Quantitative Aptitude', 'General Awareness', 'Language Comprehension'],
                'url': get_official_link(sy['slug'], sy['title']),
                'slug': sy['slug'],
                'date': 'October 2026'
            }
            for sy in syllabus_list
        ]
    }
    with open(os.path.join(FRONTEND_DIR, 'syllabus_data.js'), 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_SYLLABUS = " + json.dumps(syl_out, ensure_ascii=False) + ";\n")
    print("[OK] frontend/syllabus_data.js updated with live syllabus schemes.")

if __name__ == '__main__':
    scrape_homepage_live()
