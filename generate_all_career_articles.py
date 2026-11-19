# generate_all_career_articles.py
# Master generator for RozgarOne Career Hub & 15 In-Depth Articles
import os
import sys
import json
import re

sys.path.append(os.path.join(os.path.dirname(__file__), 'scripts'))
from article_template import generate_article_page
from generate_rich_articles_part1 import articles as part1
from generate_rich_articles_part2 import articles_part2 as part2
from generate_rich_articles_part3 import articles_part3 as part3

all_articles = part1 + part2 + part3
print(f"Total articles to build: {len(all_articles)}")

# 1. Generate individual article HTML pages
for art in all_articles:
    html_content = generate_article_page(art, all_articles)
    out_path = os.path.join('frontend', 'blog', f"{art['slug']}.html")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"[OK] Generated: {out_path}")

# 2. Generate Career Hub (frontend/blog.html)
cards_html = []
for art in all_articles:
    cards_html.append(f"""
    <div class="blog-card bg-white dark:bg-slate-800 rounded-2xl border border-slate-200 dark:border-slate-700/80 p-6 flex flex-col justify-between hover:border-indigo-500 hover:shadow-xl transition-all duration-300 group" data-category="{art['category'].lower()}">
        <div>
            <div class="flex items-center justify-between gap-2 mb-3">
                <span class="text-xs font-bold uppercase tracking-wider px-3 py-1 rounded-full bg-indigo-50 dark:bg-indigo-950/70 text-indigo-600 dark:text-indigo-400 border border-indigo-100 dark:border-indigo-900/40">
                    {art['category']}
                </span>
                <span class="text-xs text-slate-400 dark:text-slate-500 flex items-center gap-1">
                    <i class="far fa-clock"></i> {art['read_time']}
                </span>
            </div>
            <h3 class="text-lg sm:text-xl font-bold text-slate-900 dark:text-white group-hover:text-indigo-600 transition mb-3 line-clamp-2 leading-snug">
                <a href="/blog/{art['slug']}.html">{art['title']}</a>
            </h3>
            <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-300 line-clamp-3 leading-relaxed mb-4">
                {art['desc']}
            </p>
        </div>
        <div class="pt-4 border-t border-slate-100 dark:border-slate-700/60 flex items-center justify-between text-xs text-slate-500 dark:text-slate-400">
            <span><i class="far fa-calendar-alt mr-1"></i>{art['date']}</span>
            <a href="/blog/{art['slug']}.html" class="font-bold text-indigo-600 dark:text-indigo-400 flex items-center gap-1 group-hover:translate-x-1 transition">
                Read Guide <i class="fas fa-arrow-right text-xs"></i>
            </a>
        </div>
    </div>
    """)

blog_hub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-XXXXXXXXXX');
    </script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RozgarOne Career Hub &mdash; Original Exam Preparation Guides, Syllabus & Career Analysis 2026</title>
    <meta name="description" content="Explore in-depth, authentic career guides for UPSC CSE, SSC CGL, Railway RRB NTPC, Banking, Defence, and State PSC examinations. Verified blueprints, salary structures, and study roadmaps.">
    <link rel="canonical" href="https://rozgarone.online/blog">
    
    <!-- Google AdSense Official Tag -->
    <meta name="google-adsense-account" content="ca-pub-XXXXXXXXXXXXXXXX">
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script>

    <!-- Open Graph -->
    <meta property="og:title" content="RozgarOne Career Hub &mdash; Original Exam Preparation Guides 2026">
    <meta property="og:description" content="Authentic career roadmaps, preparation strategies, and salary analyses for competitive exam aspirants across India.">
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://rozgarone.online/blog">
    <meta property="og:image" content="https://rozgarone.online/assets/rozgarone-og-cover.png">

    <!-- Styles -->
    <link rel="stylesheet" href="/assets/tailwind.min.css">
    <link rel="stylesheet" href="/assets/dark-mode.css?v=20261112_DARK">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <script>
        (function() {{
            var t = localStorage.getItem('rozgar_theme');
            if (t === 'dark') {{
                document.documentElement.classList.add('dark');
            }} else {{
                document.documentElement.classList.remove('dark');
            }}
        }})();
    </script>
    <script defer src="/assets/theme.js"></script>

    <!-- Schema.org CollectionPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "RozgarOne Career Hub",
        "description": "Original exam preparation blueprints, salary guides, and career roadmaps for Indian competitive examinations.",
        "url": "https://rozgarone.online/blog",
        "publisher": {{
            "@type": "Organization",
            "name": "RozgarOne",
            "url": "https://rozgarone.online",
            "logo": "https://rozgarone.online/assets/favicon.png"
        }}
    }}
    </script>
</head>
<body class="bg-slate-50 dark:bg-slate-900 text-slate-800 dark:text-slate-100 antialiased min-h-screen flex flex-col">

    <!-- Navigation Header -->
    <header class="bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700 sticky top-0 z-40">
        <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
            <a href="/" class="flex items-center gap-2 text-xl font-black text-slate-900 dark:text-white">
                <span class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold">R1</span>
                Rozgar<span class="text-indigo-600">One</span>
            </a>
            <nav class="hidden md:flex items-center gap-6 text-sm font-semibold text-slate-600 dark:text-slate-300">
                <a href="/" class="hover:text-indigo-600 transition">Govt Jobs</a>
                <a href="/private-jobs.html" class="hover:text-indigo-600 transition">Private Jobs</a>
                <a href="/admit-card.html" class="hover:text-indigo-600 transition">Admit Card</a>
                <a href="/results.html" class="hover:text-indigo-600 transition">Results</a>
                <a href="/answer-key.html" class="hover:text-indigo-600 transition">Answer Keys</a>
                <a href="/blog.html?v=20261112_2" class="text-indigo-600 dark:text-indigo-400 font-bold border-b-2 border-indigo-600 pb-1">Career Hub</a>
            </nav>
            <div class="flex items-center gap-3">
                <button id="themeToggleBtn" onclick="toggleTheme()" data-theme-toggle class="w-8 h-8 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 flex items-center justify-center transition-colors shrink-0 shadow-2xs cursor-pointer" aria-label="Toggle Dark Mode" title="Toggle Dark/Light Mode">
                    <svg class="theme-icon-sun w-4 h-4 hidden text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" /></svg>
                    <svg class="theme-icon-moon w-4 h-4 inline-block text-slate-700 dark:text-neutral-300" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" /></svg>
                </button>
                <a href="/" class="text-xs sm:text-sm font-bold px-3 py-1.5 rounded-lg bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-200 transition">
                    &larr; Jobs Desk
                </a>
            </div>
        </div>
    </header>

    <!-- Hero Banner -->
    <section class="text-white py-12 sm:py-16 px-4 relative overflow-hidden" style="background: linear-gradient(135deg, #1e1b4b 0%, #312e81 45%, #0f172a 100%);">
        <div class="max-w-4xl mx-auto text-center relative z-10">
            <span class="text-xs font-bold uppercase tracking-widest px-3.5 py-1.5 rounded-full inline-block mb-3.5 shadow-sm" style="background: rgba(99, 102, 241, 0.25); color: #c7d2fe; border: 1px solid rgba(165, 180, 252, 0.35);">
                Editorial & Research Desk
            </span>
            <h1 class="text-3xl sm:text-5xl font-black tracking-tight mb-4 leading-tight text-white drop-shadow-sm">
                RozgarOne Career Hub
            </h1>
            <p class="text-base sm:text-lg max-w-2xl mx-auto leading-relaxed" style="color: #e0e7ff;">
                In-depth, authentic exam blueprints, salary structures, syllabus breakdowns, and preparation roadmaps curated by verified career mentors and educators.
            </p>

            <!-- Search Filter Bar -->
            <div class="mt-8 max-w-xl mx-auto relative">
                <input type="text" id="blog-search" placeholder="Search guides (e.g., SSC CGL, UPSC, Bank PO, Salary, 12th Pass)..." 
                       class="w-full pr-4 py-3 rounded-xl bg-white text-slate-900 dark:bg-slate-800 dark:text-white border-0 shadow-lg text-sm focus:ring-2 focus:ring-indigo-400 outline-none" style="padding-left: 2.75rem;">
                <i class="fas fa-search absolute text-slate-400 text-sm" style="left: 1rem; top: 0.95rem;"></i>
            </div>
        </div>
    </section>

    <!-- Top AdSense Banner -->
    <div class="max-w-6xl mx-auto px-4 mt-6">
        <div class="p-2 bg-slate-100 dark:bg-slate-800/30 rounded-xl text-center min-h-[90px] flex items-center justify-center border border-dashed border-slate-300 dark:border-slate-700">
            <ins class="adsbygoogle"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXXXXXXXXXXX"
                 data-ad-slot="responsive"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
            <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
        </div>
    </div>

    <!-- Main Content Area -->
    <main class="max-w-6xl mx-auto px-4 py-10 flex-grow w-full">
        <!-- Editorial Mission Badge -->
        <div class="mb-8 p-4 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-100 dark:border-indigo-900/50 flex flex-col sm:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-3">
                <span class="w-10 h-10 rounded-full bg-indigo-600 text-white flex items-center justify-center text-lg"><i class="fas fa-feather-alt"></i></span>
                <div>
                    <h2 class="text-sm font-bold text-slate-900 dark:text-white">100% Original Editorial Research</h2>
                    <p class="text-xs text-slate-600 dark:text-slate-400">Every guide is fact-checked against official commission gazettes and Pay Commission matrices.</p>
                </div>
            </div>
            <span class="text-xs font-semibold text-indigo-600 dark:text-indigo-400 bg-white dark:bg-slate-800 px-3 py-1.5 rounded-lg shadow-sm border border-slate-200 dark:border-slate-700">
                15 Master Guides Available
            </span>
        </div>

        <!-- Articles Grid -->
        <div id="articles-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {''.join(cards_html)}
        </div>
    </main>

    <!-- Footer -->
    <footer class="bg-white dark:bg-slate-800 border-t border-slate-200 dark:border-slate-700 py-8 text-xs text-slate-500">
        <div class="max-w-6xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4">
            <p>&copy; 2026 RozgarOne. Empowering Indian job seekers with transparent career guidance.</p>
            <div class="flex items-center gap-4">
                <a href="/privacy.html" class="hover:underline">Privacy Policy</a>
                <a href="/terms.html" class="hover:underline">Terms of Service</a>
                <a href="/disclaimer.html" class="hover:underline">Disclaimer</a>
                <a href="/contact.html" class="hover:underline">Contact Us</a>
            </div>
        </div>
    </footer>

    <!-- Search Filter Script -->
    <script>
        const searchInput = document.getElementById('blog-search');
        const cards = document.querySelectorAll('.blog-card');

        searchInput.addEventListener('input', function(e) {{
            const query = e.target.value.toLowerCase().trim();
            cards.forEach(card => {{
                const text = card.textContent.toLowerCase();
                if (!query || text.includes(query)) {{
                    card.style.display = 'flex';
                }} else {{
                    card.style.display = 'none';
                }}
            }});
        }});
    </script>
</body>
</html>"""

with open('frontend/blog.html', 'w', encoding='utf-8') as f:
    f.write(blog_hub_html)
print("[OK] Successfully generated frontend/blog.html")
