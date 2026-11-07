import requests
from bs4 import BeautifulSoup
import re
import json
import os
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
POSTS_DIR = os.path.join(BASE_DIR, "frontend", "posts")
os.makedirs(POSTS_DIR, exist_ok=True)

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}

def ensure_post_page(slug, title, category, status):
    post_file = os.path.join(POSTS_DIR, f"{slug}.html")
    if os.path.exists(post_file):
        return
    org = "State & Central Public Service Examination Commission"
    official_portal = "https://upsssc.gov.in"
    if "upsssc" in slug:
        org = "Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)"
        official_portal = "https://upsssc.gov.in"
    elif "ssc" in slug:
        org = "Staff Selection Commission (SSC)"
        official_portal = "https://ssc.gov.in"
    elif "rrb" in slug or "railway" in slug:
        org = "Railway Recruitment Board (RRB)"
        official_portal = "https://rrbapply.gov.in"
    elif "bpsc" in slug:
        org = "Bihar Public Service Commission (BPSC)"
        official_portal = "https://bpsc.bih.nic.in"
    elif "rpsc" in slug:
        org = "Rajasthan Public Service Commission (RPSC)"
        official_portal = "https://rpsc.rajasthan.gov.in"
    elif "mpesb" in slug:
        org = "Madhya Pradesh Employees Selection Board (MPESB)"
        official_portal = "https://esb.mp.gov.in"

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} &mdash; RozgarOne</title>
    <meta name="description" content="{title}: Download official master question paper, candidate response sheet, answer key PDF and file online objections at RozgarOne.">
    <link rel="canonical" href="https://rozgarone.online/posts/{slug}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta property="og:title" content="{title} &mdash; RozgarOne">
    <meta property="og:description" content="{title}: Download official answer key and objection details.">
    <meta property="og:url" content="https://rozgarone.online/posts/{slug}">
    <meta property="og:site_name" content="RozgarOne">
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}</style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col">
    <header class="border-b border-neutral-200 bg-white sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <a href="../index.html" class="flex items-center gap-2" title="RozgarOne">
                <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs">
                <span class="text-base sm:text-lg font-black tracking-tight text-slate-900 leading-none">Rozgar<span class="text-blue-600">One</span></span>
            </a>
            <div class="flex items-center gap-2">
                <a href="../answer-key.html" class="px-3 py-1.5 rounded-xl bg-blue-50 text-blue-700 hover:bg-blue-100 text-xs font-bold transition-all border border-blue-200">
                    &larr; All Answer Keys
                </a>
            </div>
        </div>
    </header>
    <main class="max-w-4xl mx-auto px-4 sm:px-6 py-8 flex-1 w-full">
        <div class="bg-white border border-neutral-200 rounded-3xl p-6 sm:p-8 shadow-xs mb-6">
            <div class="flex flex-wrap items-center gap-2 mb-3">
                <span class="bg-blue-600 text-white font-black px-2.5 py-0.5 rounded-lg text-xs uppercase tracking-wider">{category}</span>
                <span class="bg-emerald-100 text-emerald-800 font-extrabold px-2.5 py-0.5 rounded-lg text-xs">{status}</span>
            </div>
            <h1 class="text-xl sm:text-2xl md:text-3xl font-black text-slate-900 leading-tight mb-3">{title}</h1>
            <p class="text-xs sm:text-sm text-slate-500 font-medium">Conducted by: <strong class="text-slate-800">{org}</strong> &bull; Verified RozgarOne Desk</p>
        </div>
        <div class="bg-white border border-neutral-200 rounded-3xl p-6 sm:p-8 shadow-xs mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 mb-4 flex items-center gap-2">⚡ Official Direct Examination Links</h2>
            <div class="divide-y divide-slate-100 border border-slate-200 rounded-2xl overflow-hidden">
                <div class="p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-slate-50/50">
                    <div>
                        <div class="text-xs sm:text-sm font-black text-slate-900">Download Official Answer Key / Master Key</div>
                        <div class="text-[11px] text-slate-500">Check question-wise provisional / final answers</div>
                    </div>
                    <a href="{official_portal}" target="_blank" rel="noopener noreferrer" class="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-extrabold text-xs transition-all shadow-xs shrink-0 text-center">Open Official Portal &rarr;</a>
                </div>
                <div class="p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                    <div>
                        <div class="text-xs sm:text-sm font-black text-slate-900">Candidate Online Objection Submission</div>
                        <div class="text-[11px] text-slate-500">Submit question representation with official documentary proofs</div>
                    </div>
                    <a href="{official_portal}" target="_blank" rel="noopener noreferrer" class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-extrabold text-xs transition-all shadow-xs shrink-0 text-center">Submit Objection &rarr;</a>
                </div>
            </div>
        </div>
    </main>
    <footer class="bg-white border-t border-neutral-200 py-6 text-xs text-center text-slate-500">
        <p>&copy; 2026 RozgarOne &bull; Free Official Public Employment Portal</p>
    </footer>
</body>
</html>"""
    with open(post_file, "w", encoding="utf-8") as pf:
        pf.write(page_html)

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
        if not any(k in title_lower for k in ['answer key', 'key', 'response sheet', 'objection', 'paper with answer']):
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
        elif any(k in title_lower for k in ['upsc', 'nda', 'cds', 'civil services']):
            cat = "UPSC"
        elif any(k in title_lower for k in ['police', 'constable', 'si', 'daroga']):
            cat = "Police / Defence"
        elif any(k in title_lower for k in ['tet', 'ctet', 'teacher', 'bpsc tre']):
            cat = "Teaching"

        # Extract clean slug from href
        m = re.search(r'sarkariresult\.com(?:\.cm)?/([^/]+)/?', href)
        if m and m.group(1) != "answer-key" and len(m.group(1)) > 3:
            slug = m.group(1)
        else:
            slug = re.sub(r'[^a-zA-Z0-9]+', '-', title_lower).strip('-')[:80]

        status = "Active & Live"
        if "final" in title_lower:
            status = "Final Answer Key"
        elif "provisional" in title_lower or "objection" in title_lower:
            status = "Objection Window Open"

        # Ensure post page exists on RozgarOne
        ensure_post_page(slug, title, cat, status)

        answer_keys.append({
            'title': title,
            'category': cat,
            'url': f"posts/{slug}.html",
            'slug': slug,
            'status': status,
            'date': datetime.now().strftime("%B %Y"),
            'is_live': True
        })

        if len(answer_keys) >= 40:
            break

    print(f"[OK] Successfully parsed {len(answer_keys)} live answer keys.")

    payload = {
        'updated_at': datetime.now().strftime("%d %B %Y, %H:%M IST"),
        'total': len(answer_keys),
        'keys': answer_keys
    }

    data_file = os.path.join(BASE_DIR, "frontend", "answer_keys_data.js")
    with open(data_file, 'w', encoding='utf-8') as f:
        f.write("window.ROZGAR_ANSWER_KEYS = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n")

if __name__ == "__main__":
    scrape_answer_keys()
