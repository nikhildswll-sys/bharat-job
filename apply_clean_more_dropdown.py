import os

BASE_DIR = r"d:\bharat-job"
INDEX_PATH = os.path.join(BASE_DIR, "frontend", "index.html")

more_html = '''                <!-- More Dropdown Menu -->
                <div class="relative inline-block text-left" id="moreDropdownContainer">
                    <button id="moreDropdownBtn" type="button" onclick="toggleNavMore(event)" class="inline-flex items-center gap-1 text-neutral-600 dark:text-slate-300 hover:text-blue-600 dark:hover:text-blue-400 px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap font-semibold cursor-pointer">
                        <span>More</span>
                        <svg id="moreNavArrowSvg" class="w-3.5 h-3.5 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <!-- Floating Dropdown Box -->
                    <div id="moreDropdownMenu" class="hidden absolute right-0 top-full mt-2 w-64 bg-white dark:bg-slate-900 rounded-2xl shadow-2xl border border-neutral-200 dark:border-slate-800 p-2 z-50">
                        <div class="py-1 border-b border-neutral-100 dark:border-slate-800 mb-1">
                            <span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 block">⚡ Live Services</span>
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
                            <span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 block">📌 Recruitment Feeds</span>
                            <a href="trending.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>🔥</span> Trending Jobs
                            </a>
                            <a href="closing-soon.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>⏳</span> Closing Soon
                            </a>
                            <a href="tools.html" class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors">
                                <span>🛠️</span> Candidate Tools &amp; Resizer
                            </a>
                        </div>
                    </div>
                </div>'''

with open(INDEX_PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if 'href="trending.html"' in line and 'class="text-neutral-600' in line:
        new_lines.append(more_html + "\n")
        continue
    if 'href="closing-soon.html"' in line and 'class="text-neutral-600' in line:
        continue
    # In mobile quick sub-bar, add Cricket Live button cleanly
    if '<div class="md:hidden flex items-center gap-1.5' in line:
        new_lines.append(line)
        continue
    if 'href="index.html" class="px-2.5 py-1 text-blue-600 font-extrabold' in line:
        new_lines.append(line)
        new_lines.append('            <a href="cricket.html" class="px-2.5 py-1 text-rose-600 dark:text-rose-400 font-extrabold whitespace-nowrap bg-rose-50 dark:bg-rose-950/40 rounded-lg shrink-0 flex items-center gap-1">🏏 Cricket Live</a>\n')
        continue
    new_lines.append(line)

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("Updated index.html cleanly!")
