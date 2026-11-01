import sys
import os
sys.path.insert(0, os.path.abspath("."))
from scraper.parser import resolve_org_and_meta
import json
import re

FRONTEND_DIR = os.path.abspath('frontend')
DATA_DIR = os.path.abspath('data')

# Load sarkari order
with open(os.path.join(FRONTEND_DIR, 'sarkari_order.js'), 'r', encoding='utf-8') as f:
    c = f.read()
idx = c.find('{')
end_idx = c.rfind('}')
sarkari_order = json.loads(c[idx:end_idx+1])

# Load home_data for rich metadata
with open(os.path.join(FRONTEND_DIR, 'home_data.js'), 'r', encoding='utf-8') as f:
    c = f.read()
idx = c.find('[')
end_idx = c.rfind(']')
home_items = json.loads(c[idx:end_idx+1])
posts_map = {it.get('slug') or it.get('id'): it for it in home_items}

# Also load data.js to enrich any missing metadata or extra items
with open(os.path.join(FRONTEND_DIR, 'data.js'), 'r', encoding='utf-8') as f:
    c = f.read()
idx = c.find('[')
end_idx = c.rfind(']')
data_items = json.loads(c[idx:end_idx+1])
for it in data_items:
    slug = it.get('slug') or it.get('id')
    if slug and slug not in posts_map:
        posts_map[slug] = it

# Header HTML template
HEADER_HTML = '''    <!-- Header -->
    <header class="sticky top-0 z-50 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-b border-neutral-200/80 dark:border-slate-800 transition-colors">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-4">
            <a href="index.html" class="flex items-center gap-2.5 shrink-0">
                <img src="assets/logo-default.svg?v=7" alt="RozgarOne" class="w-9 h-9 rounded-xl shadow-xs object-contain" onerror="this.src='data:image/svg+xml,%3Csvg xmlns=\\'http://www.w3.org/2000/svg\\' viewBox=\\'0 0 40 40\\'%3E%3Crect width=\\'40\\' height=\\'40\\' rx=\\'8\\' fill=\\'%232563eb\\'/%3E%3Ctext x=\\'50%25\\' y=\\'55%25\\' dominant-baseline=\\'middle\\' text-anchor=\\'middle\\' fill=\\'white\\' font-size=\\'20\\' font-weight=\\'bold\\'%3ER1%3C/text%3E%3C/svg%3E'">
                <div class="flex flex-col">
                    <span class="text-base font-black tracking-tight text-neutral-900 dark:text-white leading-none">Rozgar<span class="text-blue-600">One</span></span>
                    <span class="text-[9px] font-bold text-neutral-400 dark:text-neutral-500 tracking-wider uppercase mt-0.5">Govt Jobs &amp; Forms</span>
                </div>
            </a>

            <!-- Desktop Nav -->
            <nav class="hidden md:flex items-center gap-1 text-xs font-semibold text-neutral-600 dark:text-neutral-300">
                <a href="index.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Home</a>
                <a href="latest-jobs.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Jobs</a>
                <a href="admit-card.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Admit Card</a>
                <a href="results.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Results</a>
                <a href="answer-key.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Answer Key</a>
                <a href="admission.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Admission</a>
                <a href="documents.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Documents</a>
                <a href="10th-pass-jobs.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">10th &amp; ITI</a>
                <a href="outsourcing-jobs.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Outsourcing</a>
                <a href="syllabus.html" class="px-3 py-1.5 rounded-lg hover:text-neutral-900 dark:hover:text-white hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Syllabus</a>
            </nav>

            <!-- Actions -->
            <div class="flex items-center gap-2">
                <button id="themeToggleBtn" onclick="toggleRozgarTheme()" aria-label="Toggle Theme" class="p-2 rounded-xl border border-neutral-200 dark:border-slate-800 text-neutral-600 dark:text-neutral-300 hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">
                    <svg class="w-4 h-4 hidden dark:block text-amber-400" fill="currentColor" viewBox="0 0 20 20"><path d="M10 2a1 1 0 011 1v1a1 1 0 11-2 0V3a1 1 0 011-1zm4 8a4 4 0 11-8 0 4 4 0 018 0zm-.464 4.95l.707.707a1 1 0 001.414-1.414l-.707-.707a1 1 0 00-1.414 1.414zm2.12-10.607a1 1 0 010 1.414l-.706.707a1 1 0 11-1.414-1.414l.707-.707a1 1 0 011.414 0zM17 11a1 1 0 100-2h-1a1 1 0 100 2h1zm-7 4a1 1 0 011 1v1a1 1 0 11-2 0v-1a1 1 0 011-1zM5.05 6.464A1 1 0 106.465 5.05l-.708-.707a1 1 0 00-1.414 1.414l.707.707zm1.414 8.486l-.707.707a1 1 0 01-1.414-1.414l.707-.707a1 1 0 011.414 1.414zM4 11a1 1 0 100-2H3a1 1 0 000 2h1z"/></svg>
                    <svg class="w-4 h-4 block dark:hidden text-neutral-700" fill="currentColor" viewBox="0 0 20 20"><path d="M17.293 13.293A8 8 0 016.707 2.707a8.001 8.001 0 1010.586 10.586z"/></svg>
                </button>
                <a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="hidden sm:inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold transition-colors shadow-2xs">
                    Telegram
                </a>
                <a href="index.html" class="inline-flex md:hidden text-xs font-bold text-neutral-600 dark:text-neutral-300 hover:text-blue-600 px-2 py-1">&larr; Home</a>
            </div>
        </div>
    </header>'''

# Footer HTML template
FOOTER_HTML = '''    <!-- Footer -->
    <footer class="border-t border-neutral-200 dark:border-slate-800 bg-white dark:bg-slate-900 py-8 mt-auto">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500">
            <div>
                <strong class="font-bold text-neutral-800 dark:text-neutral-200">RozgarOne Portal</strong> &mdash; 100% Verified Government Data, Exam Alerts &amp; Free Services.
            </div>
            <div class="flex items-center gap-4">
                <a href="index.html" class="hover:text-blue-600 font-medium">Home</a>
                <a href="documents.html" class="hover:text-blue-600 font-medium">Documents</a>
                <a href="admission.html" class="hover:text-blue-600 font-medium">Admission</a>
                <a href="10th-pass-jobs.html" class="hover:text-blue-600 font-medium">10th &amp; ITI</a>
                <a href="outsourcing-jobs.html" class="hover:text-blue-600 font-medium">Outsourcing</a>
                <a href="syllabus.html" class="hover:text-blue-600 font-medium">Syllabus</a>
            </div>
        </div>
    </footer>

    <script src="playzora-promo.js?v=1"></script>
    <script type="module" src="firebase-init.js"></script>
    <script src="bulletin-bar.js?v=1"></script>
    <script src="/affiliate_books.js?v=SYNC_2026_EXAM" defer></script>
    <script src="/assets/ai-chat.js?v=26_fix_post_date_deadline" defer></script>
</body>
</html>'''

# Configurations for the 5 categories
CATEGORY_CONFIGS = [
    {
        'key': 'documents',
        'filename': 'documents.html',
        'title': 'Official Documents & Certificate Services 2026 | RozgarOne',
        'meta_desc': 'Apply online for NIELIT CCC, Aadhar correction, Caste/Income/Domicile certificates, Voter ID services, and land records online.',
        'heading': 'Documents & Citizen Services',
        'icon': '📄',
        'subtitle': 'Verified government portals for certificates, scholarships, correction services & citizen ID forms.',
        'badge_text': 'Verified Citizen Services',
        'default_status': 'Active Service',
        'action_label': 'Apply / Access'
    },
    {
        'key': 'admission',
        'filename': 'admission.html',
        'title': 'College Admission & Entrance Exams 2026 | RozgarOne',
        'meta_desc': 'Find verified admission notifications, online forms, counseling dates for UGC NET, CLAT, JEE Mains, Polytechnic & ITI.',
        'heading': 'College Admission & Entrance Exams 2026',
        'icon': '🎓',
        'subtitle': 'All national and state university admissions, entrance tests, counselling rounds & spot admissions.',
        'badge_text': 'Verified Admissions',
        'default_status': 'Application Open',
        'action_label': 'Apply'
    },
    {
        'key': 'tenth_iti_jobs',
        'filename': '10th-pass-jobs.html',
        'title': '10th Pass & ITI Government Jobs 2026 | Matriculation Sarkari Naukri | RozgarOne',
        'meta_desc': 'Verified 10th pass, matriculation, and ITI government job vacancies in Railway, Police, SSC, Defence, and State Boards.',
        'heading': '10th Pass & ITI Government Jobs 2026',
        'icon': '🎒',
        'subtitle': 'Verified recruitments for 10th pass, 12th pass, apprentice and ITI candidates across India.',
        'badge_text': 'Active Matric & ITI Jobs',
        'default_status': 'Application Open',
        'action_label': 'Apply'
    },
    {
        'key': 'outsourcing_jobs',
        'filename': 'outsourcing-jobs.html',
        'title': 'Outsourcing & Contractual Vacancies 2026 | RozgarOne',
        'meta_desc': 'District-wise ECCE educator posts, contractual government assistants, municipal outsourcing jobs, and project staff.',
        'heading': 'Outsourcing & Contractual Vacancies 2026',
        'icon': '🏢',
        'subtitle': 'State district samvida posts, ECCE educators, municipal staff & government contractual recruitments.',
        'badge_text': 'Verified Contractual Posts',
        'default_status': 'Application Open',
        'action_label': 'Apply'
    },
    {
        'key': 'syllabus',
        'filename': 'syllabus.html',
        'title': 'Official Exam Syllabus & Test Patterns 2026 | RozgarOne',
        'meta_desc': 'Download official exam syllabus PDF, topic-wise marks distribution, exam schemes, and negative marking patterns.',
        'heading': 'Official Exam Syllabus & Test Patterns 2026',
        'icon': '📚',
        'subtitle': 'Direct PDF download links, latest revised exam patterns, topic weightage & selection schemes.',
        'badge_text': 'Official Exam Schemes',
        'default_status': 'Syllabus PDF Active',
        'action_label': 'View Syllabus'
    }
]

def make_card_html(item, category_key, default_status, action_label):
    slug = item.get('slug') or item.get('id')
    title = item.get('title') or item.get('short_title') or 'Government Notification'
    raw_org = item.get('organization') or item.get('org')
    raw_vac = item.get('vacancies') or item.get('vac') or item.get('total_vacancies')
    org, vac, _ = resolve_org_and_meta(slug, title, category_key, raw_org, raw_vac, '')
    status = item.get('status') or default_status
    raw_dl = item.get('deadline_display') or item.get('date') or 'Active'
    deadline = ('Ongoing Service' if category_key == 'documents' else 'Active') if (not raw_dl or raw_dl.lower() in ['not available', 'n/a', 'na', 'none']) else raw_dl
    apply_url = item.get('apply_url') or f'posts/{slug}.html'
    search_data = f"{title} {org}".lower()

    # Color themes per category
    badge_color = "bg-emerald-50 text-emerald-700 dark:bg-emerald-950/40 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-800"
    if 'closed' in status.lower() or 'expired' in status.lower():
        badge_color = "bg-neutral-100 text-neutral-500 border border-neutral-200"

    return f'''        <div class="category-card bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 hover:border-blue-500 rounded-2xl p-5 hover:shadow-md transition-all flex flex-col justify-between group" data-search="{search_data}">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-bold text-neutral-400 dark:text-neutral-500 uppercase tracking-wider truncate max-w-[190px]">{org}</span>
                    <span class="px-2.5 py-0.5 rounded-full text-[10px] font-bold {badge_color}">
                        {status}
                    </span>
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug mb-3">
                    <a href="posts/{slug}.html">{title}</a>
                </h3>
                <div class="flex flex-wrap items-center gap-1.5 mb-4 text-[10px] font-semibold">
                    <span class="bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 px-2.5 py-0.5 rounded-md font-bold">{vac}</span>
                    <span class="bg-neutral-100 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 px-2 py-0.5 rounded-md truncate max-w-[190px]">Online Verified</span>
                </div>
            </div>
            <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 font-medium font-mono">
                    <svg class="w-3.5 h-3.5 text-blue-500 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    <span class="truncate max-w-[140px]">{deadline}</span>
                </div>
                <div class="flex items-center gap-2">
                    <a href="{apply_url}" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs transition-colors shadow-2xs">
                        {action_label} &rarr;
                    </a>
                    <a href="posts/{slug}.html" class="px-2.5 py-1.5 rounded-xl bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-neutral-700 dark:text-neutral-300 font-semibold text-xs transition-colors">
                        Details
                    </a>
                </div>
            </div>
        </div>'''

for cfg in CATEGORY_CONFIGS:
    key = cfg['key']
    filename = cfg['filename']
    filepath = os.path.join(FRONTEND_DIR, filename)

    # Collect items in exact order
    slugs = sarkari_order.get(key, [])
    items_to_render = []
    seen = set()

    for s in slugs:
        if s in posts_map and s not in seen:
            items_to_render.append(posts_map[s])
            seen.add(s)

    # Also pull extra matching items from data.js
    for it in data_items:
        s = it.get('slug') or it.get('id')
        cat = (it.get('cat') or it.get('category') or '').lower()
        if not s or s in seen:
            continue
        if key == 'documents' and ('document' in cat or 'important' in cat or 'scheme' in cat):
            items_to_render.append(it)
            seen.add(s)
        elif key == 'admission' and ('admission' in cat or 'counseling' in cat or 'entrance' in cat):
            items_to_render.append(it)
            seen.add(s)
        elif key == 'tenth_iti_jobs' and ('10th' in cat or 'iti' in cat or 'matric' in str(it.get('qualification', '')).lower()):
            items_to_render.append(it)
            seen.add(s)
        elif key == 'outsourcing_jobs' and ('outsourc' in cat or 'contract' in cat):
            items_to_render.append(it)
            seen.add(s)
        elif key == 'syllabus' and ('syllabus' in cat or 'exam_pattern' in cat):
            items_to_render.append(it)
            seen.add(s)

    cards_html = [make_card_html(it, key, cfg['default_status'], cfg['action_label']) for it in items_to_render]
    cards_str = '\n'.join(cards_html)
    total_count = len(cards_html)

    page_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{cfg['title']}</title>
    <meta name="description" content="{cfg['meta_desc']}">
    <link rel="canonical" href="https://rozgarone.online/{filename}">
    <meta name="robots" content="index, follow">

    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:title" content="{cfg['title']}">
    <meta property="og:description" content="{cfg['meta_desc']}">
    <meta property="og:url" content="https://rozgarone.online/{filename}">
    <meta property="og:site_name" content="RozgarOne">

    <!-- Dark Mode Anti-Flicker -->
    <script>
        (function() {{
            var t = localStorage.getItem('rozgar_theme');
            if (t === 'dark') document.documentElement.classList.add('dark');
            else document.documentElement.classList.remove('dark');
        }})();
    </script>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>tailwind.config = {{ darkMode: 'class' }};</script>
    <link rel="stylesheet" href="assets/dark-mode.css">
    <script src="assets/theme.js" defer></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}</style>
</head>
<body class="bg-neutral-50 dark:bg-slate-950 text-neutral-900 dark:text-neutral-100 min-h-screen flex flex-col antialiased selection:bg-blue-500 selection:text-white transition-colors duration-200">

{HEADER_HTML}

    <!-- Main Container -->
    <main class="max-w-[1400px] mx-auto px-4 sm:px-6 py-8 w-full flex-1">
        
        <!-- Breadcrumbs -->
        <nav class="flex items-center gap-2 text-xs text-neutral-400 mb-4 font-medium">
            <a href="index.html" class="hover:text-neutral-900 dark:hover:text-white transition-colors">Home</a>
            <span>/</span>
            <span class="text-blue-600 font-bold">{cfg['heading']}</span>
        </nav>

        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6 pb-6 border-b border-neutral-200 dark:border-slate-800">
            <div>
                <h1 class="text-2xl sm:text-3xl font-black text-neutral-900 dark:text-neutral-100 tracking-tight flex items-center gap-2.5">
                    <span>{cfg['icon']}</span> <span>{cfg['heading']}</span>
                </h1>
                <p class="text-xs sm:text-sm text-neutral-500 dark:text-neutral-400 mt-1">
                    {cfg['subtitle']}
                </p>
            </div>
            <div class="flex items-center gap-2">
                <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-emerald-50 text-emerald-700 border border-emerald-200/60 dark:bg-emerald-950/40 dark:text-emerald-400">
                    <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                    {cfg['badge_text']}
                </span>
            </div>
        </div>

        <!-- Candidate Advisory -->
        <div class="p-4 bg-blue-50/60 dark:bg-slate-900 border border-blue-100 dark:border-slate-800 rounded-2xl text-xs text-slate-600 dark:text-slate-300 leading-relaxed mb-6 flex items-start gap-3">
            <span class="text-base shrink-0">📢</span>
            <div>
                <strong class="font-bold text-slate-800 dark:text-white">Official Verification Advisory:</strong>
                All notices and services listed below are actively verified from official state portals and official gazettes. Candidates must verify all guidelines, eligibility conditions, and certificates before final submission.
            </div>
        </div>

        <!-- Search & Counter Bar -->
        <div class="flex flex-col sm:flex-row items-center justify-between gap-3 mb-6 bg-white dark:bg-slate-900 p-3 rounded-2xl border border-neutral-200/80 dark:border-slate-800">
            <div class="relative w-full sm:w-80">
                <input type="text" id="categorySearchInput" placeholder="Search notices by keyword or org..." class="w-full bg-neutral-100 dark:bg-slate-800/80 border border-neutral-200 dark:border-slate-700 rounded-xl px-3.5 py-2 text-xs text-neutral-900 dark:text-white placeholder-neutral-400 focus:outline-none focus:border-blue-500">
            </div>
            <div class="text-xs font-bold text-neutral-500 dark:text-neutral-400 px-2" id="categoryCountBadge">
                Showing {total_count} Notices
            </div>
        </div>

        <!-- 100% Pre-rendered Static Cards Grid (Zero Blank Screen Risk on Mobile) -->
        <div id="categoryGridContainer" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
{cards_str}
        </div>

    </main>

    <!-- Instant Search & DOM Filter Script -->
    <script>
        (function() {{
            const searchInput = document.getElementById('categorySearchInput');
            const cards = document.querySelectorAll('.category-card');
            const countBadge = document.getElementById('categoryCountBadge');
            const total = {total_count};

            if (searchInput) {{
                searchInput.addEventListener('input', function() {{
                    const q = searchInput.value.toLowerCase().trim();
                    let visible = 0;

                    cards.forEach(card => {{
                        const data = card.getAttribute('data-search') || '';
                        if (!q || data.includes(q)) {{
                            card.style.display = 'flex';
                            visible++;
                        }} else {{
                            card.style.display = 'none';
                        }}
                    }});

                    if (countBadge) {{
                        countBadge.textContent = 'Showing ' + visible + ' of ' + total + ' Notices';
                    }}

                    let noMsg = document.getElementById('noResultsCategory');
                    if (visible === 0) {{
                        if (!noMsg) {{
                            const container = document.getElementById('categoryGridContainer');
                            const div = document.createElement('div');
                            div.id = 'noResultsCategory';
                            div.className = 'col-span-full py-16 text-center text-neutral-400 text-xs bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 rounded-2xl p-6';
                            div.textContent = 'No announcements found matching your search.';
                            container.appendChild(div);
                        }} else {{
                            noMsg.style.display = 'block';
                        }}
                    }} else if (noMsg) {{
                        noMsg.style.display = 'none';
                    }}
                }});
            }}
        }})();
    </script>

{FOOTER_HTML}
'''

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(page_html)

    print(f"[OK] Generated {filename} with {total_count} pre-rendered cards.")

print("\nAll 5 dedicated category pages generated successfully!")
