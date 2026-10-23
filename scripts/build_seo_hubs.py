import os, json

HUBS = [
    {
        "filename": "latest-jobs.html",
        "title": "Latest Government Jobs 2026 — Active Sarkari Naukri Notifications — RozgarOne",
        "h1": "Latest Government Jobs 2026",
        "desc": "Explore verified active government recruitment notifications for 2026 across central & state departments with official application links.",
        "icon": "📋",
        "filter_code": "return !j.is_expired && j.cat !== 'results' && j.cat !== 'admit_cards';"
    },
    {
        "filename": "10th-pass-jobs.html",
        "title": "10th Pass Government Jobs 2026 — Matriculation Sarkari Naukri — RozgarOne",
        "h1": "10th Pass Government Jobs 2026",
        "desc": "Find verified 10th pass / matriculation government job vacancies in Railway, Police, Defence, Post Office, and State Boards.",
        "icon": "🎒",
        "filter_code": "return !j.is_expired && ((j.qualification || '').toLowerCase().includes('10th') || (j.qualification || '').toLowerCase().includes('matric'));"
    },
    {
        "filename": "12th-pass-jobs.html",
        "title": "12th Pass Government Jobs 2026 — 10+2 Intermediate Vacancies — RozgarOne",
        "h1": "12th Pass Government Jobs 2026",
        "desc": "Check latest 12th pass government jobs in SSC CHSL, Railway NTPC, Defence Agniveer, Police Constable, and Clerk recruitments.",
        "icon": "🎓",
        "filter_code": "return !j.is_expired && ((j.qualification || '').toLowerCase().includes('12th') || (j.qualification || '').toLowerCase().includes('10+2') || (j.qualification || '').toLowerCase().includes('inter'));"
    },
    {
        "filename": "graduate-jobs.html",
        "title": "Graduate Government Jobs 2026 — Degree Holder Sarkari Naukri — RozgarOne",
        "h1": "Graduate Government Jobs 2026",
        "desc": "Discover verified government vacancies for Degree Holders (BA, B.Sc, B.Com, B.Tech, LLB) in UPSC, SSC CGL, Banking, and State PSCs.",
        "icon": "🏛️",
        "filter_code": "return !j.is_expired && ((j.qualification || '').toLowerCase().includes('graduate') || (j.qualification || '').toLowerCase().includes('degree') || (j.qualification || '').toLowerCase().includes('b.tech'));"
    },
    {
        "filename": "railway-jobs.html",
        "title": "Railway Recruitment 2026 — RRB & RRC NTPC, ALP, Group D, Station Master — RozgarOne",
        "h1": "Railway Recruitment 2026 (RRB / RRC)",
        "desc": "Latest Indian Railways RRB recruitment notifications 2026 for Station Master, NTPC, Paramedical, ALP, and Technician posts.",
        "icon": "🚆",
        "filter_code": "return (j.cat === 'railways' || (j.title || '').toLowerCase().includes('railway') || (j.title || '').toLowerCase().includes('rrb'));"
    },
    {
        "filename": "ssc-jobs.html",
        "title": "SSC Recruitment 2026 — CGL, CHSL, MTS, GD, Steno Online Forms — RozgarOne",
        "h1": "Staff Selection Commission (SSC) Jobs 2026",
        "desc": "Track all official Staff Selection Commission (SSC) notifications 2026 including CGL, CHSL, GD Constable, MTS, and CPO SI.",
        "icon": "🏢",
        "filter_code": "return (j.cat === 'ssc' || (j.title || '').toLowerCase().includes('ssc'));"
    },
    {
        "filename": "banking-jobs.html",
        "title": "Bank Jobs 2026 — SBI, IBPS, RBI, PNB PO & Clerk Recruitment — RozgarOne",
        "h1": "Banking Sector Recruitment 2026",
        "desc": "Explore verified public sector bank vacancies 2026 for Probationary Officers (PO), Clerks, Specialist Officers (SO) across SBI, IBPS & RBI.",
        "icon": "🏦",
        "filter_code": "return (j.cat === 'banking' || (j.title || '').toLowerCase().includes('bank') || (j.title || '').toLowerCase().includes('ibps') || (j.title || '').toLowerCase().includes('sbi'));"
    },
    {
        "filename": "haryana-jobs.html",
        "title": "Haryana Government Jobs 2026 — HSSC & HPSC Recruitment Portal — RozgarOne",
        "h1": "Haryana Government Jobs 2026",
        "desc": "Complete verified directory of Haryana Public Service Commission (HPSC) and Haryana Staff Selection Commission (HSSC) notifications.",
        "icon": "🌾",
        "filter_code": "return ((j.state || '').toLowerCase() === 'haryana' || (j.title || '').toLowerCase().includes('haryana') || (j.title || '').toLowerCase().includes('hpsc') || (j.title || '').toLowerCase().includes('hssc'));"
    }
]

def generate_hub_html(hub):
    fn = hub['filename']
    canonical = f"https://rozgarone.web.app/{fn}"
    
    cat_badge = "${(j.category_id || j.cat || 'GOVT').toUpperCase()}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{hub['title']}</title>
    <meta name="description" content="{hub['desc']}">
    <link rel="canonical" href="{canonical}">
    <meta name="robots" content="index, follow">

    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:title" content="{hub['title']}">
    <meta property="og:description" content="{hub['desc']}">
    <meta property="og:url" content="{canonical}">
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

    <!-- Schema.org Breadcrumbs -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "https://rozgarone.web.app/"
        }},
        {{
          "@type": "ListItem",
          "position": 2,
          "name": "{hub['h1']}",
          "item": "{canonical}"
        }}
      ]
    }}
    </script>
</head>
<body class="bg-[#f8fafc] dark:bg-[#0b1120] text-neutral-900 dark:text-neutral-100 antialiased min-h-screen flex flex-col">

    <!-- Top Navigation Header -->
    <header class="bg-white dark:bg-[#0f172a] border-b border-neutral-200 dark:border-slate-800 sticky top-0 z-50">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-9 h-9 rounded-xl shadow-xs">
                    <span class="text-lg font-black tracking-tight text-slate-900 dark:text-white hidden sm:inline">Rozgar<span class="text-blue-600">One</span></span>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs sm:text-sm font-semibold">
                    <a href="index.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">All Jobs</a>
                    <a href="latest-jobs.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Latest Jobs</a>
                    <a href="admit-card.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Admit Card</a>
                    <a href="results.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Results</a>
                    <a href="answer-key.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors">Answer Key</a>
                    <a href="prep.html" class="text-neutral-600 dark:text-neutral-300 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1 font-bold text-indigo-600">🎯 Prep Zone</a>
                </nav>
            </div>
            <div class="flex items-center gap-2">
                <button id="themeToggleBtn" onclick="toggleTheme()" data-theme-toggle class="w-8 h-8 sm:w-9 sm:h-9 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 flex items-center justify-center transition-colors shrink-0 shadow-2xs cursor-pointer" aria-label="Toggle Dark Mode" title="Toggle Dark/Light Mode">
                    <span class="theme-icon-moon inline-block">🌙</span>
                    <span class="theme-icon-sun hidden">☀️</span>
                </button>
                <a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="bg-[#0088cc] hover:bg-[#0077b5] text-white font-extrabold px-2.5 py-1.5 rounded-xl text-xs flex items-center gap-1 shadow-xs transition-transform active:scale-95 shrink-0"><span>✈️</span><span class="hidden sm:inline">Telegram</span></a>
                <a href="index.html" class="text-xs font-bold text-neutral-700 dark:text-neutral-300 bg-neutral-100 dark:bg-slate-800 hover:bg-neutral-200 px-3 py-1.5 rounded-lg transition-colors">&larr; Portal Home</a>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="max-w-[1400px] mx-auto px-4 sm:px-6 py-8 w-full flex-1">
        
        <!-- Breadcrumbs -->
        <nav class="flex items-center gap-2 text-xs text-neutral-400 mb-4 font-medium">
            <a href="index.html" class="hover:text-neutral-900 dark:hover:text-white transition-colors">Home</a>
            <span>/</span>
            <span class="text-blue-600 font-bold">{hub['h1']}</span>
        </nav>

        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6 pb-6 border-b border-neutral-200 dark:border-slate-800">
            <div>
                <h1 class="text-2xl sm:text-3xl font-black text-neutral-900 dark:text-neutral-100 tracking-tight flex items-center gap-2.5">
                    <span>{hub['icon']}</span> <span>{hub['h1']}</span>
                </h1>
                <p class="text-xs sm:text-sm text-neutral-500 dark:text-neutral-400 mt-1">
                    {hub['desc']}
                </p>
            </div>
            <div class="flex items-center gap-2">
                <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-emerald-50 text-emerald-700 border border-emerald-200/60 dark:bg-emerald-950/40 dark:text-emerald-400">
                    <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                    Verified Active Recruitments
                </span>
            </div>
        </div>

        <!-- Candidate Advisory -->
        <div class="p-4 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl text-xs text-slate-600 dark:text-slate-300 leading-relaxed mb-6 flex items-start gap-3">
            <span class="text-base shrink-0">📢</span>
            <div>
                <strong class="font-bold text-slate-800 dark:text-white">Official Verification Advisory:</strong>
                All recruitment notices displayed below are actively verified against official gazettes. Candidates must verify all eligibility conditions, age limits, and instructions from the official recruitment notification PDF before submitting applications or paying exam fees.
            </div>
        </div>

        <!-- Filtered Grid Container -->
        <div id="hubJobsContainer" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
            <div class="col-span-full py-12 text-center text-neutral-400 text-xs">Loading verified notifications...</div>
        </div>

    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 dark:border-slate-800 bg-white dark:bg-[#0f172a] py-8 mt-auto">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500 dark:text-neutral-400">
            <div>
                <strong class="font-bold text-neutral-800 dark:text-neutral-200">RozgarOne</strong> &mdash; #1 Indian Government Jobs, Admit Cards &amp; Results Portal.
            </div>
            <div class="flex flex-wrap items-center gap-3 sm:gap-4 font-medium">
                <a href="index.html" class="hover:text-blue-600">Home</a>
                <a href="latest-jobs.html" class="hover:text-blue-600">Latest Jobs</a>
                <a href="10th-pass-jobs.html" class="hover:text-blue-600">10th Pass</a>
                <a href="12th-pass-jobs.html" class="hover:text-blue-600">12th Pass</a>
                <a href="graduate-jobs.html" class="hover:text-blue-600">Graduate Jobs</a>
                <a href="haryana-jobs.html" class="hover:text-blue-600">Haryana Jobs</a>
                <a href="privacy.html" class="hover:text-blue-600">Privacy Policy</a>
                <a href="contact.html" class="hover:text-blue-600">Contact Us</a>
            </div>
        </div>
    </footer>

    <script src="data.js?v=20261022_12"></script>
    <script>
        document.addEventListener('DOMContentLoaded', function() {{
            const container = document.getElementById('hubJobsContainer');
            if (!container || !window.BHARAT_JOBS) return;

            const allJobs = window.BHARAT_JOBS || [];
            const filtered = allJobs.filter(function(j) {{
                {hub['filter_code']}
            }});

            if (filtered.length === 0) {{
                container.innerHTML = '<div class="col-span-full py-12 text-center text-neutral-400 text-xs">No active notices currently open in this category. Check back soon for new notifications!</div>';
                return;
            }}

            container.innerHTML = filtered.slice(0, 36).map(function(j) {{
                const slug = j.id || j.slug;
                const title = j.title || 'Government Notification';
                const org = j.org || 'Official Conducting Body';
                const dateStr = j.deadline_display ? 'Last Date: ' + j.deadline_display : (j.date || 'Active');
                const isExp = j.is_expired === true;
                const statusClass = isExp ? 'bg-neutral-100 text-neutral-500 border border-neutral-200' : 'bg-emerald-50 text-emerald-700 border border-emerald-200';
                const statusText = isExp ? 'Closed' : (j.status || 'Active');
                const qual = j.qualification || 'Check Notification';
                const vacBadge = (j.vac && j.vac !== 'Check Notification') ? '<span class="bg-neutral-100 text-neutral-800 font-bold text-[10px] px-2 py-0.5 rounded-md">' + j.vac + '</span>' : '';
                const salaryBadge = j.salary ? '<span class="bg-amber-50 text-amber-800 font-bold text-[10px] px-2 py-0.5 rounded-md">' + j.salary + '</span>' : '';

                return `
                <div class="bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 hover:border-blue-500 rounded-2xl p-4 flex flex-col justify-between transition-all hover:shadow-md group">
                    <div>
                        <div class="flex items-start justify-between gap-2 mb-2 flex-wrap">
                            <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-neutral-100 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300">
                                {cat_badge}
                            </span>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded-md ${{statusClass}}">
                                ${{statusText}}
                            </span>
                        </div>

                        <div class="mb-2.5">
                            <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                                <a href="posts/${{slug}}.html">${{title}}</a>
                            </h3>
                            <p class="text-[11px] text-neutral-500 dark:text-neutral-400 font-medium truncate mt-0.5">${{org}}</p>
                        </div>

                        <div class="flex flex-wrap items-center gap-1.5 mb-3 text-[10px]">
                            ${{vacBadge}}
                            <span class="bg-blue-50 text-blue-700 dark:bg-blue-950/40 dark:text-blue-300 font-semibold px-2 py-0.5 rounded-md">${{qual}}</span>
                            ${{salaryBadge}}
                            <span class="text-rose-600 font-bold bg-rose-50 dark:bg-rose-950/40 dark:text-rose-300 px-2 py-0.5 rounded-md font-mono">
                                ${{dateStr}}
                            </span>
                        </div>
                    </div>

                    <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between mt-auto gap-2">
                        <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly('${{slug}}', '${{escapeHTML(title)}}', '${{escapeHTML(org)}}', event);}}" 
                                class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold shrink-0 cursor-pointer" 
                                title="Share on WhatsApp">
                            <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                            <span>Share</span>
                        </button>
                        <a href="${{j.apply_url || ('posts/' + slug + '.html')}}" target="_blank" rel="noopener noreferrer" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-[11px] px-3.5 py-1.5 rounded-xl transition-colors shadow-2xs flex items-center gap-1">
                            <span>Apply Official</span> &rarr;
                        </a>
                    </div>
                </div>
                `;
            }}).join('');
        }});
    </script>
</body>
</html>
"""

def build_all_hubs():
    frontend_dir = r'D:\bharat-job\frontend'
    for hub in HUBS:
        out_path = os.path.join(frontend_dir, hub['filename'])
        html_code = generate_hub_html(hub)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(html_code)
        print(f"Generated SEO Hub: {hub['filename']}")

if __name__ == '__main__':
    build_all_hubs()
