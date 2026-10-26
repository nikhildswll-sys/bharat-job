import os
import sys
import re
import json
import requests
from bs4 import BeautifulSoup

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")

from scrape_live_homepage import extract_columns_from_soup, clean_text

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

print("[*] Fetching live homepage from SarkariResult...")
res = requests.get('https://www.sarkariresult.com', headers=headers, timeout=15)
soup = BeautifulSoup(res.text, 'html.parser')
cols = extract_columns_from_soup(soup)

print(f"[OK] Extracted: Admit Cards: {len(cols['admit_cards'])}, Results: {len(cols['results'])}, Answer Keys: {len(cols['answer_keys'])}, Latest Jobs: {len(cols['latest_jobs'])}")

# 1. Create frontend/sarkari_order.js
sarkari_order = {
    'admit_cards': [item['slug'] for item in cols['admit_cards']],
    'results': [item['slug'] for item in cols['results']],
    'answer_keys': [item['slug'] for item in cols['answer_keys']],
    'latest_jobs': [item['slug'] for item in cols['latest_jobs']]
}

order_js_path = os.path.join(FRONTEND_DIR, 'sarkari_order.js')
with open(order_js_path, 'w', encoding='utf-8') as f:
    f.write("// SarkariResult 1-to-1 Exact Live Column Sequences\n")
    f.write(f"window.SARKARI_SLUG_ORDER = {json.dumps(sarkari_order, ensure_ascii=False, indent=2)};\n")
print(f"[OK] Wrote {order_js_path}")

# 2. Update answer_keys_data.js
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
    f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps({'answer_keys': formatted_ak}, ensure_ascii=False) + ";\n")
print(f"[OK] Updated {ak_data_path} with {len(formatted_ak)} live answer keys")

# 3. Update app.js so SARKARI_SLUG_ORDER is defined and sorting is 100% reliable
app_js_path = os.path.join(FRONTEND_DIR, 'app.js')
with open(app_js_path, 'r', encoding='utf-8') as f:
    app_js = f.read()

# Make sure window.SARKARI_SLUG_ORDER fallback exists at top of app.js
if 'window.SARKARI_SLUG_ORDER' not in app_js[:1000]:
    app_js = f"window.SARKARI_SLUG_ORDER = window.SARKARI_SLUG_ORDER || {json.dumps(sarkari_order, ensure_ascii=False)};\n" + app_js

with open(app_js_path, 'w', encoding='utf-8') as f:
    f.write(app_js)
print(f"[OK] Updated {app_js_path} with live order fallback")

# 4. Generate Top 6 HTML for Homepage admitCardsContainer & resultsContainer
def make_latest_job_html(slug, raw_title, org="Official Conducting Body", last_date="Check Notification", qual="Check Details"):
    post_url = f"posts/{slug}.html"
    safe_title = raw_title.replace('"', '&quot;').replace("'", "")
    safe_org = org.replace('"', '&quot;').replace("'", "")
    safe_qual = qual.replace('"', '&quot;').replace("'", "")
    return f'''            <div class="py-3 sm:py-3.5 flex items-center justify-between gap-3 hover:bg-neutral-50/80 p-2 sm:p-2.5 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                <div class="flex items-start gap-3 flex-1 min-w-0">
                    <img src="assets/logo-default.svg?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-white border border-neutral-200/90 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                    <div class="min-w-0 flex-1">
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                            <a href="{post_url}">{safe_title}</a>
                        </h3>
                        <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">{safe_org}</p>
                        <div class="flex flex-wrap items-center gap-1.5 mt-1.5 text-[10px] font-semibold text-neutral-600">
                            <span class="text-neutral-700 bg-neutral-100 px-2 py-0.5 rounded-md font-mono">{safe_qual}</span>
                            <span class="text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-md font-bold font-mono text-[10px]">{last_date}</span>
                        </div>
                    </div>
                </div>
                <div class="shrink-0 self-center flex items-center gap-1.5">
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{slug}', '{safe_title}', '', event);}}" class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold shrink-0 cursor-pointer" title="Share on WhatsApp">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="{post_url}" class="inline-flex items-center gap-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-3.5 py-1.5 rounded-xl transition-all shadow-2xs whitespace-nowrap">
                        <span>Apply</span>
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>'''

def make_admit_html(slug, raw_title, date_label="Admit Card Released"):
    post_url = f"posts/{slug}.html"
    safe_title = raw_title.replace('"', '&quot;').replace("'", "")
    return f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="{post_url}" class="flex items-center gap-3 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 truncate">{safe_title}</h4>
                        <span class="text-[10px] text-neutral-400">{date_label}</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('{slug}', '{safe_title}', '', event);}}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Admit Card Link">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="{post_url}" class="p-1 text-neutral-300 group-hover:text-blue-600 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>'''

def make_result_html(slug, raw_title, date_label="Result Declared"):
    post_url = f"posts/{slug}.html"
    safe_title = raw_title.replace('"', '&quot;').replace("'", "")
    return f'''            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="{post_url}" class="flex items-center gap-3 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-purple-600 truncate">{safe_title}</h4>
                        <span class="text-[10px] text-neutral-400">{date_label}</span>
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

# Load master index to get org & qualification for latest jobs
master_lookup = {}
if os.path.exists(MASTER_INDEX_FILE):
    try:
        with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
            m_data = json.load(f)
            for j in m_data:
                s = j.get('slug') or j.get('id')
                if s: master_lookup[s] = j
    except Exception:
        pass

top_latest_jobs_html = []
for item in cols['latest_jobs'][:8]:
    s = item['slug']
    t = item['title']
    j = master_lookup.get(s, {})
    org = j.get('organization') or j.get('org') or 'Official Conducting Body'
    last_date = j.get('important_dates', {}).get('Online Apply Last Date') or j.get('deadline_display') or 'Last Date: Check Details'
    qual = j.get('qualification') or 'Check Details'
    top_latest_jobs_html.append(make_latest_job_html(s, t, org, last_date, qual))

top_latest_jobs_str = "\n".join(top_latest_jobs_html)
top_admits_html = "\n".join([make_admit_html(item['slug'], item['title']) for item in cols['admit_cards'][:6]])
top_results_html = "\n".join([make_result_html(item['slug'], item['title']) for item in cols['results'][:6]])

# 5. Update index.html
index_path = os.path.join(FRONTEND_DIR, 'index.html')
with open(index_path, 'r', encoding='utf-8') as f:
    idx_content = f.read()

# Make sure sarkari_order.js is loaded in index.html
if 'sarkari_order.js' not in idx_content:
    idx_content = idx_content.replace('<script src="home_data.js"></script>', '<script src="sarkari_order.js?v=20261024"></script>\n    <script src="home_data.js"></script>')

# Replace latestJobsContainer inner content
latest_match = re.search(r'(<div id="latestJobsContainer"[^>]*>)(.*?)(</div>\s*<noscript>)', idx_content, re.DOTALL)
if latest_match:
    idx_content = idx_content[:latest_match.start(2)] + "\n" + top_latest_jobs_str + "\n                    " + idx_content[latest_match.end(2):]
    print("[OK] Updated latestJobsContainer in index.html with live #1-#8 SarkariResult jobs")
else:
    print("[WARN] Could not find latestJobsContainer regex match in index.html")

# Replace admitCardsContainer inner content
admit_match = re.search(r'(<div id="admitCardsContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3\.5 mt-3 border-t)', idx_content, re.DOTALL)
if admit_match:
    idx_content = idx_content[:admit_match.start(2)] + "\n" + top_admits_html + "\n                            " + idx_content[admit_match.end(2):]
    print("[OK] Updated admitCardsContainer in index.html with live #1-#6 SarkariResult items")

# Replace resultsContainer inner content
result_match = re.search(r'(<div id="resultsContainer"[^>]*>)(.*?)(</div>\s*</div>\s*<div class="pt-3\.5 mt-3 border-t)', idx_content, re.DOTALL)
if result_match:
    idx_content = idx_content[:result_match.start(2)] + "\n" + top_results_html + "\n                            " + idx_content[result_match.end(2):]
    print("[OK] Updated resultsContainer in index.html with live #1-#6 SarkariResult items")

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(idx_content)

print("[SUCCESS] All live sequences synchronized 1-to-1 with SarkariResult!")
