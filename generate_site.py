"""
Static Site & Dedicated Pages Generator for Bharat Job Portal
White Minimalistic Design System
"""

import os
import json
import re

DATA_DIR = "data"
FRONTEND_DIR = "frontend"
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")

os.makedirs(POSTS_DIR, exist_ok=True)

# Load master index
with open(os.path.join(DATA_DIR, "master_index.json"), "r", encoding="utf-8") as f:
    master_index = json.load(f)

# Load stats
stats_file = os.path.join(DATA_DIR, "stats.json")
stats = {"total_jobs": len(master_index), "total_pdf_links": 854}
if os.path.exists(stats_file):
    try:
        with open(stats_file, "r", encoding="utf-8") as f:
            stats = json.load(f)
    except Exception:
        pass

print(f"Loaded {len(master_index)} posts.")

def clean_text(text):
    if not text:
        return ""
    s = str(text)
    # clean up unicode dashes
    s = s.replace("\u2010", "-").replace("\u2013", "-").replace("\u2014", "-")
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def get_status_badge(status):
    st = (status or "").lower()
    if "result" in st:
        return "bg-rose-50 text-rose-700 border-rose-200"
    elif "admit" in st:
        return "bg-amber-50 text-amber-700 border-amber-200"
    elif "answer" in st:
        return "bg-indigo-50 text-indigo-700 border-indigo-200"
    elif "apply" in st or "active" in st:
        return "bg-emerald-50 text-emerald-700 border-emerald-200"
    return "bg-neutral-100 text-neutral-700 border-neutral-200"

def parse_vacancy_rows(vacancies_raw):
    """Filter out metadata headers and return list of clean vacancy items."""
    clean_rows = []
    if not vacancies_raw:
        return clean_rows
        
    skip_keywords = [
        "name of post", "post date", "important dates", "short information",
        "application fee", "age limit", "how to fill", "interested candidate"
    ]
    
    for item in vacancies_raw:
        if isinstance(item, dict):
            p_name = item.get("post_name") or "Post"
            total = item.get("total") or item.get("total_seats") or "-"
            elig = item.get("eligibility") or "Refer Notification"
            clean_rows.append({"post_name": p_name, "total": total, "eligibility": elig})
        elif isinstance(item, list):
            if not item:
                continue
            first_col = str(item[0]).strip().lower()
            if any(k in first_col for k in skip_keywords):
                continue
            if len(item) >= 3:
                clean_rows.append({
                    "post_name": str(item[0]).strip(),
                    "total": str(item[1]).strip(),
                    "eligibility": str(item[2]).strip()
                })
            elif len(item) == 2:
                clean_rows.append({
                    "post_name": str(item[0]).strip(),
                    "total": "-",
                    "eligibility": str(item[1]).strip()
                })
    return clean_rows

def render_post_html(job, all_jobs):
    title = clean_text(job.get('title') or job.get('short_title') or 'Recruitment Notification')
    org = clean_text(job.get('organization') or 'Government of India')
    post_date = clean_text(job.get('post_date') or 'Recent')
    cat_id = job.get('category_id') or 'GOVT'
    cat_display = cat_id.upper()
    vacancies_count = clean_text(job.get('total_vacancies') or 'Multiple Posts')
    status = clean_text(job.get('status') or 'Official Notification')
    short_info = clean_text(job.get('short_info') or '')
    source_url = job.get('source_url', '')

    # Dates
    dates = job.get('important_dates', {})
    dates_html = ""
    if dates and isinstance(dates, dict):
        for k, v in dates.items():
            dates_html += f"""
            <div class="flex items-center justify-between py-2.5 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-semibold text-right">{clean_text(v)}</span>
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
                <span class="text-neutral-900 text-xs font-semibold text-right">{clean_text(v)}</span>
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
                <span class="text-neutral-900 text-xs font-semibold text-right">{clean_text(v)}</span>
            </div>
            """
    else:
        age_html = '<p class="text-neutral-400 text-xs py-2 italic">As per department notification</p>'

    # 0. Check custom structured subject_vacancies / vacancy_overview
    if job.get('subject_vacancies') and job.get('vacancy_overview'):
        overview = job['vacancy_overview']
        subjects = job['subject_vacancies']
        overview_rows = ""
        for o in overview:
            overview_rows += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-3.5 px-4 text-xs font-bold text-neutral-900 align-top">{o['post_name']}</td>
                <td class="py-3.5 px-4 text-xs font-black text-blue-700 whitespace-nowrap align-top text-center font-mono">{o['total']:,}</td>
                <td class="py-3.5 px-4 text-xs text-neutral-600 leading-relaxed align-top">{o.get('eligibility', 'Check Notification')}</td>
            </tr>
            """
        subj_rows = ""
        for s in subjects:
            wing_color = "text-rose-700" if s.get('wing') == 'Balika' else "text-blue-700"
            subj_rows += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-2.5 px-3 sm:px-4 text-xs font-bold text-neutral-900">{s.get('subject')}</td>
                <td class="py-2 px-3 text-xs font-semibold {wing_color}">{s.get('wing')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('ur', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('ews', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('obc', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('sc', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('st', '-')}</td>
                <td class="py-2 px-3 text-xs font-bold text-center font-mono {wing_color} bg-neutral-50/50">{s.get('total', 0):,}</td>
            </tr>
            """
        vac_table_html = f"""
        <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6">
            <table class="w-full text-left border-collapse min-w-[600px]">
                <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                    <tr>
                        <th class="py-3 px-4">Post Name</th>
                        <th class="py-3 px-4 text-center">Total Vacancies</th>
                        <th class="py-3 px-4">Eligibility &amp; Qualification Criteria</th>
                    </tr>
                </thead>
                <tbody>{overview_rows}</tbody>
            </table>
        </div>
        <div class="mt-6 mb-6">
            <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-neutral-900 mb-2">Subject-Wise &amp; Category-Wise Vacancy Breakdown</h3>
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs">
                <table class="w-full text-left border-collapse min-w-[680px]">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-2.5 px-3 sm:px-4">Subject Name</th>
                            <th class="py-2.5 px-3">Wing</th>
                            <th class="py-2.5 px-2.5 text-center">UR</th>
                            <th class="py-2.5 px-2.5 text-center">EWS</th>
                            <th class="py-2.5 px-2.5 text-center">OBC</th>
                            <th class="py-2.5 px-2.5 text-center">SC</th>
                            <th class="py-2.5 px-2.5 text-center">ST</th>
                            <th class="py-2.5 px-3 text-center font-bold text-neutral-900">Total</th>
                        </tr>
                    </thead>
                    <tbody>{subj_rows}</tbody>
                </table>
            </div>
        </div>
        """
    else:
        # Vacancy breakdown table
        clean_vacancies = parse_vacancy_rows(job.get('vacancies', []))
    if clean_vacancies:
        rows_str = ""
        for v in clean_vacancies:
            rows_str += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-3 px-4 text-xs font-semibold text-neutral-900 align-top">{clean_text(v['post_name'])}</td>
                <td class="py-3 px-4 text-xs font-bold text-neutral-800 whitespace-nowrap align-top">{clean_text(v['total'])}</td>
                <td class="py-3 px-4 text-xs text-neutral-600 leading-relaxed align-top">{clean_text(v['eligibility'])}</td>
            </tr>
            """
        vac_table_html = f"""
        <div class="overflow-x-auto border border-neutral-200 rounded-lg">
            <table class="w-full text-left border-collapse">
                <thead class="bg-neutral-50/80 border-b border-neutral-200 text-[11px] font-semibold text-neutral-500 uppercase tracking-wider">
                    <tr>
                        <th class="py-2.5 px-4">Post Name</th>
                        <th class="py-2.5 px-4">Total Vacancies</th>
                        <th class="py-2.5 px-4">Eligibility & Qualification</th>
                    </tr>
                </thead>
                <tbody>
                    {rows_str}
                </tbody>
            </table>
        </div>
        """
    else:
        vac_table_html = f"""
        <div class="p-5 bg-neutral-50 border border-neutral-200 rounded-lg text-center">
            <p class="text-xs font-semibold text-neutral-800">Total Advertised Posts: {vacancies_count}</p>
            <p class="text-neutral-400 text-[11px] mt-1">Detailed department & category eligibility details are provided in the official notification document.</p>
        </div>
        """

    # Links extraction
    imp_links = job.get('important_links', {})
    notif_pdf = None
    apply_url = None
    result_url = None
    answer_url = None
    admit_url = None
    portal_url = None

    if isinstance(imp_links, dict):
        for item in imp_links.get('download_notification', []):
            if item.get('url'):
                notif_pdf = item['url']
                break
        for item in imp_links.get('apply_online', []):
            if item.get('url'):
                apply_url = item['url']
                break
        for item in imp_links.get('download_result', []):
            u = item.get('url', '')
            if u and ('pdf' in u.lower() or item.get('is_pdf') or 'gov.in' in u or 'nic.in' in u):
                result_url = u
                break
        for item in imp_links.get('download_answer_key', []):
            if item.get('url'):
                answer_url = item['url']
                break
        for item in imp_links.get('download_admit_card', []):
            if item.get('url'):
                admit_url = item['url']
                break
        for item in imp_links.get('official_website', []):
            if item.get('url'):
                portal_url = item['url']
                break

    # Action Buttons Bar
    quick_actions = []
    if notif_pdf:
        quick_actions.append(f"""
        <a href="{notif_pdf}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-semibold text-white bg-neutral-900 hover:bg-neutral-800 transition-colors shadow-sm">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
            Notification PDF
        </a>
        """)
    if apply_url:
        quick_actions.append(f"""
        <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-semibold text-neutral-900 bg-white border border-neutral-300 hover:bg-neutral-50 transition-colors">
            <svg class="w-3.5 h-3.5 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
            Apply Online
        </a>
        """)
    if result_url:
        quick_actions.append(f"""
        <a href="{result_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-semibold text-rose-700 bg-rose-50 border border-rose-200 hover:bg-rose-100 transition-colors">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            Download Result
        </a>
        """)
    if answer_url:
        quick_actions.append(f"""
        <a href="{answer_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-semibold text-indigo-700 bg-indigo-50 border border-indigo-200 hover:bg-indigo-100 transition-colors">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 7a2 2 0 012 2m4 0a6 6 0 01-7.743 5.743L11 17H9v2H7v2H4a1 1 0 01-1-1v-2.586a1 1 0 01.293-.707l5.964-5.964A6 6 0 1121 9z"/></svg>
            Answer Key
        </a>
        """)
    if admit_url:
        quick_actions.append(f"""
        <a href="{admit_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-semibold text-amber-700 bg-amber-50 border border-amber-200 hover:bg-amber-100 transition-colors">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 5v2m0 4v2m0 4v2M5 5a2 2 0 00-2 2v3a2 2 0 110 4v3a2 2 0 002 2h14a2 2 0 002-2v-3a2 2 0 110-4V7a2 2 0 00-2-2H5z"/></svg>
            Admit Card
        </a>
        """)
    if portal_url:
        quick_actions.append(f"""
        <a href="{portal_url}" target="_blank" rel="noopener noreferrer" 
           class="inline-flex items-center gap-2 px-4 py-2 rounded-md text-xs font-medium text-neutral-600 bg-neutral-100 hover:bg-neutral-200 transition-colors">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"/></svg>
            Official Website
        </a>
        """)

    quick_actions_bar = "".join(quick_actions) if quick_actions else """
    <p class="text-xs text-neutral-400 italic">Direct links available in the verification section below.</p>
    """

    # All links list (Strictly Official Only - Zero Third-Party/Tools Links)
    links_rows = ""
    unwanted_keywords = [
        'sarkari', 'tools', 'tool', 'telegram', 't.me/', 'whatsapp', 
        'play.google', 'apple.com', 'signature resizer', 'age calculator', 
        'pdf compress', 'channel', 'download mobile app'
    ]
    if isinstance(imp_links, dict):
        for k, link_items in imp_links.items():
            k_name = k.replace('_', ' ').title()
            for it in link_items:
                u = it.get('url', '')
                lbl = it.get('label') or k_name
                txt = it.get('text') or 'Click Here'
                
                # Filter out any third party or tool links
                combined_str = f"{u} {lbl} {txt}".lower()
                if any(w in combined_str for w in unwanted_keywords):
                    continue
                if u.strip('/') in ['https://www.sarkariresult.com', 'http://www.sarkariresult.com']:
                    continue

                clean_lbl = clean_text(re.sub(r'Sarkari\s*Result', 'Official', lbl, flags=re.IGNORECASE))
                clean_lbl = clean_text(re.sub(r'SarkariResult\.Com', 'Official Portal', clean_lbl, flags=re.IGNORECASE))
                clean_txt = clean_text(re.sub(r'Sarkari\s*Result', 'Official', txt, flags=re.IGNORECASE))

                is_pdf = it.get('is_pdf') or 'pdf' in u.lower()
                badge_type = '<span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-neutral-100 text-neutral-600">PDF Document</span>' if is_pdf else '<span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700">Official Portal</span>'
                links_rows += f"""
                <tr class="border-b border-neutral-100 hover:bg-neutral-50/50">
                    <td class="py-2.5 px-4 text-xs font-medium text-neutral-800">{clean_lbl}</td>
                    <td class="py-2.5 px-4 text-xs">{badge_type}</td>
                    <td class="py-2.5 px-4 text-xs text-right">
                        <a href="{u}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1 text-xs font-semibold text-neutral-900 bg-neutral-100 hover:bg-neutral-200 px-2.5 py-1 rounded transition-colors">
                            <span>{clean_txt}</span>
                            <svg class="w-3 h-3 text-neutral-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                        </a>
                    </td>
                </tr>
                """

    # Related jobs in the same category
    same_cat = [p for p in all_jobs if p.get('category_id') == cat_id and (p.get('id') != job.get('id'))][:3]
    related_cards = ""
    for r in same_cat:
        r_title = clean_text(r.get('title') or r.get('short_title'))
        r_slug = r.get('slug') or r.get('id')
        r_vac = clean_text(r.get('total_vacancies') or 'Details Inside')
        related_cards += f"""
        <a href="{r_slug}.html" class="block p-4 rounded-lg border border-neutral-200 hover:border-neutral-400 bg-white hover:shadow-[0_2px_12px_rgba(0,0,0,0.04)] transition-all group">
            <span class="text-[10px] font-bold uppercase tracking-wider text-neutral-400 block mb-1">{(r.get('category_id') or 'GOVT').upper()}</span>
            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-neutral-600 line-clamp-2 leading-relaxed">{r_title}</h4>
            <p class="text-[11px] text-neutral-500 mt-2 font-medium">{r_vac}</p>
        </a>
        """

    full_html = f"""<!DOCTYPE html>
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
<body class="bg-white text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-neutral-900 selection:text-white">

    <!-- Minimalist Clean Top Header -->
    <header class="border-b border-neutral-200 bg-white/95 backdrop-blur sticky top-0 z-40">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 h-14 flex items-center justify-between">
            <a href="../index.html" class="flex items-center gap-2 group">
                <div class="w-7 h-7 rounded bg-neutral-900 text-white flex items-center justify-center font-bold text-xs tracking-tight">BJ</div>
                <span class="text-sm font-bold text-neutral-900 group-hover:text-neutral-600 transition-colors tracking-tight">Bharat Job</span>
            </a>
            <div class="flex items-center gap-2">
                <a href="../index.html" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded hover:bg-neutral-100 transition-colors flex items-center gap-1.5">
                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"/></svg>
                    All Notifications
                </a>
                <button onclick="window.print()" class="no-print text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-2.5 py-1.5 rounded border border-neutral-200 hover:bg-neutral-50 transition-colors">
                    Print
                </button>
            </div>
        </div>
    </header>

    <!-- Main Content Area -->
    <main class="flex-1 max-w-4xl mx-auto px-4 sm:px-6 py-6 w-full">
        
        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-1.5 text-xs text-neutral-400 mb-5 font-medium">
            <a href="../index.html" class="hover:text-neutral-900 transition-colors">Home</a>
            <span>/</span>
            <span class="text-neutral-700 font-semibold">{cat_display}</span>
            <span>/</span>
            <span class="text-neutral-400 truncate max-w-xs">{title}</span>
        </nav>

        <!-- Post Title Header -->
        <div class="border-b border-neutral-200 pb-5 mb-6">
            <div class="flex flex-wrap items-center gap-2 mb-2.5">
                <span class="text-[11px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-neutral-900 text-white">{cat_display}</span>
                <span class="text-[11px] font-semibold px-2 py-0.5 rounded border {get_status_badge(status)}">{status}</span>
                <span class="text-xs text-neutral-400 ml-auto">{post_date}</span>
            </div>
            
            <h1 class="text-xl sm:text-2xl font-bold text-neutral-900 tracking-tight leading-snug mb-2">
                {title}
            </h1>
            
            <div class="flex items-center gap-2 text-xs text-neutral-600">
                <span class="font-medium">{org}</span>
                <span class="text-neutral-300">•</span>
                <span class="font-semibold text-neutral-900">Total Posts: {vacancies_count}</span>
            </div>

            <!-- Action Buttons -->
            <div class="flex flex-wrap items-center gap-2.5 mt-5 pt-4 border-t border-neutral-100">
                {quick_actions_bar}
            </div>
        </div>

        {f'''<!-- Short Overview -->
        <div class="p-3.5 bg-neutral-50 border border-neutral-200 rounded-lg text-xs text-neutral-700 leading-relaxed mb-6">
            <span class="font-bold text-neutral-900">Overview:</span> {short_info}
        </div>''' if short_info else ''}

        <!-- 3 Info Boxes Grid -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
            <!-- Dates -->
            <div class="p-4 rounded-lg border border-neutral-200 bg-white">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 pb-2.5 mb-2.5 border-b border-neutral-100 flex items-center gap-1.5">
                    <svg class="w-3.5 h-3.5 text-neutral-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    Important Dates
                </h3>
                <div>{dates_html}</div>
            </div>

            <!-- Fees -->
            <div class="p-4 rounded-lg border border-neutral-200 bg-white">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 pb-2.5 mb-2.5 border-b border-neutral-100 flex items-center gap-1.5">
                    <svg class="w-3.5 h-3.5 text-neutral-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
                    Application Fees
                </h3>
                <div>{fees_html}</div>
            </div>

            <!-- Age -->
            <div class="p-4 rounded-lg border border-neutral-200 bg-white">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 pb-2.5 mb-2.5 border-b border-neutral-100 flex items-center gap-1.5">
                    <svg class="w-3.5 h-3.5 text-neutral-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                    Age Limits
                </h3>
                <div>{age_html}</div>
            </div>
        </div>

        <!-- Vacancy Details Table Section -->
        <section class="mb-8">
            <div class="flex items-center justify-between mb-3">
                <h2 class="text-sm font-bold text-neutral-900 uppercase tracking-wide">Vacancy Details & Eligibility</h2>
                <span class="text-xs text-neutral-500 font-medium">{vacancies_count}</span>
            </div>
            {vac_table_html}
        </section>

        <!-- Official Links Table -->
        <section class="mb-10">
            <h2 class="text-sm font-bold text-neutral-900 uppercase tracking-wide mb-3">Official Verification & Download Links</h2>
            <div class="overflow-x-auto border border-neutral-200 rounded-lg">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-semibold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-2.5 px-4">Link Description</th>
                            <th class="py-2.5 px-4">Format</th>
                            <th class="py-2.5 px-4 text-right">Access</th>
                        </tr>
                    </thead>
                    <tbody>
                        {links_rows if links_rows else '<tr><td colspan="3" class="p-4 text-xs text-neutral-400 text-center">Refer to official website</td></tr>'}
                    </tbody>
                </table>
            </div>
        </section>

        {f'''<!-- Related Notifications -->
        <section class="border-t border-neutral-200 pt-6 mb-8">
            <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 mb-3">Related {cat_display} Notifications</h3>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
                {related_cards}
            </div>
        </section>''' if related_cards else ''}

    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-neutral-50 py-6 mt-auto">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-neutral-500">
            <div>
                <strong class="font-semibold text-neutral-700">Bharat Job Portal</strong> — Minimalist, direct access to verified Indian government recruitment data.
            </div>
            <div class="flex items-center gap-3">
                <a href="../index.html" class="hover:text-neutral-900 transition-colors">Home</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-neutral-900 transition-colors">GitHub</a>
            </div>
        </div>
    </footer>

</body>
</html>
"""
    return full_html

count = 0
for job in master_index:
    slug = job.get('slug') or job.get('id')
    if not slug:
        continue
    file_path = os.path.join(POSTS_DIR, f"{slug}.html")
    html_content = render_post_html(job, master_index)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    count += 1

print(f"Generated {count} dedicated individual post pages in '{POSTS_DIR}'.")
