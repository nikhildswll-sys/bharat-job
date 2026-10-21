import os
import re
import glob

BASE_DIR = r"d:\bharat-job"
FRONTEND = os.path.join(BASE_DIR, "frontend")

more_dropdown_html = '''<!-- More Dropdown Menu -->
                <div class="relative group/more inline-block text-left" id="moreNavDropdown">
                    <button type="button" class="inline-flex items-center gap-1 text-neutral-700 dark:text-slate-200 hover:text-blue-600 dark:hover:text-blue-400 px-2.5 py-1.5 rounded-lg hover:bg-neutral-100 dark:hover:bg-slate-800 transition-colors whitespace-nowrap font-semibold cursor-pointer">
                        <span>More</span>
                        <svg class="w-3.5 h-3.5 text-neutral-400 group-hover/more:rotate-180 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <!-- Dropdown Panel -->
                    <div class="invisible opacity-0 group-hover/more:visible group-hover/more:opacity-100 transition-all duration-200 transform origin-top-right absolute right-0 top-full mt-1.5 w-60 bg-white dark:bg-slate-900 rounded-2xl shadow-2xl border border-neutral-200/90 dark:border-slate-800 p-2 z-50 divide-y divide-neutral-100 dark:divide-slate-800/80">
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

pages_to_update = [
    "index.html",
    "state-jobs.html",
    "news.html",
    "blog.html",
    "tools.html",
    "trending.html",
    "closing-soon.html",
    "fuel.html",
    "gold-silver.html",
    "market.html"
]

pattern = re.compile(r'<a href="trending\.html"[^>]*>[\s\S]*?</a>\s*<a href="closing-soon\.html"[^>]*>[\s\S]*?</a>')

for p_name in pages_to_update:
    fpath = os.path.join(FRONTEND, p_name)
    if not os.path.exists(fpath):
        continue

    with open(fpath, "r", encoding="utf-8") as f:
        html = f.read()

    if pattern.search(html):
        html = pattern.sub(more_dropdown_html, html)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Updated {p_name} nav: Replaced Trending & Closing Soon with More dropdown!")
    else:
        print(f"Pattern not found in {p_name}")

for p_name in ["fuel.html", "gold-silver.html", "market.html"]:
    fpath = os.path.join(FRONTEND, p_name)
    if not os.path.exists(fpath):
        continue

    with open(fpath, "r", encoding="utf-8") as f:
        html = f.read()

    # Append more_dropdown_html right before </nav>
    pat = r'(<a href="news\.html"[^>]*>News</a>\s*)</nav>'
    if re.search(pat, html):
        html = re.sub(pat, r'\1' + more_dropdown_html + '\n                </nav>', html)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Appended More dropdown to {p_name}!")
    else:
        # Also handle market.html which ends with blog.html
        pat_blog = r'(<a href="blog\.html"[^>]*>Blog</a>\s*)</nav>'
        if re.search(pat_blog, html):
            html = re.sub(pat_blog, r'\1' + more_dropdown_html + '\n                </nav>', html)
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"Appended More dropdown via blog in {p_name}!")
        else:
            print(f"Could not append to {p_name}")

print("Nav update completed!")
