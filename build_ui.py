"""
UI Generator matching user's reference design
Generates:
1. frontend/index.html (Pixel-perfect replica of user's screenshot with all real data)
2. frontend/trending.html
3. frontend/closing-soon.html
4. frontend/posts/<slug>.html (All 4,400+ posts styled in the exact same modern aesthetic)
"""

import os
import json
import re
from scraper.parser import is_invalid_vacancy

DATA_DIR = "data"
FRONTEND_DIR = "frontend"
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")

os.makedirs(POSTS_DIR, exist_ok=True)

with open(os.path.join(DATA_DIR, "master_index.json"), "r", encoding="utf-8") as f:
    master = json.load(f)

print(f"Loaded {len(master)} posts from master_index.")

def clean_text(s):
    if not s:
        return ""
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', 'Official Portal', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def get_logo_for_cat(cat_id, title=""):
    c = (cat_id or "").lower()
    t = (title or "").lower()
    if "ssc" in c or "ssc" in t:
        return "assets/logo-ssc.png", "bg-rose-50 text-rose-700"
    elif "bank" in c or "ibps" in t or "sbi" in t or "pnb" in t:
        return "assets/logo-ibps.png", "bg-blue-50 text-blue-700"
    elif "railway" in c or "rrb" in t:
        return "assets/logo-railway.png", "bg-amber-50 text-amber-700"
    elif "upsc" in c or "upsc" in t:
        return "assets/logo-upsc.png", "bg-purple-50 text-purple-700"
    elif "defence" in c or "navy" in t or "airforce" in t or "army" in t:
        return "assets/logo-upsc.png", "bg-emerald-50 text-emerald-700"
    return "assets/logo-ssc.png", "bg-slate-50 text-slate-700"

# Filter top categories for home sections
latest_jobs = [p for p in master if p.get('category_id') in ['latest_jobs', 'ssc', 'upsc', 'railways', 'banking', 'defence']][:12]
admit_cards = [p for p in master if p.get('category_id') == 'admit_cards' or 'admit' in (p.get('status') or '').lower()][:6]
results_list = [p for p in master if p.get('category_id') == 'results' or 'result' in (p.get('status') or '').lower()][:6]
trending_list = [p for p in master if p.get('is_trending')][:10]
closing_list = [p for p in master if p.get('is_closing') or 'last date' in (p.get('title') or '').lower()][:6]

print(f"Top counts: Latest={len(latest_jobs)}, Admit={len(admit_cards)}, Results={len(results_list)}, Trending={len(trending_list)}, Closing={len(closing_list)}")

# 1. Render Dedicated Post Page HTML
def render_post_html(job):
    slug = job.get('slug') or job.get('id')
    title = clean_text(job.get('title') or job.get('short_title') or 'Recruitment Notification')
    org = clean_text(job.get('organization') or 'Government of India')
    cat = clean_text((job.get('category_id') or 'GOVT').upper())
    post_date = clean_text(job.get('post_date') or 'Recent')
    vac = clean_text(job.get('total_vacancies') or 'Multiple Posts')
    status = clean_text(job.get('status') or 'Active')
    short_info = clean_text(job.get('short_info') or '')
    logo_src, badge_bg = get_logo_for_cat(job.get('category_id'), job.get('title'))

    # Extract Links
    imp_links = job.get('important_links', {})
    apply_url = None
    notif_pdf = None
    result_url = None
    answer_url = None
    admit_url = None
    portal_url = None

    if isinstance(imp_links, dict):
        for item in imp_links.get('apply_online', []):
            if item.get('url'): apply_url = item['url']; break
        for item in imp_links.get('download_notification', []):
            if item.get('url'): notif_pdf = item['url']; break
        for item in imp_links.get('download_result', []):
            if item.get('url'): result_url = item['url']; break
        for item in imp_links.get('download_answer_key', []):
            if item.get('url'): answer_url = item['url']; break
        for item in imp_links.get('download_admit_card', []):
            if item.get('url'): admit_url = item['url']; break
        for item in imp_links.get('official_website', []):
            if item.get('url'): portal_url = item['url']; break

    # Primary Action Buttons
    action_btns = []
    if apply_url:
        action_btns.append(f"""
        <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-emerald-600 hover:bg-emerald-700 shadow-sm transition-all hover:scale-[1.02]">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
            Apply Online Now
        </a>
        """)
    if notif_pdf:
        action_btns.append(f"""
        <a href="{notif_pdf}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-white border border-neutral-300 hover:bg-neutral-50 shadow-sm transition-all">
            <svg class="w-4 h-4 text-rose-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
            Official Notification PDF
        </a>
        """)
    if result_url:
        action_btns.append(f"""
        <a href="{result_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-blue-600 hover:bg-blue-700 shadow-sm transition-all">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            Check Result / Merit List
        </a>
        """)

    # Important Dates
    dates = job.get('important_dates', {})
    dates_html = ""
    if dates and isinstance(dates, dict):
        for k, v in dates.items():
            dates_html += f"""
            <div class="flex items-center justify-between py-2.5 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
            </div>
            """
    else:
        dates_html = '<p class="text-neutral-400 text-xs py-2 italic">Refer to notification document</p>'

    # Fees
    fees = job.get('application_fee', {})
    fees_html = ""
    if fees and isinstance(fees, dict):
        for k, v in fees.items():
            fees_html += f"""
            <div class="flex items-center justify-between py-2.5 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
            </div>
            """
    else:
        fees_html = '<p class="text-neutral-400 text-xs py-2 italic">As per recruitment rules</p>'

    # Age limit
    age = job.get('age_limit', {})
    age_html = ""
    if age and isinstance(age, dict):
        for k, v in age.items():
            age_html += f"""
            <div class="flex items-center justify-between py-2.5 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
            </div>
            """
    else:
        age_html = '<p class="text-neutral-400 text-xs py-2 italic">As per department notification</p>'

    # Vacancy Table
    vacancies_raw = job.get('vacancies', [])
    vac_table_html = ""
    clean_vacancies = []
    skip_keywords = ["name of post", "post date", "important dates", "short information", "application fee", "age limit"]
    for item in vacancies_raw:
        if isinstance(item, dict):
            p = item.get("post_name") or "Post"
            s = item.get("total") or item.get("total_seats") or "-"
            e = item.get("eligibility") or "Refer Notification"
            if not is_invalid_vacancy(p, s, e):
                clean_vacancies.append({"post": p, "seats": s, "elig": e})
        elif isinstance(item, list) and len(item) >= 2:
            first = str(item[0]).strip().lower()
            if any(k in first for k in skip_keywords): continue
            p = str(item[0]).strip()
            s = str(item[1]).strip() if len(item) >= 3 else "-"
            e = str(item[2]).strip() if len(item) >= 3 else str(item[1]).strip()
            if not is_invalid_vacancy(p, s, e):
                clean_vacancies.append({
                    "post": p,
                    "seats": s,
                    "elig": e
                })

    if clean_vacancies:
        rows_str = ""
        for v in clean_vacancies:
            e_raw = str(v.get('elig', '')).strip()
            is_empty_e = not e_raw or set(e_raw).issubset({'-', '—', '–', '.', ' ', ',', '_'}) or e_raw.lower() in ['n/a', 'na', 'none', 'null', 'refer notification']
            e_val = "Refer to Official Notification for Detailed Branch/Category Eligibility Criteria" if is_empty_e else clean_text(e_raw).replace('\n', '<br>')
            rows_str += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-3 px-4 text-xs font-semibold text-neutral-900 align-top">{clean_text(v['post'])}</td>
                <td class="py-3 px-4 text-xs font-bold text-neutral-800 whitespace-nowrap align-top">{clean_text(v['seats'])}</td>
                <td class="py-3 px-4 text-xs text-neutral-600 leading-relaxed align-top">{e_val}</td>
            </tr>
            """
        vac_table_html = f"""
        <div class="overflow-x-auto border border-neutral-200 rounded-xl bg-white">
            <table class="w-full text-left border-collapse">
                <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                    <tr>
                        <th class="py-3 px-4">Post Name</th>
                        <th class="py-3 px-4">Total Vacancies</th>
                        <th class="py-3 px-4">Eligibility & Qualification</th>
                    </tr>
                </thead>
                <tbody>{rows_str}</tbody>
            </table>
        </div>
        """
    else:
        vac_table_html = f"""
        <div class="p-6 bg-white border border-neutral-200 rounded-xl text-center">
            <p class="text-sm font-bold text-neutral-800">Total Advertised Posts: {vac}</p>
            <p class="text-neutral-400 text-xs mt-1">Detailed department & category eligibility details are provided in the official notification document.</p>
        </div>
        """

    # Links table
    links_rows = ""
    unwanted = ['sarkari', 'tools', 'tool', 'telegram', 't.me/', 'whatsapp', 'play.google', 'apple.com', 'signature resizer', 'age calculator', 'pdf compress']
    if isinstance(imp_links, dict):
        for k, items in imp_links.items():
            for it in items:
                u = it.get('url', '')
                lbl = it.get('label') or k.replace('_', ' ').title()
                txt = it.get('text') or 'Click Here'
                comb = f"{u} {lbl} {txt}".lower()
                if any(w in comb for w in unwanted): continue
                is_pdf = it.get('is_pdf') or 'pdf' in u.lower()
                badge = '<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-neutral-100 text-neutral-600">PDF</span>' if is_pdf else '<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-emerald-50 text-emerald-700">Official Portal</span>'
                links_rows += f"""
                <tr class="border-b border-neutral-100 hover:bg-neutral-50/50">
                    <td class="py-3 px-4 text-xs font-semibold text-neutral-800">{clean_text(lbl)}</td>
                    <td class="py-3 px-4 text-xs">{badge}</td>
                    <td class="py-3 px-4 text-xs text-right">
                        <a href="{u}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1 text-xs font-bold text-blue-600 hover:text-blue-800 bg-blue-50 hover:bg-blue-100 px-3 py-1.5 rounded-lg transition-colors">
                            <span>{clean_text(txt)}</span>
                            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                        </a>
                    </td>
                </tr>
                """

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} &mdash; Bharat Job</title>
    <meta name="description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}
        @media print {{
            header, footer, .no-print {{ display: none !important; }}
            body {{ background: white; color: black; }}
        }}
    </style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Header (Matching screenshot style) -->
    <header class="border-b border-neutral-200 bg-white sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="../index.html" class="w-9 h-9 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-base shadow-sm">
                    <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M12 3L2 9v2h20V9L12 3zm0 3.84L16.27 9H7.73L12 6.84zM4 13h3v6H4v-6zm6 0h4v6h-4v-6zm7 0h3v6h-3v-6zM2 20v2h20v-2H2z"/></svg>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs font-semibold">
                    <a href="../index.html" class="bg-blue-600 text-white rounded-lg px-3.5 py-2 flex items-center gap-1.5 shadow-sm">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>
                        Jobs
                    </a>
                    <a href="../index.html#newspaperSection" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                    <a href="../index.html?cat=admit_cards" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Admit Card</a>
                    <a href="../index.html?cat=results" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Results</a>
                    <a href="../trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Trending</a>
                    <a href="../closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Closing Soon</a>
                </nav>
            </div>
            
            <div class="flex items-center gap-3">
                <a href="../index.html" class="text-xs font-bold text-neutral-700 bg-neutral-100 hover:bg-neutral-200 px-3 py-1.5 rounded-lg transition-colors flex items-center gap-1.5">
                    &larr; Back to Portal
                </a>
                <button onclick="window.print()" class="no-print text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-2.5 py-1.5 rounded-lg border border-neutral-200 bg-white hover:bg-neutral-50 transition-colors">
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
            <span class="text-blue-600 font-bold">{cat}</span>
            <span>/</span>
            <span class="text-neutral-600 truncate max-w-md">{title}</span>
        </nav>

        <!-- Post Hero Banner Card -->
        <div class="bg-white border border-neutral-200 rounded-2xl p-6 sm:p-8 mb-6 shadow-sm">
            <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-6 pb-6 border-b border-neutral-100">
                <div class="flex items-start gap-4">
                    <img src="../{logo_src}" alt="Emblem" class="w-14 h-14 object-contain rounded-xl p-1 bg-neutral-50 border border-neutral-200 shrink-0">
                    <div>
                        <div class="flex flex-wrap items-center gap-2 mb-2">
                            <span class="text-[11px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white">{cat}</span>
                            <span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">{status}</span>
                            <span class="text-xs text-neutral-400 font-medium ml-2">{post_date}</span>
                        </div>
                        <h1 class="text-xl sm:text-2xl font-extrabold text-neutral-900 tracking-tight leading-snug">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1 flex items-center gap-2">
                            <span>{org}</span>
                            <span class="text-neutral-300">&bull;</span>
                            <span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Total Posts: {vac}</span>
                        </p>
                    </div>
                </div>
            </div>

            <!-- Action Buttons Bar -->
            <div class="flex flex-wrap items-center gap-3 pt-6">
                {''.join(action_btns) if action_btns else '<p class="text-xs text-neutral-400 italic">Direct links available below</p>'}
            </div>
        </div>

        {f'''<!-- Short Info Alert -->
        <div class="p-4 bg-blue-50/60 border border-blue-200 rounded-2xl text-xs sm:text-sm text-neutral-800 leading-relaxed mb-6">
            <strong class="font-bold text-blue-900">Brief Overview:</strong> {short_info}
        </div>''' if short_info else ''}

        <!-- 3 Info Boxes Grid (Dates, Fees, Age) -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 mb-8">
            <!-- Important Dates -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-sm">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Important Dates</h3>
                </div>
                <div>{dates_html}</div>
            </div>

            <!-- Application Fees -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-sm">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Application Fees</h3>
                </div>
                <div>{fees_html}</div>
            </div>

            <!-- Age Limits -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-sm">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Age Limits</h3>
                </div>
                <div>{age_html}</div>
            </div>
        </div>

        <!-- Vacancy Breakdown Section -->
        <section class="mb-8">
            <div class="flex items-center justify-between mb-3.5">
                <h2 class="text-sm font-extrabold uppercase tracking-wide text-neutral-900 flex items-center gap-2">
                    <span class="w-2 h-4 rounded bg-blue-600"></span>
                    Vacancy Breakdown &amp; Educational Qualification
                </h2>
                <span class="text-xs font-bold text-neutral-600 bg-neutral-100 px-3 py-1 rounded-lg">{vac}</span>
            </div>
            {vac_table_html}
        </section>

        <!-- Official Links Table -->
        <section class="mb-10">
            <h2 class="text-sm font-extrabold uppercase tracking-wide text-neutral-900 mb-3.5 flex items-center gap-2">
                <span class="w-2 h-4 rounded bg-emerald-600"></span>
                Official Verification Links &amp; PDF Downloads
            </h2>
            <div class="overflow-x-auto border border-neutral-200 rounded-xl bg-white shadow-sm">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Link Description</th>
                            <th class="py-3 px-4">Format</th>
                            <th class="py-3 px-4 text-right">Access Link</th>
                        </tr>
                    </thead>
                    <tbody>
                        {links_rows if links_rows else '<tr><td colspan="3" class="p-4 text-xs text-neutral-400 text-center">Refer to official website</td></tr>'}
                    </tbody>
                </table>
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-white py-8 mt-auto">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500">
            <div>
                <strong class="font-bold text-neutral-800">Bharat Job Portal</strong> &mdash; Modern, verified open-access Indian government recruitment engine.
            </div>
            <div class="flex items-center gap-4">
                <a href="../index.html" class="hover:text-blue-600 font-medium">Home</a>
                <a href="../trending.html" class="hover:text-blue-600 font-medium">Trending</a>
                <a href="../closing-soon.html" class="hover:text-blue-600 font-medium">Closing Soon</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-blue-600 font-medium">GitHub Repository</a>
            </div>
        </div>
    </footer>

</body>
</html>
"""
    return page_html

# Generate HTML for all posts
p_count = 0
for p in master:
    slug = p.get('slug') or p.get('id')
    if not slug: continue
    html_str = render_post_html(p)
    with open(os.path.join(POSTS_DIR, f"{slug}.html"), "w", encoding="utf-8") as f:
        f.write(html_str)
    p_count += 1

print(f"[OK] Generated {p_count} dedicated post pages in '{POSTS_DIR}'.")

# Generate matching trending.html and closing-soon.html
def make_matching_list_page(page_title, subtitle, flag_name, out_filename):
    items = [p for p in master if p.get(flag_name) or (flag_name == 'is_closing' and 'last date' in (p.get('title') or '').lower())]
    
    cards_html = ""
    for j in items[:48]:
        slug = j.get('slug') or j.get('id')
        title = clean_text(j.get('title') or j.get('short_title'))
        org = clean_text(j.get('organization') or 'Government of India')
        cat = clean_text((j.get('category_id') or 'GOVT').upper())
        vac = clean_text(j.get('total_vacancies') or 'Multiple Posts')
        date = clean_text(j.get('post_date') or 'Recent')
        logo, _ = get_logo_for_cat(j.get('category_id'), j.get('title'))

        cards_html += f"""
        <div class="bg-white border border-neutral-200/90 hover:border-blue-400 rounded-2xl p-5 flex flex-col justify-between transition-all hover:shadow-sm group">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white">{cat}</span>
                    <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-rose-50 text-rose-700 border border-rose-200">Ending Soon</span>
                </div>
                <div class="flex items-start gap-3 mb-3">
                    <img src="{logo}" alt="Emblem" class="w-10 h-10 object-contain rounded-lg p-1 border border-neutral-200 bg-neutral-50 shrink-0">
                    <h3 class="text-sm font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                        <a href="posts/{slug}.html">{title}</a>
                    </h3>
                </div>
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 mb-3">
                    <span class="truncate max-w-[180px]">{org}</span>
                    <span class="text-neutral-300">&bull;</span>
                    <span class="text-[11px] font-mono text-neutral-400">{date}</span>
                </div>
            </div>
            <div class="pt-4 border-t border-neutral-100 flex items-center justify-between gap-2">
                <span class="text-[11px] font-bold text-neutral-800 bg-neutral-50 border border-neutral-200 px-2.5 py-1 rounded-lg truncate max-w-[130px]">{vac}</span>
                <a href="posts/{slug}.html" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                    Apply Now
                </a>
            </div>
        </div>
        """

    full_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title} &mdash; Bharat Job</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}</style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col">

    <header class="bg-white border-b border-neutral-200 sticky top-0 z-50">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="index.html" class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-lg shadow-sm">
                    <svg class="w-6 h-6" fill="currentColor" viewBox="0 0 24 24"><path d="M12 3L2 9v2h20V9L12 3zm0 3.84L16.27 9H7.73L12 6.84zM4 13h3v6H4v-6zm6 0h4v6h-4v-6zm7 0h3v6h-3v-6zM2 20v2h20v-2H2z"/></svg>
                </a>
                <nav class="flex items-center gap-2 text-xs sm:text-sm font-semibold">
                    <a href="index.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Jobs</a>
                    <a href="index.html#newspaperSection" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                    <a href="trending.html" class="{'bg-blue-600 text-white rounded-lg px-3 py-1.5' if 'Trending' in page_title else 'text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg'}">Trending</a>
                    <a href="closing-soon.html" class="{'bg-blue-600 text-white rounded-lg px-3 py-1.5' if 'Closing' in page_title else 'text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg'}">Closing Soon</a>
                </nav>
            </div>
            <a href="index.html" class="text-xs font-bold text-neutral-700 bg-neutral-100 hover:bg-neutral-200 px-3 py-1.5 rounded-lg transition-colors">&larr; Back to Portal</a>
        </div>
    </header>

    <main class="max-w-[1400px] mx-auto px-4 sm:px-6 py-8 w-full flex-1">
        <div class="mb-6">
            <h1 class="text-2xl sm:text-3xl font-black text-neutral-900 tracking-tight">{page_title}</h1>
            <p class="text-neutral-500 text-xs sm:text-sm mt-1">{subtitle}</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {cards_html}
        </div>
    </main>

    <footer class="border-t border-neutral-200 bg-white py-6 mt-auto">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 flex items-center justify-between text-xs text-neutral-500">
            <div><strong class="font-bold text-neutral-800">Bharat Job Portal</strong> &mdash; Modern, verified government data.</div>
            <a href="index.html" class="hover:text-blue-600 font-medium">Home</a>
        </div>
    </footer>

</body>
</html>
"""
    with open(os.path.join(FRONTEND_DIR, out_filename), "w", encoding="utf-8") as f:
        f.write(full_page)
    print(f"[OK] {out_filename} generated.")

make_matching_list_page("🔥 Trending Notifications", "High priority national recruitments and popular announcements", "is_trending", "trending.html")
make_matching_list_page("⏰ Closing Soon &bull; Last Date Alert", "All recruitment notices and admissions ending soon", "is_closing", "closing-soon.html")
