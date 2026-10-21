import os
import re

BASE_DIR = r"d:\bharat-job"
FRONTEND = os.path.join(BASE_DIR, "frontend")

# 1. Desktop More Dropdown with robust ONCLICK support
desktop_more_replacement = '''<!-- More Dropdown Menu -->
                <div class="relative group/more inline-block text-left" id="moreNavDropdown">
                    <button id="moreNavBtn" type="button" onclick="toggleMoreMenu(event)" class="inline-flex items-center gap-1 text-slate-700 dark:text-slate-200 hover:text-blue-600 dark:hover:text-blue-400 px-2.5 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap font-semibold cursor-pointer" aria-expanded="false">
                        <span>More</span>
                        <svg id="moreNavArrow" class="w-3.5 h-3.5 text-slate-400 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <!-- Dropdown Panel (Works on Click & Hover) -->
                    <div id="moreNavMenu" class="hidden md:group-hover/more:block absolute right-0 top-full mt-1.5 w-64 bg-white dark:bg-slate-900 rounded-2xl shadow-2xl border border-neutral-200/90 dark:border-slate-800 p-2 z-50 divide-y divide-neutral-100 dark:divide-slate-800/80 animate-in fade-in duration-150">
                        <div class="py-1">
                            <span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 block">Live Feeds &amp; Sports</span>
                            <a href="cricket.html" class="flex items-center justify-between px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-rose-50 dark:hover:bg-rose-950/40 hover:text-rose-600 transition-colors">
                                <span class="flex items-center gap-2"><span>🏏</span> Live Cricket Scores</span>
                                <span class="text-[9px] font-black bg-rose-500 text-white px-1.5 py-0.5 rounded-full animate-pulse">LIVE</span>
                            </a>
                            <a href="fuel.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>⛽</span> Petrol &amp; Diesel Rates
                            </a>
                            <a href="gold-silver.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>🪙</span> Gold &amp; Silver Bhav
                            </a>
                            <a href="market.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>📈</span> Share Market &amp; Forex
                            </a>
                        </div>
                        <div class="py-1">
                            <span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 block">Recruitment Alerts</span>
                            <a href="trending.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>🔥</span> Trending Jobs
                            </a>
                            <a href="closing-soon.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>⏳</span> Closing Soon Jobs
                            </a>
                            <a href="tools.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>🛠️</span> Exam Tools &amp; Resizer
                            </a>
                        </div>
                    </div>
                </div>'''

# 2. Universal script for click toggle + Mobile Modal
universal_more_script = '''
<!-- Universal More Dropdown & Mobile Modal Controller -->
<div id="mobileMoreModal" class="fixed inset-0 bg-slate-900/60 backdrop-blur-sm z-50 hidden flex items-end sm:items-center justify-center p-0 sm:p-4 transition-opacity">
    <div class="bg-white dark:bg-slate-900 w-full sm:max-w-md rounded-t-3xl sm:rounded-3xl p-5 shadow-2xl border border-neutral-200 dark:border-slate-800 space-y-4 max-h-[85vh] overflow-y-auto">
        <div class="flex items-center justify-between border-b border-neutral-100 dark:border-slate-800 pb-3">
            <div class="flex items-center gap-2">
                <span class="w-2 h-4 rounded bg-blue-600"></span>
                <h3 class="text-sm font-extrabold text-slate-900 dark:text-white">More Services &amp; Feeds</h3>
            </div>
            <button type="button" onclick="toggleMobileMoreModal(event)" class="p-1.5 rounded-xl bg-neutral-100 dark:bg-slate-800 text-slate-500 hover:text-slate-900 dark:hover:text-white text-xs font-bold transition-colors">
                ✕ Close
            </button>
        </div>
        
        <div class="space-y-1">
            <span class="text-[10px] font-black uppercase tracking-wider text-slate-400 block px-2">⚡ Live Real-time Feeds</span>
            <a href="cricket.html" class="flex items-center justify-between p-3 rounded-2xl bg-rose-50/60 dark:bg-rose-950/30 text-rose-700 dark:text-rose-300 font-bold text-xs border border-rose-200/60 dark:border-rose-900/40">
                <span class="flex items-center gap-2.5"><span>🏏</span> Live Cricket Scores</span>
                <span class="text-[9px] font-black bg-rose-500 text-white px-2 py-0.5 rounded-full animate-pulse">LIVE</span>
            </a>
            <a href="fuel.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>⛽</span> Petrol &amp; Diesel Rates (Daily 6 AM)
            </a>
            <a href="gold-silver.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>🪙</span> Gold &amp; Silver 24K/22K Bhav
            </a>
            <a href="market.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>📈</span> Sensex, Nifty &amp; Forex Market
            </a>
        </div>

        <div class="space-y-1 border-t border-neutral-100 dark:border-slate-800 pt-3">
            <span class="text-[10px] font-black uppercase tracking-wider text-slate-400 block px-2">📌 Recruitment Alerts</span>
            <a href="trending.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>🔥</span> Trending Government Jobs
            </a>
            <a href="closing-soon.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>⏳</span> Closing Soon (Last Dates)
            </a>
            <a href="tools.html" class="flex items-center gap-2.5 p-3 rounded-2xl hover:bg-neutral-100 dark:hover:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold text-xs">
                <span>🛠️</span> Exam Tools &amp; Image Resizer
            </a>
        </div>
    </div>
</div>

<script>
function toggleMoreMenu(e) {
    if (e) {
        e.preventDefault();
        e.stopPropagation();
    }
    const menu = document.getElementById('moreNavMenu');
    const arrow = document.getElementById('moreNavArrow');
    if (!menu) return;
    
    const isHidden = menu.classList.contains('hidden');
    if (isHidden) {
        menu.classList.remove('hidden');
        if (arrow) arrow.classList.add('rotate-180');
    } else {
        menu.classList.add('hidden');
        if (arrow) arrow.classList.remove('rotate-180');
    }
}

function toggleMobileMoreModal(e) {
    if (e) {
        e.preventDefault();
        e.stopPropagation();
    }
    const modal = document.getElementById('mobileMoreModal');
    if (!modal) return;
    modal.classList.toggle('hidden');
}

// Close desktop menu on outside click
document.addEventListener('click', function(e) {
    const dropdown = document.getElementById('moreNavDropdown');
    const menu = document.getElementById('moreNavMenu');
    const arrow = document.getElementById('moreNavArrow');
    if (dropdown && menu && !dropdown.contains(e.target)) {
        menu.classList.add('hidden');
        if (arrow) arrow.classList.remove('rotate-180');
    }
});
</script>
'''

pages = [
    "index.html",
    "state-jobs.html",
    "news.html",
    "blog.html",
    "tools.html",
    "trending.html",
    "closing-soon.html",
    "fuel.html",
    "gold-silver.html",
    "market.html",
    "cricket.html"
]

for p in pages:
    fpath = os.path.join(FRONTEND, p)
    if not os.path.exists(fpath):
        continue

    with open(fpath, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Replace old moreNavDropdown with desktop_more_replacement
    old_dropdown_pat = r'<!-- More Dropdown(?: Menu)? -->[\s\S]*?id="moreNavDropdown"[\s\S]*?</div>\s*</div>\s*</div>'
    if re.search(old_dropdown_pat, html):
        html = re.sub(old_dropdown_pat, desktop_more_replacement, html)
        print(f"[{p}] Replaced moreNavDropdown with robust onClick dropdown")
    else:
        # Check if moreNavDropdown exists
        if 'id="moreNavDropdown"' in html:
            # Alternate match
            start_idx = html.find('id="moreNavDropdown"')
            # find opening <div before
            div_start = html.rfind('<div', 0, start_idx)
            # find end of dropdown
            # We know it ends before </nav>
            nav_end = html.find('</nav>', div_start)
            if div_start != -1 and nav_end != -1:
                html = html[:div_start] + desktop_more_replacement + '\n            ' + html[nav_end:]
                print(f"[{p}] Replaced moreNavDropdown via nav boundaries")

    # 2. Add More button in Mobile Sub-bar if not present
    mobile_more_btn = '''<button type="button" onclick="toggleMobileMoreModal(event)" class="px-2.5 py-1 text-blue-600 dark:text-blue-400 font-extrabold whitespace-nowrap bg-blue-50 dark:bg-blue-950/60 rounded-lg shrink-0 flex items-center gap-1 cursor-pointer"><span>More ▾</span></button>'''
    
    # Check mobile sub-bar
    mob_bar_pat = r'(<div class="md:hidden flex items-center gap-[^>]*>[\s\S]*?)(</div>\s*</header>|</div>\s*<main)'
    m_mob = re.search(mob_bar_pat, html)
    if m_mob and 'toggleMobileMoreModal' not in m_mob.group(1):
        # Insert button before closing div of mobile bar
        bar_content = m_mob.group(1) + '    ' + mobile_more_btn + '\n        '
        html = html[:m_mob.start(1)] + bar_content + html[m_mob.start(2):]
        print(f"[{p}] Added More button to Mobile sub-bar")

    # 3. Add universal_more_script before </body> if not present
    if 'id="mobileMoreModal"' not in html:
        html = html.replace('</body>', universal_more_script + '\n</body>')
        print(f"[{p}] Added Mobile More Modal & Controller script")
    else:
        # Update existing script
        pass

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(html)

print("\nALL PAGES UPDATED WITH CLICK SUPPORT & MOBILE MODAL!")
