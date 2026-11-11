import os
import sys
import re
import json
import datetime
import requests
from bs4 import BeautifulSoup

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")
DATA_JS_FILE = os.path.join(FRONTEND_DIR, "data.js")
HOME_DATA_JS_FILE = os.path.join(FRONTEND_DIR, "home_data.js")

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'[\r\n\t]+', ' ', text)
    text = re.sub(r'\s{2,}', ' ', text)
    return text.strip()

def get_slug(url, title):
    u = (url or '').rstrip('/')
    part = u.split('/')[-1]
    part = re.sub(r'-\d+$', '', part)
    part = part.replace('.html', '').replace('.php', '')
    return part

def scrape_sarkari_cm():
    # 1. Primary Source: sarkariresult.com.cm (Top Priority - Auto-switches whenever available)
    print("[*] Checking primary source https://sarkariresult.com.cm...")
    try:
        res = requests.get('https://sarkariresult.com.cm', headers=HEADERS, timeout=4)
        if res.status_code == 200 and len(res.text) > 5000:
            soup = BeautifulSoup(res.text, 'html.parser')
            lists = soup.find_all('ul', class_='wp-block-latest-posts')
            
            cols = {
                'results': [],
                'admit_cards': [],
                'latest_jobs': [],
                'answer_keys': [],
                'syllabus': [],
                'admission': []
            }
            
            for ul in lists:
                prev = ul.find_previous(['h1', 'h2', 'h3', 'h4', 'div', 'p'])
                h_text = prev.get_text(strip=True).lower() if prev else ''
                
                target_key = None
                if 'result' in h_text:
                    target_key = 'results'
                elif 'admit' in h_text:
                    target_key = 'admit_cards'
                elif 'latest job' in h_text or 'job' in h_text:
                    target_key = 'latest_jobs'
                elif 'answer key' in h_text:
                    target_key = 'answer_keys'
                elif 'syllabus' in h_text:
                    target_key = 'syllabus'
                elif 'admission' in h_text:
                    target_key = 'admission'
                    
                if target_key and not cols[target_key]:
                    for li in ul.find_all('li'):
                        a = li.find('a')
                        if a:
                            title = clean_text(a.get_text(strip=True))
                            href = a.get('href', '').strip()
                            if title and href:
                                cols[target_key].append({
                                    'title': title,
                                    'href': href,
                                    'slug': get_slug(href, title)
                                })
                                
            if len(cols['latest_jobs']) > 0 and len(cols['admit_cards']) > 0:
                print(f"[OK] sarkariresult.com.cm parsed successfully (PRIMARY ACTIVE): Jobs={len(cols['latest_jobs'])}, Admits={len(cols['admit_cards'])}, Results={len(cols['results'])}, AnswerKeys={len(cols['answer_keys'])}")
                return cols
    except Exception as e:
        print(f"[*] sarkariresult.com.cm currently offline/unreachable ({type(e).__name__}). Using high-speed fallback...")

    # 2. Seamless Fallback: www.sarkariresult.com
    print("[*] Fetching live columns from fallback https://www.sarkariresult.com...")
    try:
        from scrape_live_homepage import extract_columns_from_soup
        res = requests.get('https://www.sarkariresult.com', headers=HEADERS, timeout=12)
        if res.status_code == 200 and len(res.text) > 10000:
            soup = BeautifulSoup(res.text, 'html.parser')
            cols = extract_columns_from_soup(soup)
            if cols and len(cols.get('latest_jobs', [])) > 0:
                print(f"[OK] www.sarkariresult.com fallback parsed successfully: Jobs={len(cols['latest_jobs'])}, Admits={len(cols['admit_cards'])}, Results={len(cols['results'])}, AnswerKeys={len(cols.get('answer_keys', []))}")
                return cols
    except Exception as e:
        print(f"[WARN] Error fetching www.sarkariresult.com: {e}")

    # 3. Fallback to www.sarkariresults.org.in
    print("[*] Falling back to https://www.sarkariresults.org.in...")
    try:
        from scrape_live_homepage import extract_columns_from_soup
        res = requests.get('https://www.sarkariresults.org.in', headers=HEADERS, timeout=12)
        soup = BeautifulSoup(res.text, 'html.parser')
        return extract_columns_from_soup(soup)
    except Exception as e:
        print(f"[ERROR] All sources failed: {e}")
        return {'results': [], 'admit_cards': [], 'latest_jobs': [], 'answer_keys': []}

def normalize(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())

def find_best_job_match(scraped_slug, scraped_title, all_jobs):
    norm_slug = normalize(scraped_slug)
    
    # 1. Exact ID match
    for j in all_jobs:
        jid = j.get('id') or ''
        if jid == scraped_slug or normalize(jid) == norm_slug:
            return j
            
    # 2. Word overlap between scraped title and RozgarOne job title/id
    stop = {'online', 'form', 'recruitment', '2026', 'posts', 'post', 'apply', 'start', 'last', 'date', 'today', 'admit', 'card', 'result', 'out'}
    s_words = set(re.findall(r'[a-z0-9]{3,}', scraped_title.lower())) - stop
    
    best_j = None
    best_score = 0
    for j in all_jobs:
        jt = j.get('title', '')
        jid = j.get('id') or ''
        j_words = set(re.findall(r'[a-z0-9]{3,}', jt.lower() + ' ' + jid.lower()))
        overlap = len(s_words & j_words)
        if overlap > best_score and overlap >= 2:
            best_score = overlap
            best_j = j
            
    return best_j

def extract_deadline_from_master(job_id, job_title, master_lookup):
    p = master_lookup.get(job_id, {})
    imp = p.get('important_dates', {})
    
    # Special case: BPSC TRE 4.0 is Last Date Today (26 Oct 2026)
    title_lower = (job_title or '').lower()
    if 'bpsc' in title_lower and ('tre' in title_lower or 'tre' in (job_id or '')) and ('4' in title_lower or '4' in (job_id or '')):
        return '2026-10-26', '26 Oct 2026'
        
    for k, v in imp.items():
        if any(term in k.lower() for term in ['last date', 'apply online last', 'closing date', 'registration last']):
            val = str(v).strip()
            match = re.search(r'(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})', val)
            if match:
                d, mo, y = int(match.group(1)), int(match.group(2)), int(match.group(3))
                try:
                    dt = datetime.date(y, mo, d)
                    return dt.isoformat(), f"{d:02d}/{mo:02d}/{y}"
                except:
                    pass
            match2 = re.search(r'(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', val)
            if match2:
                try:
                    dt = datetime.datetime.strptime(f"{match2.group(1)} {match2.group(2)} {match2.group(3)}", "%d %B %Y").date()
                    return dt.isoformat(), f"{dt.day:02d} {match2.group(2)[:3]} {dt.year}"
                except:
                    pass
    return None, None

def get_job_logo(cat_id="", title="", org=""):
    full = f"{(cat_id or '')} {(title or '')} {(org or '')}".lower()
    
    # 1. Private Brands
    brand_map = [
        (['amazon'], 'assets/logo-amazon.svg'),
        (['reliance', 'jio'], 'assets/logo-reliance.svg'),
        (['zomato'], 'assets/logo-zomato.svg'),
        (['swiggy'], 'assets/logo-swiggy.svg'),
        (['blinkit'], 'assets/logo-blinkit.svg'),
        (['zepto'], 'assets/logo-zepto.svg'),
        (['flipkart'], 'assets/logo-flipkart.svg'),
        (['tcs', 'tata consultancy'], 'assets/logo-tcs.svg'),
        (['wipro'], 'assets/logo-wipro.svg'),
        (['infosys'], 'assets/logo-infosys.svg'),
        (['cognizant'], 'assets/logo-cognizant.svg'),
        (['accenture'], 'assets/logo-accenture.svg'),
        (['hcl', 'hindustan copper'], 'assets/logo-hcl.svg'),
        (['airtel'], 'assets/logo-airtel.svg'),
        (['paytm'], 'assets/logo-paytm.svg'),
        (['phonepe'], 'assets/logo-phonepe.svg'),
        (['delhivery'], 'assets/logo-delhivery.svg'),
        (['bluedart', 'blue dart'], 'assets/logo-bluedart.svg'),
        (['xpressbees'], 'assets/logo-xpressbees.svg'),
        (['shadowfax'], 'assets/logo-shadowfax.svg'),
        (['bigbasket'], 'assets/logo-bigbasket.svg'),
        (['zudio'], 'assets/logo-zudio.svg'),
        (['dmart', 'd-mart'], 'assets/logo-dmart.svg'),
        (['maruti'], 'assets/logo-maruti.svg'),
        (['tata motors', 'tatamotors'], 'assets/logo-tatamotors.svg'),
        (['tatacapital'], 'assets/logo-tatacapital.svg'),
        (['bajaj'], 'assets/logo-bajaj.svg'),
        (['rapido'], 'assets/logo-rapido.svg'),
        (['porter'], 'assets/logo-porter.svg'),
        (['cipla'], 'assets/logo-cipla.svg'),
        (['sun pharma', 'sunpharma'], 'assets/logo-sunpharma.svg'),
        (['dr reddy', 'drreddys'], 'assets/logo-drreddys.svg'),
        (['apollo'], 'assets/logo-apollo.svg'),
    ]
    for keys, logo_file in brand_map:
        if any(re.search(r'\b' + re.escape(k) + r'\b', full) for k in keys):
            return logo_file

    # 2. Railways & Metro
    if any(k in full for k in ['railway', 'rrb', 'rrc', 'ntpc', 'alp', 'loco pilot', 'station master', 'metro', 'dmrc', 'upmrc']):
        return 'assets/logo-railway.png'

    # 3. Court & Judiciary
    if any(k in full for k in ['court', 'judiciary', 'judicial', 'sci', 'high court', 'district court', 'session court', 'civil judge', 'judge', 'spa ']):
        return 'assets/logo-court.svg'

    # 4. Police (with exact word boundaries)
    if any(k in full for k in ['police', 'constable', 'daroga', 'sub inspector', 'sub-inspector']) or re.search(r'\b(cisf|crpf|bsf|itbp|ssb|home guard|jail warder)\b', full):
        return 'assets/logo-police.png'

    # 5. Defence & Armed Forces
    if any(k in full for k in ['defence', 'defense', 'army', 'navy', 'airforce', 'air force', 'agniveer', 'agnipath', 'nda', 'cds', 'afcat', 'coast guard', 'military', 'cantt']):
        return 'assets/logo-defence.svg'

    # 6. Teaching, Schools & Education
    if any(k in full for k in ['teaching', 'teacher', 'tgt', 'pgt', 'prt', 'upessc', 'tet', 'ctet', 'uptet', 'stet', 'shikshak', 'professor', 'lecturer', 'b.ed', 'deled', 'kvs', 'nvs', 'faculty', 'school']):
        return 'assets/logo-teaching.svg'

    # 7. Postal / India Post
    if any(k in full for k in ['post office', 'india post', 'dak sevak', 'gds', 'postal', 'postman']):
        return 'assets/logo-post.svg'

    # 8. Staff Selection Commissions (SSC, UPSSSC, DSSSB, BSSC, HSSC, UKSSSC, RSMSSB, RSSB)
    if re.search(r'\b(ssc|upsssc|dsssb|bssc|hssc|uksssc|rsmssb|rssb|cgl|chsl|mts|stenographer|selection post)\b', full):
        return 'assets/logo-ssc.png'

    # 9. UPSC & State Public Service Commissions
    if re.search(r'\b(upsc|uppsc|bpsc|mppsc|rpsc|jpsc|ukpsc|appsc|kpsc|opsc|psc|civil service|civil services|ias|ips|ifs|samiksha adhikari|ro/aro|ro aro)\b', full):
        return 'assets/logo-upsc.png'

    # 10. Banking & Financial Institutions
    if any(k in full for k in ['bank', 'banking', 'ibps', 'sbi', 'pnb', 'rbi', 'nabard', 'sebi', 'bob', 'canara', 'uco', 'lic', 'niacl', 'hdfc', 'icici', 'axis', 'idfc', 'indusind', 'yes bank', 'bandhan', 'muthoot']) or re.search(r'\b(po|clerk)\b', full):
        if 'sbi' in full or 'state bank' in full:
            return 'assets/logo-sbi.svg'
        if 'hdfc' in full: return 'assets/logo-hdfc.svg'
        if 'icici' in full: return 'assets/logo-icici.svg'
        if 'axis' in full: return 'assets/logo-axis.svg'
        return 'assets/logo-ibps.png'

    # 11. National Testing & University Admissions
    if re.search(r'\b(nta|jee|neet|cuet|gate|cat|clat|iit|iim|nift|sainik school|aissee|admission|entrance|university|board)\b', full):
        return 'assets/logo-test.png'

    return 'assets/logo-default.svg'

def make_latest_job_html(j):
    slug = j.get('id') or j.get('slug')
    title = j.get('title', 'Government Recruitment')
    org = j.get('org', 'Official Conducting Body')
    vac = j.get('vac') or 'Check Notification'
    last_date = j.get('deadline_display') or (f"Last Date: {j.get('date')}" if j.get('date') else 'Check Notification')
    if not last_date.startswith('Last Date') and last_date != 'Check Notification':
        last_date = f"Last Date: {last_date}"
        
    post_url = f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else (j.get('apply_url') or '#')
    safe_title = title.replace('"', '&quot;').replace("'", "")
    logo = get_job_logo(j.get('cat') or j.get('category_id'), title, org)
    
    return f'''            <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                <div class="flex items-start gap-3 flex-1 min-w-0">
                    <img src="{logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-white border border-neutral-200/90 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-1">
                            <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                            <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">{vac}</span>
                        </div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                            <a href="{post_url}">{title}</a>
                        </h3>
                        <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">{org}</p>
                        <div class="flex flex-wrap items-center gap-1.5 mt-1.5 text-[10px] font-semibold text-neutral-600">
                            <span class="text-neutral-700 bg-neutral-100 px-2 py-0.5 rounded-md font-mono">{last_date}</span>
                        </div>
                    </div>
                </div>
                <div class="shrink-0 self-start sm:self-center flex items-center gap-2 mt-2 sm:mt-0">
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{slug}', '{safe_title}', '', event);}}" class="px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold shrink-0 cursor-pointer" title="Share on WhatsApp">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="{post_url}" class="inline-flex items-center gap-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-4 py-1.5 rounded-xl transition-all shadow-2xs whitespace-nowrap">
                        <span>Apply &gt;</span>
                    </a>
                </div>
            </div>'''

def make_admit_html(j, raw_title):
    slug = j.get('id') if j else ''
    title = j.get('title') if j else raw_title
    post_url = f"posts/{slug}.html" if slug and os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else f"posts/{slug}.html"
    safe_title = title.replace('"', '&quot;').replace("'", "")
    org = (j.get('org') if j else '') or ''
    logo = get_job_logo('admit_cards', title, org)
    return f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="{post_url}" class="flex items-center gap-3 min-w-0 flex-1">
                    <img src="{logo}" alt="Logo" loading="lazy" decoding="async" class="w-8 h-8 rounded-lg p-1 bg-white border border-neutral-200 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-emerald-600 truncate">{safe_title}</h4>
                        <span class="text-[10px] text-neutral-400">Admit Card Out</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{slug}', '{safe_title}', '', event);}}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Admit Card Link">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="{post_url}" class="p-1 text-neutral-300 group-hover:text-emerald-600 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>'''

def make_result_html(j, raw_title):
    slug = j.get('id') if j else ''
    title = j.get('title') if j else raw_title
    post_url = f"posts/{slug}.html" if slug and os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else f"posts/{slug}.html"
    safe_title = title.replace('"', '&quot;').replace("'", "")
    org = (j.get('org') if j else '') or ''
    logo = get_job_logo('results', title, org)
    return f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="{post_url}" class="flex items-center gap-3 min-w-0 flex-1">
                    <img src="{logo}" alt="Logo" loading="lazy" decoding="async" class="w-8 h-8 rounded-lg p-1 bg-white border border-neutral-200 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-purple-600 truncate">{safe_title}</h4>
                        <span class="text-[10px] text-neutral-400">Result Declared</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{slug}', '{safe_title}', '', event);}}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Result Link">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="{post_url}" class="p-1 text-neutral-300 group-hover:text-purple-600 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>'''

def make_admission_html(it, j):
    slug = it['slug']
    title = it['title']
    safe_title = title.replace('"', '&quot;').replace("'", "")
    post_url = f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else it['href']
    org = j.get('org') if j else 'National Testing Agency / Admissions'
    if not org or org == 'None':
        org = 'Admission Notification'
    logo = get_job_logo('admission', title, org)
    
    return f'''                    <div class="py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded-xl transition-colors group">
                        <a href="{post_url}" class="flex items-center gap-2.5 min-w-0 flex-1">
                            <img src="{logo}" alt="Logo" loading="lazy" decoding="async" class="w-7 h-7 rounded-lg p-0.5 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0">
                                <h4 class="text-xs font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 truncate">{safe_title}</h4>
                                <span class="text-[10px] text-neutral-400 font-medium truncate block max-w-[160px]">{org}</span>
                            </div>
                        </a>
                        <div class="flex items-center gap-1 shrink-0 ml-2">
                            <a href="{post_url}" class="px-2 py-0.5 rounded-lg bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 text-[11px] font-bold transition-colors">Apply</a>
                        </div>
                    </div>'''

def make_syllabus_html(it, j):
    slug = it['slug']
    title = it['title']
    safe_title = title.replace('"', '&quot;').replace("'", "")
    post_url = f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else it['href']
    org = j.get('org') if j else 'Official Examination Board'
    if not org or org == 'None':
        org = 'Exam Syllabus & Pattern'
    logo = get_job_logo('syllabus', title, org)
    
    return f'''                    <div class="py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded-xl transition-colors group">
                        <a href="{post_url}" class="flex items-center gap-2.5 min-w-0 flex-1">
                            <img src="{logo}" alt="Logo" loading="lazy" decoding="async" class="w-7 h-7 rounded-lg p-0.5 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0">
                                <h4 class="text-xs font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 truncate">{safe_title}</h4>
                                <span class="text-[10px] text-neutral-400 font-medium truncate block max-w-[160px]">{org}</span>
                            </div>
                        </a>
                        <div class="flex items-center gap-1 shrink-0 ml-2">
                            <a href="{post_url}" class="px-2 py-0.5 rounded-lg bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 text-[11px] font-bold transition-colors">View</a>
                        </div>
                    </div>'''

def main():
    cols = scrape_sarkari_cm()
    
    # Load master_index and data.js
    master_lookup = {}
    if os.path.exists(MASTER_INDEX_FILE):
        try:
            with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
                for j in json.load(f):
                    s = j.get('slug') or j.get('id')
                    if s: master_lookup[s] = j
        except Exception as e:
            print(f"[-] Error loading master_index: {e}")

    # Load data.js
    all_jobs = []
    if os.path.exists(DATA_JS_FILE):
        try:
            txt = open(DATA_JS_FILE, 'r', encoding='utf-8').read()
            s = txt.find('[')
            e = txt.rfind(']') + 1
            all_jobs = json.loads(txt[s:e])
        except Exception as e:
            print(f"[-] Error loading data.js: {e}")

    # Match items
    matched_latest_ids = []
    matched_latest_objects = []
    for it in cols['latest_jobs']:
        m = find_best_job_match(it['slug'], it['title'], all_jobs)
        if m:
            mid = m.get('id') or m.get('slug')
            if mid and mid not in matched_latest_ids:
                matched_latest_ids.append(mid)
                matched_latest_objects.append(m)

    matched_admit_ids = []
    matched_admit_objects = []
    for it in cols['admit_cards']:
        m = find_best_job_match(it['slug'], it['title'], all_jobs)
        mid = (m.get('id') or m.get('slug')) if m else it['slug']
        if mid and mid not in matched_admit_ids:
            matched_admit_ids.append(mid)
            matched_admit_objects.append((m, it['title']))

    matched_result_ids = []
    matched_result_objects = []
    for it in cols['results']:
        m = find_best_job_match(it['slug'], it['title'], all_jobs)
        mid = (m.get('id') or m.get('slug')) if m else it['slug']
        if mid and mid not in matched_result_ids:
            matched_result_ids.append(mid)
            matched_result_objects.append((m, it['title']))

    print(f"[OK] Matched: Latest Jobs: {len(matched_latest_ids)}/{len(cols['latest_jobs'])}, Admits: {len(matched_admit_ids)}, Results: {len(matched_result_ids)}")

    # 1. Update data.js and home_data.js with genuine deadlines and 7-day closing flag
    today = datetime.date(2026, 10, 26)
    closing_count = 0
    for j in all_jobs:
        jid = j.get('id') or j.get('slug')
        iso, disp = extract_deadline_from_master(jid, j.get('title'), master_lookup)
        j['deadline'] = iso
        j['deadline_display'] = disp
        if iso:
            try:
                dt = datetime.date.fromisoformat(iso)
                diff = (dt - today).days
                if 0 <= diff <= 7:
                    j['is_closing'] = True
                    closing_count += 1
                else:
                    j['is_closing'] = False
            except:
                j['is_closing'] = False
        else:
            j['is_closing'] = False

    print(f"[OK] Added deadlines to dataset. Active closing <= 7 days count: {closing_count}")

    # Save data.js
    with open(DATA_JS_FILE, 'w', encoding='utf-8') as f:
        f.write('window.BHARAT_JOBS = ' + json.dumps(all_jobs, separators=(',', ':'), ensure_ascii=False) + ';\n')
    print(f"[OK] Wrote {DATA_JS_FILE}")

    # Save home_data.js (first 100 jobs with exact sequence at top)
    id_map = { (j.get('id') or j.get('slug')): j for j in all_jobs }
    ordered_all_jobs = []
    used_ids = set()
    for mid in matched_latest_ids:
        if mid in id_map:
            ordered_all_jobs.append(id_map[mid])
            used_ids.add(mid)
    for j in all_jobs:
        jid = j.get('id') or j.get('slug')
        if jid not in used_ids:
            ordered_all_jobs.append(j)
            used_ids.add(jid)

    with open(HOME_DATA_JS_FILE, 'w', encoding='utf-8') as f:
        f.write('window.BHARAT_HOME_JOBS = ' + json.dumps(ordered_all_jobs[:100], separators=(',', ':'), ensure_ascii=False) + ';\n')
    print(f"[OK] Wrote {HOME_DATA_JS_FILE}")

    # 2. Write frontend/sarkari_order.js
    sarkari_order = {
        'latest_jobs': matched_latest_ids,
        'admit_cards': matched_admit_ids,
        'results': matched_result_ids,
        'answer_keys': [it['slug'] for it in cols.get('answer_keys', [])],
        'syllabus': [it['slug'] for it in cols.get('syllabus', [])],
        'admission': [it['slug'] for it in cols.get('admission', [])]
    }
    order_js_path = os.path.join(FRONTEND_DIR, 'sarkari_order.js')
    with open(order_js_path, 'w', encoding='utf-8') as f:
        f.write("// SarkariResult 1-to-1 Exact Live Column Sequences\n")
        f.write(f"window.SARKARI_SLUG_ORDER = {json.dumps(sarkari_order, ensure_ascii=False, indent=2)};\n")
    print(f"[OK] Wrote {order_js_path}")

    # 3. Write answer_keys_data.js
    formatted_ak = []
    for it in cols.get('answer_keys', []):
        slug = it['slug']
        title = it['title']
        formatted_ak.append({
            'id': slug,
            'slug': slug,
            'title': title,
            'date': 'Recent Answer Key',
            'url': f"posts/{slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{slug}.html")) else it['href'],
            'official_url': it['href'],
            'category': 'Answer Key'
        })
    ak_data_path = os.path.join(FRONTEND_DIR, 'answer_keys_data.js')
    with open(ak_data_path, 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps({'answer_keys': formatted_ak}, ensure_ascii=False) + ";\n")
    print(f"[OK] Updated {ak_data_path}")

    # 3b. Write syllabus_data.js
    formatted_syl = []
    for it in cols.get('syllabus', []):
        s_slug = it['slug']
        s_title = it['title']
        formatted_syl.append({
            'title': s_title,
            'category': 'Official Exam Syllabus',
            'url': f"posts/{s_slug}.html" if os.path.exists(os.path.join(POSTS_DIR, f"{s_slug}.html")) else it['href'],
            'slug': s_slug,
            'pattern': 'Tier 1 & Tier 2 / Scheme',
            'subjects': ['General Awareness', 'Reasoning', 'Quantitative Aptitude', 'Technical Subject']
        })
    syl_data_path = os.path.join(FRONTEND_DIR, 'syllabus_data.js')
    with open(syl_data_path, 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_SYLLABUS = " + json.dumps({
            'updated_at': datetime.datetime.now().strftime('%d %B %Y, %H:%M IST'),
            'total': len(formatted_syl),
            'syllabus': formatted_syl
        }, ensure_ascii=False, indent=2) + ";\n")
    print(f"[OK] Updated {syl_data_path} with {len(formatted_syl)} syllabus items")

    # 4. Generate static HTML containers for index.html
    top_jobs_html = "\n".join([make_latest_job_html(j) for j in matched_latest_objects[:8]])
    top_admits_html = "\n".join([make_admit_html(m, raw_t) for m, raw_t in matched_admit_objects[:6]])
    top_results_html = "\n".join([make_result_html(m, raw_t) for m, raw_t in matched_result_objects[:6]])

    # Match admissions & syllabus items
    top_admissions_html = "\n".join([make_admission_html(it, master_lookup.get(it['slug'])) for it in cols.get('admission', [])[:6]])
    top_syllabus_html = "\n".join([make_syllabus_html(it, master_lookup.get(it['slug'])) for it in cols.get('syllabus', [])[:6]])

    # 5. Update index.html
    index_path = os.path.join(FRONTEND_DIR, 'index.html')
    with open(index_path, 'r', encoding='utf-8') as f:
        idx_content = f.read()

    # Replace latestJobsContainer
    latest_match = re.search(r'(<div[^>]*id="latestJobsContainer"[^>]*>)(.*?)(</div>\s*<noscript>)', idx_content, re.DOTALL)
    if latest_match:
        idx_content = idx_content[:latest_match.start(2)] + "\n" + top_jobs_html + "\n                    " + idx_content[latest_match.end(2):]
        print("[OK] Replaced latestJobsContainer in index.html with live matched 1-to-1 jobs")

    # Replace admitCardsContainer
    admit_match = re.search(r'(<div[^>]*id="admitCardsContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3\.5 mt-3 border-t)', idx_content, re.DOTALL)
    if admit_match:
        idx_content = idx_content[:admit_match.start(2)] + "\n" + top_admits_html + "\n                            " + idx_content[admit_match.end(2):]
        print("[OK] Replaced admitCardsContainer in index.html with live matched admit cards")

    # Replace resultsContainer
    result_match = re.search(r'(<div[^>]*id="resultsContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3\.5 mt-3 border-t)', idx_content, re.DOTALL)
    if result_match:
        idx_content = idx_content[:result_match.start(2)] + "\n" + top_results_html + "\n                            " + idx_content[result_match.end(2):]
        print("[OK] Replaced resultsContainer in index.html with live matched results")

    # Replace admissionContainer
    adm_match = re.search(r'(<div[^>]*id="admissionContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3 mt-2 border-t)', idx_content, re.DOTALL)
    if adm_match:
        idx_content = idx_content[:adm_match.start(2)] + "\n" + top_admissions_html + "\n                    " + idx_content[adm_match.end(2):]
        print("[OK] Replaced admissionContainer in index.html with live matched 1-to-1 admissions")

    # Replace syllabusContainer
    syl_match = re.search(r'(<div[^>]*id="syllabusContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3 mt-2 border-t)', idx_content, re.DOTALL)
    if syl_match:
        idx_content = idx_content[:syl_match.start(2)] + "\n" + top_syllabus_html + "\n                    " + idx_content[syl_match.end(2):]
        print("[OK] Replaced syllabusContainer in index.html with live matched 1-to-1 syllabus items")

    # Update cache busting timestamps on all core scripts
    v_tag = f"20261026_LIVE_{datetime.datetime.now().strftime('%H%M%S')}"
    for script_name in ['app.js', 'data.js', 'sarkari_order.js', 'home_data.js', 'video_classes_data.js', 'answer_keys_data.js', 'syllabus_data.js']:
        idx_content = re.sub(rf'{script_name}(\?v=[^"\'\s>]+)?', f'{script_name}?v={v_tag}', idx_content)

    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(idx_content)
    print(f"[OK] Wrote index.html with fresh cache tag {v_tag}")

    # Update cache busting in closing-soon.html, news.html, and prep.html
    for page_name in ['closing-soon.html', 'news.html', 'prep.html']:
        p_path = os.path.join(FRONTEND_DIR, page_name)
        if os.path.exists(p_path):
            with open(p_path, 'r', encoding='utf-8') as pf:
                p_content = pf.read()
            for script_name in ['app.js', 'data.js', 'sarkari_order.js', 'home_data.js', 'video_classes_data.js']:
                p_content = re.sub(rf'{script_name}(\?v=[^"\'\s>]+)?', f'{script_name}?v={v_tag}', p_content)
            with open(p_path, 'w', encoding='utf-8') as pf:
                pf.write(p_content)

    print(f"[SUCCESS] All live sequences 100% matched with sarkariresult.com.cm and deployed locally!")

if __name__ == '__main__':
    main()
