# -*- coding: utf-8 -*-
import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Title and Add Full SEO Meta Tags
seo_head = """    <title>RozgarOne — Latest Govt Jobs, Sarkari Naukri 2026, Admit Card & Results</title>
    
    <!-- SEO Primary Meta Tags -->
    <meta name="description" content="Discover 4,400+ latest Govt Jobs 2026, Sarkari Naukri recruitment, Free Job Alert, Railway, SSC, UPSC, Bank, Defence vacancies, admit cards & exam results at RozgarOne.">
    <meta name="keywords" content="rozgarone, rozgar one, sarkari naukri, govt jobs 2026, sarkari result, free job alert, ssc cgl, railway recruitment 2026, ibps po, upsc cse, police bharti, admit card, govt exam results, free online games, playzora">
    <meta name="author" content="RozgarOne">
    <link rel="canonical" href="https://rozgarone.web.app/">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta name="theme-color" content="#2563eb">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://rozgarone.web.app/">
    <meta property="og:site_name" content="RozgarOne">
    <meta property="og:title" content="RozgarOne — #1 Government Jobs Portal & Free Sarkari Alerts">
    <meta property="og:description" content="Search 4,400+ live Government of India vacancies, exam notifications, admit cards, results, and daily newspaper employment headlines.">
    <meta property="og:image" content="https://rozgarone.web.app/assets/hero-banner.jpg">
    <meta property="og:image:width" content="800">
    <meta property="og:image:height" content="500">
    <meta property="og:locale" content="en_IN">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:url" content="https://rozgarone.web.app/">
    <meta name="twitter:title" content="RozgarOne — Latest Govt Jobs 2026 & Sarkari Alerts">
    <meta name="twitter:description" content="Live verified job notifications, admit cards, exam results & employment newspaper headlines.">
    <meta name="twitter:image" content="https://rozgarone.web.app/assets/hero-banner.jpg">

    <!-- Structured Data (JSON-LD) for Search Engines -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "WebSite",
          "@id": "https://rozgarone.web.app/#website",
          "url": "https://rozgarone.web.app/",
          "name": "RozgarOne",
          "alternateName": ["Rozgar One", "RozgarOne Jobs"],
          "description": "Latest Government Jobs, Sarkari Naukri, Admit Card & Results 2026",
          "potentialAction": {
            "@type": "SearchAction",
            "target": "https://rozgarone.web.app/?q={search_term_string}",
            "query-input": "required name=search_term_string"
          }
        },
        {
          "@type": "Organization",
          "@id": "https://rozgarone.web.app/#organization",
          "name": "RozgarOne",
          "url": "https://rozgarone.web.app/",
          "logo": "https://rozgarone.web.app/assets/logo-default.svg"
        }
      ]
    }
    </script>"""

html = re.sub(r'<title>.*?</title>', seo_head, html, count=1, flags=re.DOTALL)

# 2. Add Game Zone in Header Navigation Bar
game_nav_link = """                    <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-500 via-orange-500 to-rose-500 hover:from-amber-600 hover:to-rose-600 text-white font-black px-2.5 sm:px-3 py-1.5 rounded-lg text-xs sm:text-sm flex items-center gap-1.5 shadow-sm transition-all hover:scale-105 active:scale-95 shrink-0 ml-1">
                        <span>🎮</span>
                        <span>Game Zone</span>
                        <span class="bg-white/25 text-[10px] px-1.5 py-0.2 rounded-full uppercase tracking-wider font-black hidden sm:inline">Free</span>
                    </a>
                </nav>"""

html = html.replace('</nav>', game_nav_link, 1)

# 3. Optimize Hero Banner Image
html = html.replace(
    '<img src="assets/hero-banner.jpg" alt="Career Aspirants" class="w-full h-auto max-h-[250px] object-cover">',
    '<img src="assets/hero-banner.jpg" alt="RozgarOne Career Aspirants" loading="eager" decoding="async" fetchpriority="high" class="w-full h-auto max-h-[250px] object-cover">'
)

# 4. Add Playzora Game Zone Widget to Newspaper Column
newspaper_game_widget = """                </div>

                <!-- PLAYZORA GAME ZONE SIDEBAR CARD -->
                <div class="mt-4 pt-4 border-t border-neutral-100">
                    <div class="bg-gradient-to-br from-indigo-950 via-purple-900 to-slate-900 text-white rounded-2xl p-4 shadow-sm border border-purple-500/20 relative overflow-hidden">
                        <div class="flex items-center justify-between mb-2">
                            <span class="text-xs font-black uppercase tracking-wider text-amber-400 bg-amber-400/10 px-2 py-0.5 rounded-full border border-amber-400/20 flex items-center gap-1">
                                <span>🎮</span> Study Break
                            </span>
                            <span class="text-[10px] bg-rose-500/90 text-white px-2 py-0.5 rounded-full font-bold">Free Games</span>
                        </div>
                        <h4 class="text-sm font-black tracking-tight mb-1 text-white">Exam Stress? Play 100+ Games!</h4>
                        <p class="text-[11px] text-neutral-300 font-medium mb-3 leading-relaxed">
                            Brain boost quizzes, speed puzzles &amp; action games bina download ke seedhe browser me khelein.
                        </p>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="w-full bg-gradient-to-r from-amber-400 to-orange-500 hover:from-amber-500 hover:to-orange-600 text-slate-950 font-black py-2 px-3 rounded-xl text-xs text-center flex items-center justify-center gap-1.5 shadow-md hover:shadow-lg transition-transform hover:scale-[1.02] active:scale-95 group">
                            <span>Play on Playzora Games</span>
                            <svg class="w-3.5 h-3.5 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                        </a>
                    </div>
                </div>
            </div>"""

html = html.replace('                </div>\r\n            </div>\r\n    \r\n        <!-- ==========================================', newspaper_game_widget + '\r\n\r\n        </div>\r\n    \r\n        <!-- ==========================================')
if newspaper_game_widget not in html:
    html = html.replace('                </div>\n            </div>\n    \n        <!-- ==========================================', newspaper_game_widget + '\n\n        </div>\n    \n        <!-- ==========================================')

# 5. Add Dedicated Interactive Game Zone Banner Section right before All-Jobs Explorer
main_game_section = """        <!-- ========================================== -->
        <!-- ROZGAR GAME ZONE INTERACTIVE SHOWCASE -->
        <!-- ========================================== -->
        <section class="mt-8 bg-gradient-to-r from-slate-950 via-indigo-950 to-slate-900 rounded-2xl sm:rounded-3xl p-5 sm:p-7 text-white shadow-md border border-indigo-800/40 relative overflow-hidden">
            <div class="relative z-10 flex flex-col md:flex-row items-center justify-between gap-6">
                <div class="max-w-xl">
                    <div class="flex items-center gap-2 mb-2.5">
                        <span class="bg-rose-500 text-white text-[10px] sm:text-xs font-black uppercase tracking-wider px-2.5 py-0.5 rounded-full flex items-center gap-1.5 shadow-xs">
                            <span class="w-1.5 h-1.5 rounded-full bg-white animate-pulse"></span> Free Online Games
                        </span>
                        <span class="text-xs text-amber-300 font-semibold flex items-center gap-1">
                            ⭐ Playzora Game Hub
                        </span>
                    </div>
                    <h2 class="text-xl sm:text-2xl lg:text-3xl font-black tracking-tight text-white mb-2 leading-snug">
                        Rozgar Game Zone &mdash; Play &amp; Refresh Your Mind!
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-300 font-medium leading-relaxed mb-4">
                        Padhai aur exam prep ke beech 5-minute ka stress-buster! Playzora Games par 100+ verified web games khelein bina kisi install ke &mdash; Brain IQ Puzzles, Speed Runners, Quiz aur Action games.
                    </p>
                    <div class="flex flex-wrap items-center gap-2 sm:gap-3">
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black px-5 py-2.5 rounded-xl text-xs sm:text-sm flex items-center gap-2 shadow-lg transition-transform hover:scale-105 active:scale-95">
                            <span>🕹️ Play Free Games Now</span>
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                        </a>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-white/10 hover:bg-white/20 text-white font-bold px-4 py-2.5 rounded-xl text-xs transition-colors border border-white/10 flex items-center gap-1.5">
                            <span>🧠 Brain IQ Puzzles</span>
                        </a>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-white/10 hover:bg-white/20 text-white font-bold px-4 py-2.5 rounded-xl text-xs transition-colors border border-white/10 flex items-center gap-1.5">
                            <span>⚡ Speed Reflex</span>
                        </a>
                    </div>
                </div>

                <!-- Visual Badge -->
                <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="group shrink-0 relative block">
                    <div class="w-36 h-36 sm:w-44 sm:h-44 rounded-2xl bg-gradient-to-tr from-purple-600 via-pink-600 to-amber-500 p-1 shadow-xl transition-transform group-hover:scale-105">
                        <div class="w-full h-full bg-slate-950 rounded-[14px] flex flex-col items-center justify-center p-3 text-center">
                            <span class="text-4xl sm:text-5xl mb-2 group-hover:rotate-12 transition-transform duration-300">🎮</span>
                            <span class="text-xs font-black text-white tracking-wide">PLAYZORA</span>
                            <span class="text-[10px] text-amber-400 font-bold uppercase tracking-wider mt-0.5">Instant Free Games</span>
                            <span class="mt-2 text-[10px] bg-rose-500/80 group-hover:bg-rose-500 text-white px-2.5 py-0.5 rounded-full font-bold">Play Now &rarr;</span>
                        </div>
                    </div>
                </a>
            </div>
        </section>

        <!-- ========================================== -->
        <!-- FULL ALL-JOBS DIRECTORY & EXPLORER"""

html = html.replace('        <!-- ==========================================\r\n        <!-- FULL ALL-JOBS DIRECTORY & EXPLORER', main_game_section)
if main_game_section not in html:
    html = html.replace('        <!-- ==========================================\n        <!-- FULL ALL-JOBS DIRECTORY & EXPLORER', main_game_section)

# 6. Update Footer Branding and Add Game Zone Link
footer_old = """            <div>
                <strong class="font-bold text-neutral-800">Bharat Job Portal</strong> &mdash; Modern, verified open-access Indian government recruitment &amp; newspaper updates.
            </div>
            <div class="flex items-center gap-4">
                <a href="index.html" class="hover:text-blue-600 font-medium">Home</a>
                <a href="trending.html" class="hover:text-blue-600 font-medium">Trending</a>
                <a href="closing-soon.html" class="hover:text-blue-600 font-medium">Closing Soon</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-blue-600 font-medium">GitHub Repository</a>
            </div>"""

footer_new = """            <div>
                <strong class="font-bold text-neutral-800">RozgarOne</strong> &mdash; #1 Indian Government Jobs, Sarkari Naukri, Admit Cards &amp; Results Portal.
            </div>
            <div class="flex flex-wrap items-center gap-3 sm:gap-4 font-medium">
                <a href="index.html" class="hover:text-blue-600">Home</a>
                <a href="trending.html" class="hover:text-blue-600">Trending</a>
                <a href="closing-soon.html" class="hover:text-blue-600">Closing Soon</a>
                <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="text-amber-600 hover:text-amber-700 font-bold flex items-center gap-1">🎮 Playzora Game Zone</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-blue-600">GitHub</a>
            </div>"""

html = html.replace(footer_old, footer_new)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated frontend/index.html with full SEO and Game Zone links successfully!")
