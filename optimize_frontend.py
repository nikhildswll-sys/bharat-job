"""
Optimizer & Page Builder for Bharat Job Portal
Implements:
1. Compact listing dataset (frontend/data.js) for instant sub-second loading
2. Homepage with dedicated 6-item Trending & 6-item Closing Soon showcase blocks
3. Dedicated 'frontend/trending.html' page
4. Dedicated 'frontend/closing-soon.html' page
5. Instant pagination (24 posts per page)
"""

import os
import json
import re

DATA_DIR = "data"
FRONTEND_DIR = "frontend"

with open(os.path.join(DATA_DIR, "master_index.json"), "r", encoding="utf-8") as f:
    master = json.load(f)

print(f"Loaded {len(master)} posts from master_index.")

# 1. Generate optimized data.js
optimized = []
trending_posts = []
closing_posts = []

for p in master:
    slug = p.get('slug') or p.get('id')
    title = p.get('title') or p.get('short_title') or 'Recruitment Notification'
    org = p.get('organization') or 'Government of India'
    cat = p.get('category_id') or 'general'
    date = p.get('post_date') or 'Recent'
    vac = p.get('total_vacancies') or 'Multiple Posts'
    status = p.get('status') or 'Active'

    pdf = None
    for l_list in p.get('important_links', {}).values():
        for l in l_list:
            if l.get('is_pdf') or 'pdf' in l.get('url', '').lower():
                pdf = l['url']
                break
        if pdf:
            break

    is_trend = bool(p.get('is_trending'))
    is_close = bool(p.get('is_closing')) or ('last date' in title.lower())

    # Extract clean last date for closing countdown
    last_date = None
    for k, v in p.get('important_dates', {}).items():
        if any(term in k.lower() for term in ['last date', 'apply online', 'closing']):
            last_date = str(v).strip()
            # Clean up extra remarks like '(Date Extended)' or 'Upto 05:00 PM'
            last_date = re.sub(r'\(.*?\)', '', last_date).strip()
            break
    if not last_date:
        last_date = date

    item = {
        'id': slug,
        'title': title,
        'org': org,
        'cat': cat,
        'date': date,
        'last_date': last_date,
        'vac': vac,
        'status': status,
        'pdf': pdf,
        'trend': is_trend,
        'close': is_close
    }
    optimized.append(item)

    if is_trend:
        trending_posts.append(item)
    if is_close:
        closing_posts.append(item)

print(f"Trending count: {len(trending_posts)}, Closing soon count: {len(closing_posts)}")

# Save compact data.js
data_js_path = os.path.join(FRONTEND_DIR, "data.js")
with open(data_js_path, "w", encoding="utf-8") as f:
    f.write('window.BHARAT_JOBS = ' + json.dumps(optimized, separators=(',', ':'), ensure_ascii=False) + ';')

print(f"[OK] frontend/data.js written: {os.path.getsize(data_js_path)/1024:.1f} KB")

# 2. Render Featured Cards for Home Page
def render_featured_card(p, badge_type="trend"):
    slug = p['id']
    title = p['title'].replace('"', '&quot;').replace('<', '&lt;')
    org = p['org'].replace('"', '&quot;').replace('<', '&lt;')
    cat = p['cat'].upper()
    vac = p['vac']
    date = p['date']
    
    if badge_type == "trend":
        top_badge = '<span class="text-[10px] font-bold px-2 py-0.5 rounded bg-amber-50 text-amber-700 border border-amber-200">🔥 Trending</span>'
    else:
        top_badge = '<span class="text-[10px] font-bold px-2 py-0.5 rounded bg-rose-50 text-rose-700 border border-rose-200">⏰ Closing Soon</span>'

    pdf_btn = f'''<a href="{p['pdf']}" target="_blank" rel="noopener noreferrer" class="text-[11px] font-semibold px-2 py-1 rounded bg-neutral-100 hover:bg-neutral-200 text-neutral-700 transition-colors">PDF</a>''' if p.get('pdf') else ''

    return f"""
    <div class="bg-white border border-neutral-200 hover:border-neutral-400 rounded-xl p-4 flex flex-col justify-between transition-all hover:shadow-[0_2px_12px_rgba(0,0,0,0.03)] group">
        <div>
            <div class="flex items-center justify-between gap-2 mb-2.5">
                <span class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-neutral-900 text-white">{cat}</span>
                {top_badge}
            </div>
            <h4 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-neutral-600 line-clamp-2 leading-snug mb-2">
                <a href="posts/{slug}.html">{title}</a>
            </h4>
            <div class="text-[11px] text-neutral-500 flex items-center gap-1.5 mb-3">
                <span class="truncate max-w-[160px]">{org}</span>
                <span class="text-neutral-300">•</span>
                <span class="text-neutral-400 font-mono text-[10px]">{date}</span>
            </div>
        </div>
        <div class="pt-3 border-t border-neutral-100 flex items-center justify-between gap-2">
            <span class="text-[10px] font-semibold text-neutral-700 bg-neutral-50 border border-neutral-200 px-2 py-0.5 rounded truncate max-w-[120px]">{vac}</span>
            <div class="flex items-center gap-1.5">
                {pdf_btn}
                <a href="posts/{slug}.html" class="text-xs font-semibold text-neutral-900 bg-neutral-100 hover:bg-neutral-900 hover:text-white px-2.5 py-1 rounded transition-colors">Details &rarr;</a>
            </div>
        </div>
    </div>
    """

trending_cards_html = "".join([render_featured_card(p, "trend") for p in trending_posts[:6]])
closing_cards_html = "".join([render_featured_card(p, "close") for p in closing_posts[:6]])

# 3. Create frontend/index.html
index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bharat Job &mdash; Official Recruitment, Vacancies & Direct PDF Portal</title>
    <meta name="description" content="Minimalist, verified Indian government recruitment portal. Direct notification PDFs, vacancies, eligibility, and apply links for UPSC, SSC, Defence, Railways, Police, School Boards, and University Admissions.">
    
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}
        .pill-btn.active {{
            background-color: #171717;
            color: #ffffff;
            border-color: #171717;
        }}
    </style>
</head>
<body class="bg-white text-neutral-900 min-h-screen flex flex-col antialiased selection:bg-neutral-900 selection:text-white">

    <!-- Top Minimalist Navigation Header -->
    <header class="border-b border-neutral-200 bg-white/95 backdrop-blur sticky top-0 z-40">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <a href="index.html" class="flex items-center gap-2.5">
                <div class="w-8 h-8 rounded-lg bg-neutral-900 text-white flex items-center justify-center font-extrabold text-sm tracking-tight shadow-sm">
                    BJ
                </div>
                <div class="flex flex-col">
                    <span class="text-base font-bold text-neutral-900 tracking-tight leading-none">Bharat Job</span>
                    <span class="text-[10px] text-neutral-400 font-semibold tracking-wider uppercase mt-1">Official Portal</span>
                </div>
            </a>
            
            <div class="flex items-center gap-3">
                <span id="header-stats" class="hidden sm:inline-flex text-xs font-semibold px-2.5 py-1 rounded bg-neutral-100 text-neutral-600">
                    4,450+ Notifications &bull; 14,860+ Official PDFs
                </span>
                <a href="trending.html" class="text-xs font-semibold text-amber-700 hover:text-amber-900 px-2.5 py-1.5 rounded bg-amber-50 border border-amber-200 transition-colors">
                    🔥 Trending
                </a>
                <a href="closing-soon.html" class="text-xs font-semibold text-rose-700 hover:text-rose-900 px-2.5 py-1.5 rounded bg-rose-50 border border-rose-200 transition-colors">
                    ⏰ Closing Soon
                </a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" rel="noopener noreferrer" 
                   class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded border border-neutral-200 hover:bg-neutral-50 transition-colors flex items-center gap-1.5">
                    GitHub
                </a>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="flex-1 max-w-6xl mx-auto px-4 sm:px-6 py-8 w-full">
        
        <!-- Hero Header -->
        <div class="mb-8 text-center sm:text-left">
            <h1 class="text-3xl sm:text-4xl font-extrabold text-neutral-900 tracking-tight">
                Government Recruitment, Admissions & Boards
            </h1>
            <p class="text-neutral-500 text-sm mt-2 font-medium max-w-3xl">
                Direct access to official recruitment notifications, university admissions (CUET, NEET, JEE), state school boards (HBSE, CBSE, UP Board), admit cards, and verified PDFs.
            </p>
        </div>

        <!-- 1. Dedicated Showcase: 🔥 Trending Section -->
        <section class="mb-10 p-5 rounded-2xl bg-neutral-50/70 border border-neutral-200">
            <div class="flex items-center justify-between mb-4">
                <div class="flex items-center gap-2">
                    <span class="text-base font-bold text-neutral-900 flex items-center gap-1.5">
                        <span>🔥</span> Trending Notifications
                    </span>
                    <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-amber-100 text-amber-800">Hot Right Now</span>
                </div>
                <a href="trending.html" class="text-xs font-bold text-neutral-900 hover:text-neutral-600 transition-colors flex items-center gap-1">
                    <span>View All Trending ({len(trending_posts)})</span>
                    <span>&rarr;</span>
                </a>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
                {trending_cards_html}
            </div>
        </section>

        <!-- 2. Dedicated Showcase: ⏰ Closing Soon Section -->
        <section class="mb-12 p-5 rounded-2xl bg-neutral-50/70 border border-neutral-200">
            <div class="flex items-center justify-between mb-4">
                <div class="flex items-center gap-2">
                    <span class="text-base font-bold text-neutral-900 flex items-center gap-1.5">
                        <span>⏰</span> Closing Soon &bull; Last Date Reminder
                    </span>
                    <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-rose-100 text-rose-800">Ending Soon</span>
                </div>
                <a href="closing-soon.html" class="text-xs font-bold text-neutral-900 hover:text-neutral-600 transition-colors flex items-center gap-1">
                    <span>View All Closing Soon ({len(closing_posts)})</span>
                    <span>&rarr;</span>
                </a>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
                {closing_cards_html}
            </div>
        </section>

        <!-- 3. All Notifications Explorer with Pagination -->
        <section id="exploreSection" class="border-t border-neutral-200 pt-8">
            <div class="flex items-center justify-between mb-6">
                <div>
                    <h2 class="text-xl font-extrabold text-neutral-900 tracking-tight">Browse All Notifications</h2>
                    <p class="text-xs text-neutral-500 mt-0.5">Showing 24 recruitments per page for lightning fast performance</p>
                </div>
            </div>

            <!-- Search & Filter Controls -->
            <div class="flex flex-col sm:flex-row gap-3 items-stretch sm:items-center justify-between mb-6">
                <!-- Search Input -->
                <div class="relative flex-1">
                    <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-neutral-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                    </div>
                    <input type="text" id="searchInput" 
                           placeholder="Search by exam name, department, state board (e.g. UPSC, SSC, CUET, HBSE, Army)..." 
                           class="w-full pl-10 pr-4 py-2.5 text-xs sm:text-sm bg-white border border-neutral-200 rounded-lg focus:outline-none focus:border-neutral-900 transition-colors">
                </div>

                <!-- Dropdowns -->
                <div class="flex items-center gap-2">
                    <select id="statusFilter" class="px-3 py-2.5 text-xs font-semibold bg-white border border-neutral-200 rounded-lg focus:outline-none focus:border-neutral-900 transition-colors">
                        <option value="all">All Statuses</option>
                        <option value="Result Released">Result Released</option>
                        <option value="Admit Card">Admit Card</option>
                        <option value="Answer Key">Answer Key</option>
                        <option value="Apply">Apply Online</option>
                    </select>

                    <select id="sortFilter" class="px-3 py-2.5 text-xs font-semibold bg-white border border-neutral-200 rounded-lg focus:outline-none focus:border-neutral-900 transition-colors">
                        <option value="default">Default Order</option>
                        <option value="title-asc">Title (A &rarr; Z)</option>
                        <option value="category">By Category</option>
                    </select>
                </div>
            </div>

            <!-- Category Filter Pills -->
            <div class="flex items-center gap-2 overflow-x-auto pb-3 mb-6 no-scrollbar text-xs font-semibold">
                <button class="pill-btn active px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="all">
                    All (<span id="count-all">4453</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="admission">
                    🏫 University Admissions (<span id="count-admission">472</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="school_board">
                    🎓 School Boards &bull; HBSE/CBSE (<span id="count-school_board">162</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="banking">
                    🏦 Banking &bull; SBI/IBPS (<span id="count-banking">296</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="upsc">
                    🏛️ UPSC (<span id="count-upsc">131</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="ssc">
                    🏢 SSC (<span id="count-ssc">425</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="railways">
                    🚆 Railways (<span id="count-railways">175</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="defence">
                    🎖️ Defence &bull; Army/Navy/IAF (<span id="count-defence">272</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="outsourcing">
                    🏢 Outsourcing &bull; Anganwadi (<span id="count-outsourcing">26</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="syllabus">
                    📜 Exam Syllabus (<span id="count-syllabus">55</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="important">
                    📑 Scholarships &bull; CCC (<span id="count-important">31</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="results">
                    📊 Results (<span id="count-results">71</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="admit_cards">
                    🎟️ Admit Cards (<span id="count-admit_cards">118</span>)
                </button>
                <button class="pill-btn px-3.5 py-1.5 rounded-full border border-neutral-200 bg-white text-neutral-700 whitespace-nowrap hover:border-neutral-400 transition-colors" data-category="answer_keys">
                    🔑 Answer Keys (<span id="count-answer_keys">13</span>)
                </button>
            </div>

            <!-- Result Count & Pagination Summary -->
            <div class="flex items-center justify-between text-xs text-neutral-500 font-medium mb-4">
                <span id="results-count">Showing 1&ndash;24 of 4,453 notifications</span>
                <span class="text-neutral-400">Click any card to open its dedicated page</span>
            </div>

            <!-- Job Cards Grid (24 items max per page) -->
            <div id="jobsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                <div class="col-span-full py-12 text-center text-neutral-400 text-sm">
                    Loading notifications...
                </div>
            </div>

            <!-- Pagination Bar -->
            <div id="paginationBar" class="flex flex-wrap items-center justify-center gap-2 mt-8 pt-6 border-t border-neutral-100">
                <!-- Injected via JavaScript -->
            </div>

            <!-- No Results State -->
            <div id="noResults" class="hidden py-16 text-center">
                <h3 class="text-sm font-bold text-neutral-900 mb-1">No matching notifications found</h3>
                <p class="text-xs text-neutral-500">Try modifying your search query or selecting a different category filter.</p>
            </div>
        </section>

    </main>

    <!-- Minimalist Footer -->
    <footer class="border-t border-neutral-200 bg-neutral-50 py-8 mt-auto">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500">
            <div>
                <span class="font-bold text-neutral-800">Bharat Job Portal</span> &mdash; Minimalist open-access recruitment index with 4,453 posts and 14,860+ verified PDF links.
            </div>
            <div class="flex items-center gap-4">
                <a href="index.html" class="hover:text-neutral-900 transition-colors font-medium">Home</a>
                <a href="trending.html" class="hover:text-neutral-900 transition-colors font-medium">Trending</a>
                <a href="closing-soon.html" class="hover:text-neutral-900 transition-colors font-medium">Closing Soon</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-neutral-900 transition-colors font-medium">GitHub Repository</a>
            </div>
        </div>
    </footer>

    <!-- Scripts -->
    <script src="data.js"></script>
    <script src="app.js"></script>
</body>
</html>
"""

with open(os.path.join(FRONTEND_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(index_html)
print("[OK] frontend/index.html generated.")

# 4. Create frontend/trending.html
def make_standalone_page(page_title, subtitle, filter_flag, out_name):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title} &mdash; Bharat Job</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}
    </style>
</head>
<body class="bg-white text-neutral-900 min-h-screen flex flex-col antialiased selection:bg-neutral-900 selection:text-white">

    <header class="border-b border-neutral-200 bg-white/95 backdrop-blur sticky top-0 z-40">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <a href="index.html" class="flex items-center gap-2.5">
                <div class="w-8 h-8 rounded-lg bg-neutral-900 text-white flex items-center justify-center font-extrabold text-sm tracking-tight shadow-sm">BJ</div>
                <div class="flex flex-col">
                    <span class="text-base font-bold text-neutral-900 tracking-tight leading-none">Bharat Job</span>
                    <span class="text-[10px] text-neutral-400 font-semibold tracking-wider uppercase mt-1">Official Portal</span>
                </div>
            </a>
            <div class="flex items-center gap-3">
                <a href="index.html" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded hover:bg-neutral-100 transition-colors flex items-center gap-1.5">
                    &larr; All Recruitments
                </a>
            </div>
        </div>
    </header>

    <main class="flex-1 max-w-6xl mx-auto px-4 sm:px-6 py-8 w-full">
        <!-- Breadcrumb -->
        <nav class="flex items-center gap-1.5 text-xs text-neutral-400 mb-5 font-medium">
            <a href="index.html" class="hover:text-neutral-900 transition-colors">Home</a>
            <span>/</span>
            <span class="text-neutral-900 font-semibold">{page_title}</span>
        </nav>

        <div class="mb-6">
            <h1 class="text-2xl sm:text-3xl font-extrabold text-neutral-900 tracking-tight">{page_title}</h1>
            <p class="text-neutral-500 text-xs sm:text-sm mt-1">{subtitle}</p>
        </div>

        <div class="flex items-center justify-between text-xs text-neutral-500 font-medium mb-4">
            <span id="pageCount">Loading...</span>
        </div>

        <div id="cardsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            <!-- Dynamic Cards -->
        </div>

        <div id="pageNav" class="flex items-center justify-center gap-2 mt-8 pt-6 border-t border-neutral-100">
            <!-- Pagination -->
        </div>
    </main>

    <footer class="border-t border-neutral-200 bg-neutral-50 py-6 mt-auto">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 flex items-center justify-between text-xs text-neutral-500">
            <div><span class="font-bold text-neutral-800">Bharat Job Portal</span> &mdash; Verified Government Data.</div>
            <a href="index.html" class="hover:text-neutral-900">Home</a>
        </div>
    </footer>

    <script src="data.js"></script>
    <script>
        (function() {{
            const filterKey = "{filter_flag}";
            const allItems = (window.BHARAT_JOBS || []).filter(j => j[filterKey]);
            let currentPage = 1;
            const pageSize = 24;

            function render() {{
                const totalPages = Math.ceil(allItems.length / pageSize) || 1;
                const start = (currentPage - 1) * pageSize;
                const pageItems = allItems.slice(start, start + pageSize);

                document.getElementById('pageCount').textContent = `Showing ${{start + 1}}–${{Math.min(start + pageSize, allItems.length)}} of ${{allItems.length}} notifications`;

                const grid = document.getElementById('cardsGrid');
                grid.innerHTML = pageItems.map(j => `
                    <div class="bg-white border border-neutral-200 hover:border-neutral-400 rounded-xl p-5 flex flex-col justify-between transition-all hover:shadow-[0_2px_12px_rgba(0,0,0,0.03)] group">
                        <div>
                            <div class="flex items-center justify-between gap-2 mb-3">
                                <span class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-neutral-900 text-white">${{j.cat.toUpperCase()}}</span>
                                <span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-neutral-100 text-neutral-700">${{j.status}}</span>
                            </div>
                            <h3 class="text-sm font-bold text-neutral-900 group-hover:text-neutral-700 line-clamp-2 leading-snug mb-2">
                                <a href="posts/${{j.id}}.html">${{j.title}}</a>
                            </h3>
                            <div class="flex items-center gap-1.5 text-xs text-neutral-500 mb-3">
                                <span class="truncate max-w-[180px]">${{j.org}}</span>
                                <span class="text-neutral-300">•</span>
                                <span class="text-[11px] font-mono text-neutral-400">${{j.date}}</span>
                            </div>
                        </div>
                        <div class="pt-4 border-t border-neutral-100 flex items-center justify-between gap-2">
                            <span class="text-[11px] font-semibold text-neutral-800 bg-neutral-50 border border-neutral-200 px-2 py-1 rounded truncate max-w-[130px]">${{j.vac}}</span>
                            <div class="flex items-center gap-1.5">
                                ${{j.pdf ? `<a href="${{j.pdf}}" target="_blank" class="text-[11px] font-semibold px-2 py-1 rounded bg-neutral-100 text-neutral-700 hover:bg-neutral-200">PDF</a>` : ''}}
                                <a href="posts/${{j.id}}.html" class="text-xs font-semibold text-neutral-900 bg-neutral-100 hover:bg-neutral-900 hover:text-white px-3 py-1.5 rounded-lg transition-colors">Details &rarr;</a>
                            </div>
                        </div>
                    </div>
                `).join('');

                // Render page nav
                const nav = document.getElementById('pageNav');
                if (totalPages <= 1) {{
                    nav.innerHTML = '';
                    return;
                }}
                let btns = '';
                if (currentPage > 1) {{
                    btns += `<button onclick="goPage(${{currentPage - 1}})" class="px-3 py-1.5 text-xs font-semibold rounded border border-neutral-200 bg-white hover:bg-neutral-50">&larr; Prev</button>`;
                }}
                btns += `<span class="px-3 py-1.5 text-xs font-bold text-neutral-700 bg-neutral-100 rounded">Page ${{currentPage}} of ${{totalPages}}</span>`;
                if (currentPage < totalPages) {{
                    btns += `<button onclick="goPage(${{currentPage + 1}})" class="px-3 py-1.5 text-xs font-semibold rounded border border-neutral-200 bg-white hover:bg-neutral-50">Next &rarr;</button>`;
                }}
                nav.innerHTML = btns;
            }}

            window.goPage = function(p) {{
                currentPage = p;
                render();
                window.scrollTo({{ top: 0, behavior: 'smooth' }});
            }};

            render();
        }})();
    </script>
</body>
</html>
"""

with open(os.path.join(FRONTEND_DIR, "trending.html"), "w", encoding="utf-8") as f:
    f.write(make_standalone_page("🔥 Trending Notifications", "All most-viewed and high-priority national recruitment notices", "trend", "trending.html"))
print("[OK] frontend/trending.html generated.")

with open(os.path.join(FRONTEND_DIR, "closing-soon.html"), "w", encoding="utf-8") as f:
    f.write(make_standalone_page("⏰ Closing Soon &bull; Last Date Alert", "All application forms and recruitment notices ending in the next few days", "close", "closing-soon.html"))
print("[OK] frontend/closing-soon.html generated.")
