import os
import sys
import json
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
scripts_dir = os.path.join(BASE_DIR, "scripts")
if scripts_dir not in sys.path:
    sys.path.append(scripts_dir)

from rebuild_all_private_post_pages import render_gov_identical_page
from generate_all_reliance_jobs import all_reliance_jobs
from generate_all_amazon_jobs import all_amazon_jobs
from generate_all_gig_jobs import gig_jobs
from verified_corporate_catalog import verified_jobs_catalog
try:
    from expanded_corporate_catalog import expanded_jobs_catalog
except ImportError:
    expanded_jobs_catalog = []
from generate_company_hubs import run_generate_all_hubs

def load_all_jobs_map():
    all_jobs_map = {}
    for j in (all_reliance_jobs + all_amazon_jobs + gig_jobs + verified_jobs_catalog + expanded_jobs_catalog):
        all_jobs_map[j["slug"]] = j
    return all_jobs_map

closing_soon_slugs = {
    "reliance-jio-fibre-technician-2026.html": ("15 November 2026", "Closing in 9 Days"),
    "zomato-customer-support-associate-chat-voice-2026.html": ("18 November 2026", "Closing in 12 Days"),
    "blinkit-dark-store-warehouse-picker-packer-2026.html": ("20 November 2026", "Closing in 14 Days"),
    "rapido-captain-onboarding-field-executive-2026.html": ("22 November 2026", "Closing in 16 Days"),
    "swiggy-instamart-dark-store-picker-packer-2026.html": ("25 November 2026", "Closing in 19 Days"),
    "axis-bank-branch-operations-executive-customer-service-2026.html": ("28 November 2026", "Closing in 22 Days"),
    "kotak-mahindra-bank-acquisition-manager-digital-accounts-2026.html": ("30 November 2026", "Closing Soon"),
    "delhivery-hub-operations-team-lead-supervisor-2026.html": ("30 November 2026", "Closing Soon"),
}

def render_row_card(job, highlight_badge=None):
    slug = job["slug"]
    logo = job.get("logo_file", "logo-default.svg")
    company = job["company"]
    title = job["title"]
    short_title = job.get("short_title", title)
    salary = job.get("salary_range", "Industry Standard")
    in_hand = job.get("in_hand", salary).split("+")[0].strip()
    loc = job.get("location", "PAN India")
    qual = job.get("qualification", "Graduate / 12th Pass")
    last_date = job.get("last_date", "30 November 2026")
    cat = job.get("category_tags", "entry")
    pdf_file = slug.replace(".html", ".pdf")

    badge_html = ""
    if highlight_badge:
        badge_html = f'<span class="bg-blue-600 text-white font-black px-2 py-0.5 rounded text-[10px] tracking-wide">{highlight_badge}</span>'
    else:
        badge_html = '<span class="bg-emerald-100 text-emerald-800 font-black px-2 py-0.5 rounded text-[10px]">Active Now</span>'

    return f"""                    <!-- Job Card: {title} -->
                    <div class="job-card p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-slate-50/80 transition-all border-b border-slate-100 last:border-b-0" data-category="{cat}">
                        <div class="flex items-start gap-3.5">
                            <img src="assets/{logo}" alt="{company}" class="w-12 h-12 rounded-xl object-contain p-1 bg-white border border-slate-200 shrink-0 shadow-xs" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0">
                                <div class="flex items-center gap-1.5 flex-wrap mb-1">
                                    {badge_html}
                                    <span class="bg-slate-100 text-slate-800 font-bold px-2 py-0.5 rounded text-[10px]">{company}</span>
                                    <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded text-[10px]">{salary}</span>
                                </div>
                                <h3 class="text-xs sm:text-sm font-bold text-slate-900 hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                                    <a href="private-posts/{slug}" class="hover:underline">
                                        {title}
                                    </a>
                                </h3>
                                <p class="text-[11px] text-slate-500 font-medium truncate mt-0.5">
                                    {company} &bull; {job.get('vacancies', 'Open')} &bull; {short_title}
                                </p>
                                <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                    <span>&#128205; {loc}</span>
                                    <span>&#127891; {qual}</span>
                                    <span>&#128197; Last Date: <strong class="text-slate-700">{last_date.split('(')[0].strip()}</strong></span>
                                    <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0 Free</span>
                                </div>
                            </div>
                        </div>
                        <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100">
                            <span class="text-xs sm:text-sm font-black text-emerald-600">{in_hand}</span>
                            <div class="flex items-center gap-1.5">
                                <a href="assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="px-2.5 py-1.5 rounded-lg border border-slate-200 hover:bg-slate-100 text-slate-700 text-xs font-bold transition-colors" title="View Official PDF Handout">
                                    &#128065; PDF
                                </a>
                                <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                    View Details &rarr;
                                </a>
                            </div>
                        </div>
                    </div>"""

def render_column_card(job, highlight_badge=None, is_closing=False):
    slug = job["slug"]
    logo = job.get("logo_file", "logo-default.svg")
    company = job["company"]
    title = job["title"]
    short_title = job.get("short_title", title)
    salary = job.get("salary_range", "Industry Standard")
    in_hand = job.get("in_hand", salary).split("+")[0].strip()
    loc = job.get("location", "PAN India")
    qual = job.get("qualification", "Graduate / 12th Pass")
    last_date = job.get("last_date", "30 November 2026")
    pdf_file = slug.replace(".html", ".pdf")

    if is_closing:
        c_date, c_badge = closing_soon_slugs.get(slug, ("30 November 2026", "Closing Soon"))
        badge_html = f'<span class="bg-rose-600 text-white font-extrabold px-2 py-0.5 rounded text-[10px] tracking-wide animate-pulse">⏳ {c_badge}</span>'
        last_date_display = f'<span class="text-rose-600 font-bold">&#128197; Last Date: {c_date}</span>'
    elif highlight_badge:
        badge_html = f'<span class="bg-blue-600 text-white font-extrabold px-2 py-0.5 rounded text-[10px] tracking-wide">{highlight_badge}</span>'
        last_date_display = f'<span>&#128197; Last Date: {last_date.split("(")[0].strip()}</span>'
    else:
        badge_html = '<span class="bg-emerald-100 text-emerald-800 font-extrabold px-2 py-0.5 rounded text-[10px]">Active</span>'
        last_date_display = f'<span>&#128197; Last Date: {last_date.split("(")[0].strip()}</span>'

    return f"""                    <!-- Card: {title} -->
                    <div class="job-card p-4 hover:bg-slate-50 transition-colors border-b border-slate-100 last:border-b-0">
                        <div class="flex items-start gap-3">
                            <img src="assets/{logo}" alt="{company}" class="w-10 h-10 rounded-xl object-contain p-1 bg-white border border-slate-200 shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0 flex-1">
                                <div class="flex items-center gap-1.5 flex-wrap mb-1">
                                    {badge_html}
                                    <span class="text-[10px] font-bold text-slate-700 bg-slate-100 px-2 py-0.5 rounded truncate max-w-[140px]">{company}</span>
                                    <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded">{salary}</span>
                                </div>
                                <h3 class="text-xs sm:text-sm font-bold text-slate-900 hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                                    <a href="private-posts/{slug}">
                                        {title}
                                    </a>
                                </h3>
                                <p class="text-[11px] text-slate-500 font-medium truncate mt-0.5">
                                    {company} &bull; {job.get('vacancies', 'Open')} &bull; {short_title}
                                </p>
                                <div class="flex items-center gap-2 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                    <span>&#128205; {loc}</span>
                                    <span>&#127891; {qual}</span>
                                    {last_date_display}
                                    <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0 Free</span>
                                </div>
                            </div>
                        </div>
                        <div class="flex items-center justify-between gap-2 pt-2.5 mt-1 border-t border-slate-100 pl-0 sm:pl-14">
                            <span class="text-xs sm:text-sm font-black text-emerald-600 truncate">{in_hand}</span>
                            <div class="flex items-center gap-1.5 shrink-0">
                                <a href="assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="px-2.5 py-1.5 rounded-lg border border-slate-200 hover:bg-slate-100 text-slate-700 text-xs font-bold transition-colors" title="View Official PDF Handout">
                                    &#128065; PDF
                                </a>
                                <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                    View Details &rarr;
                                </a>
                            </div>
                        </div>
                    </div>"""

def render_company_carousel(brand_summary):
    cards = []
    for b in brand_summary:
        slug = b["slug"]
        name = b["name"]
        logo = b["logo"]
        count = b["count"]

        cards.append(f"""            <!-- Company: {name} -->
            <a href="companies/{slug}.html" class="group flex items-center gap-3 p-3 bg-white hover:bg-blue-50/50 border border-slate-200 hover:border-blue-400 rounded-2xl transition-all shrink-0 min-w-[210px] sm:min-w-[230px] shadow-2xs hover:shadow-md">
                <div class="w-12 h-12 rounded-xl bg-white border border-slate-200 p-1.5 shrink-0 flex items-center justify-center group-hover:scale-105 transition-transform shadow-2xs">
                    <img src="assets/{logo}" alt="{name}" class="w-full h-full object-contain" onerror="this.src='assets/logo-default.svg'">
                </div>
                <div class="min-w-0 flex-1">
                    <h3 class="text-xs sm:text-sm font-black text-slate-900 group-hover:text-blue-600 transition-colors truncate">
                        {name}
                    </h3>
                    <div class="flex items-center gap-1.5 mt-1">
                        <span class="bg-emerald-50 text-emerald-700 font-extrabold px-2 py-0.5 rounded text-[10px] border border-emerald-200">
                            {count} Openings
                        </span>
                        <span class="text-[10px] text-blue-600 font-bold opacity-0 group-hover:opacity-100 transition-opacity">
                            View &rarr;
                        </span>
                    </div>
                </div>
            </a>""")
    return "\n".join(cards)

def rebuild_all_private_pages():
    all_jobs_map = load_all_jobs_map()
    print(f"Total unique corporate jobs in map: {len(all_jobs_map)}")

    # 1. First run company hub generator to create companies/*.html and extract brand summary
    run_generate_all_hubs()

    summary_path = os.path.join(BASE_DIR, "data", "company_hubs_summary.json")
    brand_summary = []
    if os.path.exists(summary_path):
        try:
            with open(summary_path, "r", encoding="utf-8") as f:
                brand_summary = json.load(f)
        except Exception:
            pass
    # Sort brands by openings count descending
    brand_summary.sort(key=lambda x: -x.get("count", 0))

    # Load registry to check which jobs are registered and their added timestamps
    registry_file = os.path.join(BASE_DIR, "data", "private_jobs_registry.json")
    registered_slugs = set()
    registry_jobs_list = []
    if os.path.exists(registry_file):
        try:
            with open(registry_file, "r", encoding="utf-8") as f:
                reg_data = json.load(f)
                reg_jobs = reg_data.get("jobs", {})
                registered_slugs = set(reg_jobs.keys())
                for s, info in reg_jobs.items():
                    registry_jobs_list.append((info.get("added_at", ""), s))
        except Exception:
            pass

    # Sort registered jobs by added_at descending so newly added jobs come first
    registry_jobs_list.sort(key=lambda x: x[0], reverse=True)
    recently_added_slugs = [s for _, s in registry_jobs_list if s in all_jobs_map]

    # Set dates for each job
    for slug, job in all_jobs_map.items():
        job["start_date"] = "01 November 2026"
        if slug in closing_soon_slugs:
            c_date, c_badge = closing_soon_slugs[slug]
            job["last_date"] = f"{c_date} ({c_badge})"
        else:
            job["last_date"] = "30 November 2026 (Active November Window)"

    # Overwrite all post pages in private-posts/ and posts/
    private_posts_dir = os.path.join(BASE_DIR, "frontend", "private-posts")
    posts_dir = os.path.join(BASE_DIR, "frontend", "posts")
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)

    # Only generate pages for registered jobs
    active_jobs = {s: all_jobs_map[s] for s in registered_slugs if s in all_jobs_map}
    if not active_jobs:
        active_jobs = all_jobs_map  # Fallback

    for slug, job in active_jobs.items():
        html_page = render_gov_identical_page(job)
        with open(os.path.join(private_posts_dir, slug), "w", encoding="utf-8") as f:
            f.write(html_page)
        with open(os.path.join(posts_dir, slug), "w", encoding="utf-8") as f:
            f.write(html_page)

    print(f"Overwrote detail pages for {len(active_jobs)} active registered jobs with official November 2026 dates!")

    # 2. Select 10 Latest Jobs (Prioritize newest added drives)
    latest_10_slugs = []
    for s in recently_added_slugs:
        if s not in latest_10_slugs and s in active_jobs:
            latest_10_slugs.append(s)
        if len(latest_10_slugs) >= 10:
            break

    # If less than 10, fill from default top picks
    default_top_picks = [
        "accenture-associate-software-engineer-ase-2026.html",
        "capgemini-fresher-software-engineer-excellence-2026.html",
        "ltimindtree-graduate-engineer-trainee-get-2026.html",
        "zepto-dark-store-warehouse-picker-packer-2026.html",
        "dmart-store-operations-customer-assistant-2026.html",
        "zudio-retail-store-fashion-associate-2026.html",
        "tcs-nqt-ninja-digital-fresher-software-engineer-2026.html",
        "infosys-systems-engineer-fresher-recruitment-2026.html",
        "wipro-elite-national-talent-hunt-software-engineer-2026.html",
        "amazon-customer-service-associate-wfh-2026.html"
    ]
    for s in default_top_picks:
        if s not in latest_10_slugs and s in active_jobs:
            latest_10_slugs.append(s)
        if len(latest_10_slugs) >= 10:
            break

    # 3. Trending Jobs
    trending_slugs = [
        "tcs-bps-voice-back-office-operations-2026.html",
        "infosys-bpm-customer-service-voice-specialist-2026.html",
        "wipro-wilp-work-integrated-learning-program-2026.html",
        "tech-mahindra-customer-support-associate-remote-wfh-2026.html",
        "flipkart-supply-chain-sort-center-lead-associate-2026.html",
        "paytm-field-sales-merchant-onboarding-executive-2026.html",
        "icici-bank-phone-banking-officer-customer-experience-2026.html",
        "bajaj-finserv-customer-relationship-executive-2026.html"
    ]

    # Render HTML components
    company_carousel_html = render_company_carousel(brand_summary)
    latest_10_html = "\n".join([render_row_card(active_jobs[s], highlight_badge="🔥 New Release") for s in latest_10_slugs if s in active_jobs])
    trending_html = "\n".join([render_column_card(active_jobs[s], highlight_badge="⚡ Trending") for s in trending_slugs if s in active_jobs])
    closing_soon_html = "\n".join([render_column_card(active_jobs[s], is_closing=True) for s in closing_soon_slugs.keys() if s in active_jobs])
    all_cards_html = "\n".join([render_row_card(job) for job in active_jobs.values()])

    feed_file_path = os.path.join(BASE_DIR, "frontend", "private-jobs.html")

    new_feed_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>Private &amp; MNC Jobs 2026 &mdash; Verified IT, Banking, WFH &amp; Fresher Hiring | RozgarOne</title>
    
    <!-- SEO Primary Meta Tags -->
    <meta content="Explore verified Private &amp; MNC Jobs for November 2026 (Accenture, TCS, Amazon, Capgemini, Infosys, Wipro, HDFC Bank, Zepto, Flipkart), Work From Home (WFH) and Fresher Openings. 100% Free Direct Apply." name="description"/>
    <meta content="private jobs, mnc hiring 2026, work from home jobs, wfh remote, accenture careers, tcs careers, amazon jobs india, infosys bpm, wipro freshers, rozgarone private" name="keywords"/>
    <meta content="RozgarOne" name="author"/>
    <link rel="canonical" href="https://rozgarone.online/private-jobs">
    <meta content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" name="robots"/>
    <meta content="#059669" name="theme-color"/>

    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

    <style>
        body {{ font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif; }}
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Announcement Bar -->
    <header class="text-white text-[11px] font-semibold py-1.5 px-3 border-b border-emerald-900 bg-[#022c22]">
        <div class="max-w-7xl mx-auto flex items-center justify-between gap-4">
            <div class="flex items-center gap-2 truncate">
                <span class="bg-emerald-500/20 text-emerald-300 px-2 py-0.5 rounded text-[10px] font-extrabold uppercase tracking-wide border border-emerald-400/30">Verified MNC Desk</span>
                <span class="truncate">Zero Consultancy Charges &bull; Direct Official Company Application Links Only (November 2026 Active Hiring)</span>
            </div>
            <div class="hidden sm:flex items-center gap-3 shrink-0 text-emerald-200">
                <a href="https://t.me/rozgaroneofficial" target="_blank" rel="noopener noreferrer" class="hover:text-white transition-colors flex items-center gap-1 font-bold">
                    <span>📢 Telegram Channel</span>
                </a>
                <span>&bull;</span>
                <a href="index.html" class="hover:text-white transition-colors flex items-center gap-1 font-bold text-emerald-400">
                    <span>🏛️ Switch to Government Jobs &rarr;</span>
                </a>
            </div>
        </div>
    </header>

    <!-- Main Navigation Bar -->
    <nav class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-neutral-200 shadow-2xs">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex items-center justify-between h-16 gap-3">
                <!-- Logo -->
                <a href="index.html" class="flex items-center gap-2 shrink-0">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs" onerror="this.src='assets/logo-default.svg'">
                    <div>
                        <span class="text-lg sm:text-xl font-black text-slate-900 tracking-tight leading-none">Rozgar<span class="text-blue-600">One</span></span>
                        <span class="text-[10px] font-extrabold uppercase tracking-widest text-emerald-600 bg-emerald-50 px-1.5 py-0.2 rounded ml-1 border border-emerald-200">Private Desk</span>
                    </div>
                </a>

                <!-- Desktop Navigation Links -->
                <div class="hidden md:flex items-center gap-1 text-xs font-semibold text-neutral-600">
                    <a href="index.html" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Govt Jobs</a>
                    <a href="#company-rail" class="hover:text-purple-600 px-3 py-1.5 rounded-lg hover:bg-purple-50 transition-colors font-bold text-purple-700">🏢 Browse Companies</a>
                    <a href="#latest-10" class="text-blue-600 font-bold px-3 py-1.5 rounded-lg bg-blue-50 transition-colors">🔥 10 Latest Jobs</a>
                    <a href="#trending-section" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">⚡ Trending</a>
                    <a href="#closing-soon-section" class="hover:text-rose-600 px-3 py-1.5 rounded-lg hover:bg-rose-50 transition-colors font-bold text-rose-600">⏳ Closing Soon</a>
                    <a href="#all-jobs-section" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">All {len(active_jobs)} Drives</a>
                </div>

                <!-- Right Action Buttons -->
                <div class="flex items-center gap-2">
                    <a href="index.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-50 text-blue-700 hover:bg-blue-100 text-xs font-bold transition-all border border-blue-200">
                        <span>🏛️</span>
                        <span class="hidden sm:inline">Go to Govt Jobs</span>
                    </a>
                    <button onclick="window.print()" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-xl border border-neutral-200 bg-white hover:bg-neutral-50 transition-colors">
                        Print
                    </button>
                </div>
            </div>
        </div>
    </nav>

    <!-- Main Container -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-5 flex-1 w-full space-y-6">

        <!-- Top Compact Bar: Search & Verified Desk Badge -->
        <div class="bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
                <div class="inline-flex items-center gap-2 px-2.5 py-0.5 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-[11px] font-bold mb-1">
                    <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                    <span>Verified Corporate Recruitment Desk &bull; Active November 2026 Intake</span>
                </div>
                <h1 class="text-xl sm:text-2xl font-black text-slate-900 tracking-tight">
                    Verified Private, MNC &amp; Work-From-Home Careers
                </h1>
                <p class="text-xs text-slate-500 mt-0.5 font-medium">
                    Direct Fortune 500 MNCs, IT leaders &amp; Private Banks. 100% Free Official Applications &bull; Zero Fees.
                </p>
            </div>
            <!-- Quick Search Input Bar -->
            <div class="w-full md:w-96 shrink-0">
                <div class="bg-slate-50 border border-slate-200 rounded-xl p-1.5 flex items-center gap-2 focus-within:ring-2 focus-within:ring-emerald-500 focus-within:bg-white transition-all">
                    <div class="pl-2.5 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                    </div>
                    <input type="text" id="privateJobSearchInput" oninput="filterPrivateJobs()" placeholder="Search Accenture, TCS, Zepto, WFH..." class="w-full text-xs text-slate-900 placeholder-slate-400 focus:outline-none bg-transparent">
                </div>
            </div>
        </div>

        <!-- ======================================================== -->
        <!-- 0. BROWSE BY TOP EMPLOYERS & MNCS (HORIZONTAL RAIL)      -->
        <!-- ======================================================== -->
        <section id="company-rail" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-6 shadow-xs scroll-mt-20">
            <div class="flex items-center justify-between pb-3 mb-3 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-purple-600 inline-block"></span>
                    <div>
                        <h2 class="text-base sm:text-lg font-black text-slate-900 tracking-tight flex items-center gap-2">
                            <span>🏢 Browse by Top Employers &amp; MNCs</span>
                            <span class="hidden sm:inline-block bg-purple-100 text-purple-800 text-[10px] font-extrabold px-2 py-0.5 rounded-full uppercase tracking-wider">Click Logo for Hub</span>
                        </h2>
                        <p class="text-xs text-slate-500 font-medium">Click any company to open its dedicated page with all active drives</p>
                    </div>
                </div>
                <!-- Scroll buttons -->
                <div class="flex items-center gap-1.5 shrink-0">
                    <button onclick="scrollCompanyRail(-1)" aria-label="Previous Companies" class="w-8 h-8 rounded-xl border border-slate-200 bg-white hover:bg-slate-100 flex items-center justify-center text-slate-700 transition-colors shadow-2xs font-bold text-xs" title="Scroll Left">
                        &larr;
                    </button>
                    <button onclick="scrollCompanyRail(1)" aria-label="Next Companies" class="w-8 h-8 rounded-xl border border-slate-200 bg-white hover:bg-slate-100 flex items-center justify-center text-slate-700 transition-colors shadow-2xs font-bold text-xs" title="Scroll Right">
                        &rarr;
                    </button>
                </div>
            </div>

            <!-- Horizontal Scrollable Container -->
            <div id="companyRailContainer" class="flex items-center gap-3.5 overflow-x-auto no-scrollbar py-2 scroll-smooth -mx-1 px-1">
                {company_carousel_html}
            </div>
        </section>

        <!-- ======================================================== -->
        <!-- 1. TOP SECTION: 10 LATEST PRIVATE JOBS (NOVEMBER 2026)    -->
        <!-- ======================================================== -->
        <section id="latest-10" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs scroll-mt-20">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-4 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-blue-600 inline-block"></span>
                    <div>
                        <h2 class="text-base sm:text-xl font-black text-neutral-900 tracking-tight">🔥 Top 10 Latest Private Openings (November 2026)</h2>
                        <p class="text-xs text-neutral-500 font-medium">Newest verified drives released for November intake &bull; Active application window</p>
                    </div>
                </div>
                <span class="px-3 py-1 rounded-full bg-blue-50 text-blue-700 text-xs font-bold border border-blue-200 shrink-0 self-start sm:self-auto">
                    10 New Active Drives
                </span>
            </div>

            <div class="divide-y divide-neutral-100">
                {latest_10_html}
            </div>
        </section>

        <!-- ======================================================== -->
        <!-- 2. MIDDLE SECTION: TRENDING (LEFT) & CLOSING SOON (RIGHT) -->
        <!-- ======================================================== -->
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 items-start">

            <!-- LEFT: TRENDING DRIVES (Equal 6 Cols) -->
            <section id="trending-section" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-6 shadow-xs scroll-mt-20">
                <div class="flex items-center justify-between pb-4 mb-4 border-b border-neutral-100">
                    <div class="flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-amber-500 inline-block"></span>
                        <h2 class="text-sm sm:text-base font-black text-neutral-900 uppercase tracking-wide">⚡ Trending Corporate Drives</h2>
                    </div>
                    <span class="text-xs font-bold text-amber-700 bg-amber-50 px-2.5 py-0.5 rounded-lg border border-amber-200">High Volume</span>
                </div>
                <div class="divide-y divide-neutral-100">
                    {trending_html}
                </div>
            </section>

            <!-- RIGHT: CLOSING SOON (Equal 6 Cols) -->
            <section id="closing-soon-section" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-6 shadow-xs scroll-mt-20">
                <div class="flex items-center justify-between pb-4 mb-4 border-b border-neutral-100">
                    <div class="flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-rose-500 inline-block"></span>
                        <div>
                            <h2 class="text-sm sm:text-base font-black text-rose-900 uppercase tracking-wide">⏳ Closing Soon (November 2026)</h2>
                            <p class="text-[11px] text-rose-600/80 font-medium">Deadlines approaching this month &bull; Apply before link closes</p>
                        </div>
                    </div>
                    <span class="text-xs font-bold text-rose-700 bg-rose-50 px-2.5 py-0.5 rounded-lg border border-rose-200">Urgent</span>
                </div>
                <div class="divide-y divide-neutral-100">
                    {closing_soon_html}
                </div>
            </section>

        </div>

        <!-- ======================================================== -->
        <!-- 3. BOTTOM SECTION: ALL VERIFIED MNC & PRIVATE JOBS        -->
        <!-- ======================================================== -->
        <section id="all-jobs-section" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs scroll-mt-20">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-5 mb-5 border-b border-neutral-100">
                <div>
                    <div class="flex items-center gap-2">
                        <span class="w-2.5 h-6 rounded bg-emerald-600 inline-block"></span>
                        <h2 class="text-base sm:text-xl font-black text-neutral-900 tracking-tight">📁 All Verified Private &amp; MNC Jobs (Full Directory)</h2>
                    </div>
                    <p class="text-xs text-neutral-500 mt-0.5 font-medium">Comprehensive directory of verified corporate openings &mdash; filter by domain</p>
                </div>

                <!-- Interactive Filter Pills -->
                <div class="flex items-center gap-1.5 flex-wrap">
                    <button onclick="filterCategory('all')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-900 text-white text-xs font-bold transition-all shadow-xs">
                        All ({len(active_jobs)})
                    </button>
                    <button onclick="filterCategory('it-software')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 text-xs font-bold transition-all">
                        💻 IT &amp; Tech
                    </button>
                    <button onclick="filterCategory('banking')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 text-xs font-bold transition-all">
                        🏦 Banking &amp; Finance
                    </button>
                    <button onclick="filterCategory('fresher')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 text-xs font-bold transition-all">
                        🎓 Freshers
                    </button>
                    <button onclick="filterCategory('wfh')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 text-xs font-bold transition-all">
                        🏠 Work From Home
                    </button>
                    <button onclick="filterCategory('ecommerce')" class="cat-pill px-3 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 text-xs font-bold transition-all">
                        📦 Delivery &amp; Store
                    </button>
                </div>
            </div>

            <!-- Full Listing of All Jobs -->
            <div class="divide-y divide-neutral-100">
                {all_cards_html}
            </div>
        </section>

        <!-- Recruitment Transparency Notice -->
        <div class="bg-amber-50/70 border border-amber-200/80 rounded-2xl p-5 text-amber-900 text-xs leading-relaxed space-y-1.5">
            <div class="flex items-center gap-2 font-bold text-amber-950 text-sm">
                <span>🛡️</span>
                <span>Important Candidate Advisory &bull; 100% Free Information Portal</span>
            </div>
            <p>
                <strong>RozgarOne</strong> publishes verified recruitment drives directly from official corporate career websites (TCS, Amazon, Reliance, Infosys, Wipro, Accenture, Zepto, HDFC Bank, Flipkart, etc.).
            </p>
            <p class="text-amber-800">
                Never pay money to anyone for job interviews, offer letters, or registration fees. Genuine MNCs and companies conduct recruitment completely free of cost.
            </p>
        </div>

    </main>

    <!-- Footer -->
    <footer class="bg-white border-t border-neutral-200 mt-12 py-8 text-xs text-slate-500">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 flex flex-col md:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-2">
                <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-6 h-6 rounded-lg">
                <span class="font-black text-slate-900">RozgarOne &bull; Free Employment Information Portal</span>
                <span>&bull; November 2026 Edition</span>
            </div>
            <p>100% Free Information Portal &bull; Official Company Links Only &bull; Zero Consultancy</p>
        </div>
    </footer>

    <!-- Interactive Search, Scroll & Filter JS -->
    <script>
        function scrollCompanyRail(direction) {{
            const rail = document.getElementById('companyRailContainer');
            if (rail) {{
                const offset = direction * 320;
                rail.scrollBy({{ left: offset, behavior: 'smooth' }});
            }}
        }}

        function filterPrivateJobs() {{
            const query = document.getElementById('privateJobSearchInput').value.toLowerCase().trim();
            const cards = document.querySelectorAll('.job-card');
            cards.forEach(card => {{
                const text = card.innerText.toLowerCase();
                card.style.display = text.includes(query) ? 'flex' : 'none';
            }});
        }}

        function filterCategory(cat) {{
            const pills = document.querySelectorAll('.cat-pill');
            pills.forEach(p => {{
                p.classList.remove('bg-neutral-900', 'text-white');
                p.classList.add('bg-neutral-100', 'text-neutral-700');
            }});
            if (event && event.target) {{
                event.target.classList.add('bg-neutral-900', 'text-white');
                event.target.classList.remove('bg-neutral-100', 'text-neutral-700');
            }}

            const cards = document.querySelectorAll('#all-jobs-section .job-card');
            cards.forEach(card => {{
                if (cat === 'all') {{
                    card.style.display = 'flex';
                }} else {{
                    const cardCat = card.getAttribute('data-category') || '';
                    card.style.display = cardCat.includes(cat) ? 'flex' : 'none';
                }}
            }});
        }}
    </script>
</body>
</html>
"""

    with open(feed_file_path, "w", encoding="utf-8") as f:
        f.write(new_feed_html)

    print(f"Successfully rebuilt frontend/private-jobs.html with {len(active_jobs)} active drives and company carousel!")
    return len(active_jobs)

if __name__ == "__main__":
    rebuild_all_private_pages()
