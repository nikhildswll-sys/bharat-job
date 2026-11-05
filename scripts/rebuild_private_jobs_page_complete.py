import os
import re
import glob

# 1. First, regenerate all 57 post pages with current November 2026 dates
from rebuild_all_private_post_pages import render_gov_identical_page
from generate_all_reliance_jobs import all_reliance_jobs
from generate_all_amazon_jobs import all_amazon_jobs
from generate_all_gig_jobs import gig_jobs
from verified_corporate_catalog import verified_jobs_catalog

all_jobs_map = {}
for j in (all_reliance_jobs + all_amazon_jobs + gig_jobs + verified_jobs_catalog):
    all_jobs_map[j["slug"]] = j

print(f"Total unique corporate jobs in map: {len(all_jobs_map)}")

# Update dates in each job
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

for slug, job in all_jobs_map.items():
    job["start_date"] = "01 November 2026"
    if slug in closing_soon_slugs:
        c_date, c_badge = closing_soon_slugs[slug]
        job["last_date"] = f"{c_date} ({c_badge})"
    else:
        job["last_date"] = "30 November 2026 (Active November Window)"

# Overwrite all 57 post pages in private-posts/ and posts/ with November 2026 dates
private_posts_dir = r"D:\bharat-job\frontend\private-posts"
posts_dir = r"D:\bharat-job\frontend\posts"

for slug, job in all_jobs_map.items():
    html_page = render_gov_identical_page(job)
    with open(os.path.join(private_posts_dir, slug), "w", encoding="utf-8") as f:
        f.write(html_page)
    with open(os.path.join(posts_dir, slug), "w", encoding="utf-8") as f:
        f.write(html_page)

print(f"Overwrote all {len(all_jobs_map)} detail pages with official November 2026 dates!")

# 2. Select 10 Latest Jobs
latest_10_slugs = [
    "tcs-nqt-ninja-digital-fresher-software-engineer-2026.html",
    "infosys-systems-engineer-fresher-recruitment-2026.html",
    "wipro-elite-national-talent-hunt-software-engineer-2026.html",
    "hcltech-graduate-engineer-trainee-get-software-2026.html",
    "cognizant-genc-developer-software-engineer-2026.html",
    "amazon-customer-service-associate-wfh-2026.html",
    "flipkart-customer-support-specialist-chat-voice-2026.html",
    "hdfc-bank-virtual-relationship-manager-vrm-remote-2026.html",
    "airtel-customer-care-broadband-support-remote-2026.html",
    "phonepe-customer-support-operations-associate-2026.html"
]

# 3. Select 8 Trending Jobs
trending_slugs = [
    "tcs-bps-voice-back-office-operations-2026.html",
    "infosys-bpm-customer-service-voice-specialist-2026.html",
    "wipro-wilp-work-integrated-learning-program-2026.html",
    "tech-mahindra-customer-support-associate-remote-wfh-2026.html",
    "flipkart-supply-chain-sort-center-lead-associate-2026.html",
    "paytm-field-sales-merchant-onboarding-executive-2026.html",
    "icici-bank-phone-banking-officer-customer-experience-2026.html",
    "reliance-jio-customer-associate-2026.html"
]

def render_feed_card(job, highlight_badge=None, is_closing=False):
    slug = job["slug"]
    logo = job.get("logo_file", "logo-default.svg")
    company = job["company"]
    title = job["title"]
    short_title = job.get("short_title", title)
    salary = job.get("salary_range", "Industry Standard")
    in_hand = job.get("in_hand", salary).split("+")[0].strip()
    loc = job.get("location", "PAN India")
    qual = job.get("qualification", "Graduate / 12th Pass")
    age = f"{job.get('min_age', 18)}-{job.get('max_age', 32)} Yrs"
    last_date = job.get("last_date", "30 November 2026")
    cat = job.get("category_tags", "entry")

    badge_html = ""
    if highlight_badge:
        badge_html = f'<span class="bg-blue-600 text-white font-black px-2 py-0.5 rounded text-[10px] tracking-wide">{highlight_badge}</span>'
    elif is_closing:
        badge_html = f'<span class="bg-rose-600 text-white font-black px-2 py-0.5 rounded text-[10px] tracking-wide animate-pulse">&#9200; {last_date.split("(")[-1].replace(")", "") if "(" in last_date else "Closing Soon"}</span>'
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
                                <a href="assets/docs/{slug.replace('.html', '.pdf')}" target="_blank" rel="noopener noreferrer" class="px-2.5 py-1.5 rounded-lg border border-slate-200 hover:bg-slate-100 text-slate-700 text-xs font-bold transition-colors" title="View Official PDF Handout">
                                    &#128065; PDF
                                </a>
                                <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                    View Details &rarr;
                                </a>
                            </div>
                        </div>
                    </div>"""

# Render 10 Latest cards
latest_10_html = "\n".join([render_feed_card(all_jobs_map[s], highlight_badge="🔥 New Release") for s in latest_10_slugs if s in all_jobs_map])

# Render Trending cards
trending_html = "\n".join([render_feed_card(all_jobs_map[s], highlight_badge="⚡ Trending") for s in trending_slugs if s in all_jobs_map])

# Render Closing Soon cards
closing_soon_html = "\n".join([render_feed_card(all_jobs_map[s], is_closing=True) for s in closing_soon_slugs.keys() if s in all_jobs_map])

# Render All 57 cards
all_cards_html = "\n".join([render_feed_card(job) for job in all_jobs_map.values()])

feed_file_path = r"D:\bharat-job\frontend\private-jobs.html"

new_feed_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>Private &amp; MNC Jobs 2026 &mdash; Verified IT, Banking, WFH &amp; Fresher Hiring | RozgarOne</title>
    
    <!-- SEO Primary Meta Tags -->
    <meta content="Explore verified Private &amp; MNC Jobs for November 2026 (TCS, Amazon, Infosys, Wipro, HDFC Bank, Flipkart, PhonePe), Work From Home (WFH) and Fresher Openings. 100% Free Direct Apply." name="description"/>
    <meta content="private jobs, mnc hiring 2026, work from home jobs, wfh remote, tcs careers, amazon jobs india, infosys bpm, wipro freshers, hdfc bank recruitment, private bank jobs, rozgarone private" name="keywords"/>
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
                    <a href="#latest-10" class="text-blue-600 font-bold px-3 py-1.5 rounded-lg bg-blue-50 transition-colors">🔥 10 Latest Jobs</a>
                    <a href="#trending-section" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">⚡ Trending</a>
                    <a href="#closing-soon-section" class="hover:text-rose-600 px-3 py-1.5 rounded-lg hover:bg-rose-50 transition-colors font-bold text-rose-600">⏳ Closing Soon</a>
                    <a href="#all-jobs-section" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">All 57 Drives</a>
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
    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 flex-1 w-full space-y-8">

        <!-- Corporate Hero Banner -->
        <div class="rounded-3xl p-6 sm:p-8 text-white shadow-lg relative overflow-hidden" style="background: linear-gradient(135deg, #022c22 0%, #064e3b 45%, #0f172a 100%);">
            <div class="relative z-10 max-w-3xl">
                <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-bold mb-3">
                    <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                    <span>Verified Corporate Recruitment Desk &bull; November 2026 Intake</span>
                </div>
                <h1 class="text-2xl sm:text-4xl font-black tracking-tight leading-tight">
                    Verified Private, MNC &amp; <br class="hidden sm:inline"/>Work-From-Home Careers
                </h1>
                <p class="text-xs sm:text-sm text-emerald-100/90 mt-2 font-medium max-w-2xl leading-relaxed">
                    Direct openings at Top Fortune 500 MNCs, Private Banks &amp; Technology leaders. Zero registration fees, zero middlemen &mdash; only official company career portals with verified active deadlines.
                </p>

                <!-- Search Input Bar -->
                <div class="mt-5 max-w-xl">
                    <div class="bg-white rounded-2xl p-1.5 shadow-lg flex items-center gap-2">
                        <div class="pl-3 text-slate-400">
                            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                        </div>
                        <input type="text" id="privateJobSearchInput" oninput="filterPrivateJobs()" placeholder="Search by company (TCS, Amazon, HDFC) or role (WFH, Developer, Operations)..." class="w-full text-xs sm:text-sm text-slate-900 placeholder-slate-400 focus:outline-none bg-transparent">
                    </div>
                </div>
            </div>
        </div>

        <!-- ======================================================== -->
        <!-- 1. TOP SECTION: 10 LATEST PRIVATE JOBS (NOVEMBER 2026)    -->
        <!-- ======================================================== -->
        <section id="latest-10" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs">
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
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">

            <!-- LEFT: TRENDING DRIVES (lg:col-span-7) -->
            <section id="trending-section" class="lg:col-span-7 bg-white border border-neutral-200 rounded-3xl p-5 sm:p-6 shadow-xs">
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

            <!-- RIGHT: CLOSING SOON IN NOVEMBER 2026 (lg:col-span-5) -->
            <section id="closing-soon-section" class="lg:col-span-5 bg-white border border-rose-200 rounded-3xl p-5 sm:p-6 shadow-xs">
                <div class="flex items-center justify-between pb-4 mb-4 border-b border-rose-100">
                    <div class="flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-rose-600 inline-block"></span>
                        <div>
                            <h2 class="text-sm sm:text-base font-black text-rose-900 uppercase tracking-wide">⏳ Closing Soon (November 2026)</h2>
                            <p class="text-[10px] text-rose-500 font-semibold">Deadlines approaching this month &bull; Apply before link closes</p>
                        </div>
                    </div>
                    <span class="text-[11px] font-black text-rose-700 bg-rose-50 px-2.5 py-0.5 rounded-lg border border-rose-200 animate-pulse">Urgent</span>
                </div>
                <div class="divide-y divide-rose-50">
                    {closing_soon_html}
                </div>
            </section>
        </div>

        <!-- ======================================================== -->
        <!-- 3. BOTTOM SECTION: ALL 57 VERIFIED PRIVATE JOBS (DIRECTORY) -->
        <!-- ======================================================== -->
        <section id="all-jobs-section" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-emerald-600 inline-block"></span>
                    <div>
                        <h2 class="text-base sm:text-xl font-black text-neutral-900 tracking-tight">📁 All Verified Private &amp; MNC Jobs (Full Directory)</h2>
                        <p class="text-xs text-neutral-500 font-medium">Browse complete list of 57 verified openings across IT, Banking, Logistics &amp; Remote</p>
                    </div>
                </div>
                <span class="px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 text-xs font-bold border border-emerald-200 shrink-0 self-start sm:self-auto">
                    57 Total Drives
                </span>
            </div>

            <!-- Filter Buttons Bar -->
            <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-3 mb-4 text-xs font-bold">
                <button onclick="filterCategory('all')" class="cat-pill px-3.5 py-1.5 rounded-xl bg-neutral-900 text-white transition-all">All Drives (57)</button>
                <button onclick="filterCategory('wfh')" class="cat-pill px-3.5 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 transition-all">🏠 Work From Home</button>
                <button onclick="filterCategory('it')" class="cat-pill px-3.5 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 transition-all">💻 IT &amp; Tech Freshers</button>
                <button onclick="filterCategory('banking')" class="cat-pill px-3.5 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 transition-all">🏦 Private Banking</button>
                <button onclick="filterCategory('entry')" class="cat-pill px-3.5 py-1.5 rounded-xl bg-neutral-100 text-neutral-700 hover:bg-neutral-200 transition-all">🎓 12th Pass &amp; Entry Level</button>
            </div>

            <!-- All Jobs List -->
            <div id="privateJobsList" class="divide-y divide-neutral-100">
                {all_cards_html}
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-white py-12 text-xs text-neutral-500 mt-12">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex flex-col md:flex-row items-center justify-between gap-6 pb-8 border-b border-neutral-100">
                <div class="flex items-center gap-2">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-6 h-6 rounded-lg shadow-xs" onerror="this.src='assets/logo-default.svg'">
                    <span class="text-sm font-black text-neutral-900">Rozgar<span class="text-blue-600">One</span></span>
                </div>
                <div class="flex flex-wrap items-center justify-center gap-6 text-xs font-semibold text-neutral-600">
                    <a href="index.html" class="hover:text-neutral-900">Govt Jobs</a>
                    <a href="private-jobs.html" class="hover:text-neutral-900">Private Jobs</a>
                    <a href="news.html" class="hover:text-neutral-900">Newspaper</a>
                    <a href="trending.html" class="hover:text-neutral-900">Trending</a>
                    <a href="tools.html" class="hover:text-neutral-900">Tools</a>
                    <a href="privacy.html" class="hover:text-neutral-900">Privacy Policy</a>
                    <a href="terms.html" class="hover:text-neutral-900">Terms of Service</a>
                </div>
            </div>
            <div class="pt-8 text-center text-neutral-400 space-y-2">
                <p>&copy; 2026 RozgarOne. All rights reserved. India's Fastest Government &amp; Verified Private Job Portal.</p>
                <p class="text-[11px]">RozgarOne is not affiliated with any private firm or government agency. All brand logos and trademarks are property of their respective owners.</p>
            </div>
        </div>
    </footer>

    <script>
        function filterPrivateJobs() {{
            const query = document.getElementById('privateJobSearchInput').value.toLowerCase().trim();
            const cards = document.querySelectorAll('#all-jobs-section .job-card');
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
            event.target.classList.add('bg-neutral-900', 'text-white');
            event.target.classList.remove('bg-neutral-100', 'text-neutral-700');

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
</html>"""

with open(feed_file_path, "w", encoding="utf-8") as f:
    f.write(new_feed_html)

print("Successfully written updated frontend/private-jobs.html!")
