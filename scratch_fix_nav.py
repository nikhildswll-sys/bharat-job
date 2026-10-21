import re

# Clean Desktop Nav HTML
clean_desktop_nav = """            <!-- Desktop Navigation Tabs (Hidden on mobile) -->
            <nav class="hidden md:flex items-center gap-1 lg:gap-1.5 text-xs font-semibold">
                <a href="index.html" class="bg-blue-600 text-white rounded-lg px-2.5 py-1.5 shadow-xs whitespace-nowrap">Jobs</a>
                <a href="state-jobs.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap font-bold text-blue-600 dark:text-blue-400">State Jobs</a>
                <a href="admit-card.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Admit Card</a>
                <a href="results.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Results</a>
                <a href="prep.html" class="text-indigo-600 dark:text-indigo-400 px-2.5 py-1.5 rounded-lg hover:bg-indigo-50 dark:hover:bg-indigo-950/40 transition-colors whitespace-nowrap font-bold">Prep Zone</a>
                <a href="news.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Newspaper</a>
                <a href="blog.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Blog</a>
                <a href="market.html" class="text-emerald-600 dark:text-emerald-400 px-2.5 py-1.5 rounded-lg hover:bg-emerald-50 dark:hover:bg-emerald-950/40 transition-colors whitespace-nowrap font-bold">Market &amp; Forex</a>
                <a href="trending.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Trending</a>
                <a href="closing-soon.html" class="text-neutral-600 dark:text-slate-300 hover:text-neutral-900 dark:hover:text-white px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap">Closing Soon</a>
            </nav>"""

# Clean Mobile Nav HTML
clean_mobile_nav = """        <!-- Mobile Quick Sub-Bar -->
        <div class="md:hidden flex items-center gap-1.5 px-3 py-1.5 bg-neutral-50/90 dark:bg-slate-900/80 border-t border-neutral-100 dark:border-slate-800 overflow-x-auto no-scrollbar text-xs font-semibold">
            <a href="index.html" class="px-2.5 py-1 text-blue-600 font-extrabold whitespace-nowrap bg-blue-50 dark:bg-blue-950/40 rounded-lg shrink-0">Jobs</a>
            <a href="state-jobs.html" class="px-2.5 py-1 text-blue-600 font-bold whitespace-nowrap shrink-0">State Jobs</a>
            <a href="admit-card.html" class="px-2.5 py-1 text-neutral-600 dark:text-slate-300 whitespace-nowrap shrink-0">Admit Card</a>
            <a href="results.html" class="px-2.5 py-1 text-neutral-600 dark:text-slate-300 whitespace-nowrap shrink-0">Results</a>
            <a href="prep.html" class="px-2.5 py-1 text-indigo-600 font-bold whitespace-nowrap shrink-0">Prep Zone</a>
            <a href="blog.html" class="px-2.5 py-1 text-neutral-600 dark:text-slate-300 whitespace-nowrap shrink-0">Blog</a>
            <a href="market.html" class="px-2.5 py-1 text-emerald-600 font-bold whitespace-nowrap shrink-0">Market</a>
            <a href="news.html" class="px-2.5 py-1 text-neutral-600 dark:text-slate-300 whitespace-nowrap shrink-0">News</a>
            <a href="trending.html" class="px-2.5 py-1 text-neutral-600 dark:text-slate-300 whitespace-nowrap shrink-0">Trending</a>
        </div>"""

with open('D:/bharat-job/frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace Desktop Nav
html = re.sub(r'<!-- Desktop Navigation Tabs.*?-->\s*<nav class="hidden md:flex.*?</nav>', clean_desktop_nav, html, flags=re.DOTALL)

# Replace Mobile Nav
html = re.sub(r'<!-- Mobile Quick Sub-Bar -->\s*<div class="md:hidden flex.*?</button>\s*</div>', clean_mobile_nav, html, flags=re.DOTALL)

# Remove market-ticker.js script tag
html = html.replace('<script src="assets/market-ticker.js" defer></script>\n', '')
html = html.replace('<script src="assets/market-ticker.js" defer></script>', '')

with open('D:/bharat-job/frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: index.html navigation cleaned up completely!")
