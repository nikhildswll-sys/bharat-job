import re

# 1. Update frontend/index.html
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add to Header buttons
telegram_btn = '<a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="bg-[#0088cc]'
new_header_btns = '''<a href="/quiz-battle" class="hidden sm:flex items-center gap-1 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 text-white font-extrabold px-2.5 py-1.5 rounded-xl text-xs shadow-xs transition-transform active:scale-95 shrink-0" title="Play 60-Second Quiz Battle"><span>⚡</span><span>60s Battle</span></a>
                <a href="/roll-finder" class="hidden md:flex items-center gap-1 bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 border border-blue-200 dark:border-blue-800 font-extrabold px-2.5 py-1.5 rounded-xl text-xs shadow-xs transition-transform active:scale-95 shrink-0" title="Search Roll No in Result PDF"><span>🔍</span><span>Roll Finder</span></a>
                '''
if '/quiz-battle' not in html:
    html = html.replace(telegram_btn, new_header_btns + telegram_btn, 1)

# Add to Mobile Sub-Bar
mob_sub = '<a href="prep.html" class="px-2.5 py-1 text-indigo-600 font-bold whitespace-nowrap shrink-0">Prep Zone</a>'
new_mob_sub = '''<a href="quiz-battle.html" class="px-2.5 py-1 text-amber-600 dark:text-amber-400 font-black whitespace-nowrap shrink-0 flex items-center gap-1"><span>⚡</span>60s Battle</a>
            <a href="roll-finder.html" class="px-2.5 py-1 text-blue-600 dark:text-blue-400 font-black whitespace-nowrap shrink-0 flex items-center gap-1"><span>🔍</span>Roll Finder</a>
            '''
if 'quiz-battle.html' not in html:
    html = html.replace(mob_sub, mob_sub + '\n            ' + new_mob_sub, 1)

# Add to Quick Horizontal Category Pills Bar
cat_pills = '<div class="flex items-center gap-2 overflow-x-auto pb-1 no-scrollbar text-xs font-bold text-neutral-700">'
new_pills = '''<a href="/quiz-battle" class="bg-amber-50 hover:bg-amber-100 text-amber-700 dark:text-amber-300 dark:bg-amber-950/40 px-3 py-1.5 rounded-xl border border-amber-300 dark:border-amber-700 shadow-2xs flex items-center gap-1.5 whitespace-nowrap transition-colors font-extrabold shrink-0">
                                    <span class="text-sm">⚡</span> 60s Quiz Battle
                                </a>
                                <a href="/roll-finder" class="bg-blue-50 hover:bg-blue-100 text-blue-700 dark:text-blue-300 dark:bg-blue-950/40 px-3 py-1.5 rounded-xl border border-blue-300 dark:border-blue-700 shadow-2xs flex items-center gap-1.5 whitespace-nowrap transition-colors font-extrabold shrink-0">
                                    <span class="text-sm">🔍</span> Result Roll Finder
                                </a>
                                '''
if 'Result Roll Finder' not in html:
    html = html.replace(cat_pills, cat_pills + '\n                                ' + new_pills, 1)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated frontend/index.html with links to Quiz Battle & Roll Finder!")

# 2. Update frontend/tools.html to add both tools to the grid
with open('frontend/tools.html', 'r', encoding='utf-8') as f:
    tools_html = f.read()

new_tools_card = '''
            <!-- NEW TOOL: Sarkari Result PDF Roll Number Finder -->
            <a href="/roll-finder" class="bg-white dark:bg-neutral-900 border-2 border-blue-500/40 hover:border-blue-500 rounded-2xl p-5 shadow-sm hover:shadow-md transition-all flex flex-col justify-between group">
                <div>
                    <div class="flex items-center justify-between mb-3">
                        <div class="w-10 h-10 rounded-xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 flex items-center justify-center text-xl font-bold">
                            🔍
                        </div>
                        <span class="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/60 text-blue-700 dark:text-blue-300 text-[10px] font-extrabold uppercase">
                            1-Second Search
                        </span>
                    </div>
                    <h3 class="text-base font-bold text-slate-900 dark:text-white mb-1 group-hover:text-blue-600 transition-colors">
                        Result PDF Roll Number Finder
                    </h3>
                    <p class="text-xs text-slate-500 dark:text-slate-400 leading-relaxed">
                        Search your Roll Number or Name in heavy 100+ page SSC, Railway & Police merit list PDFs in 1 second without phone lagging.
                    </p>
                </div>
                <div class="mt-4 pt-3 border-t border-slate-100 dark:border-neutral-800 flex items-center justify-between text-xs font-bold text-blue-600">
                    <span>Open Roll Finder</span>
                    <span>&rarr;</span>
                </div>
            </a>

            <!-- NEW TOOL: 60-Second Daily Live Quiz Battle -->
            <a href="/quiz-battle" class="bg-white dark:bg-neutral-900 border-2 border-amber-500/40 hover:border-amber-500 rounded-2xl p-5 shadow-sm hover:shadow-md transition-all flex flex-col justify-between group">
                <div>
                    <div class="flex items-center justify-between mb-3">
                        <div class="w-10 h-10 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center text-xl font-bold">
                            ⚡
                        </div>
                        <span class="px-2 py-0.5 rounded-full bg-amber-100 dark:bg-amber-900/60 text-amber-700 dark:text-amber-300 text-[10px] font-extrabold uppercase animate-pulse">
                            Daily Battle
                        </span>
                    </div>
                    <h3 class="text-base font-bold text-slate-900 dark:text-white mb-1 group-hover:text-amber-600 transition-colors">
                        60-Second Daily Quiz Battle
                    </h3>
                    <p class="text-xs text-slate-500 dark:text-slate-400 leading-relaxed">
                        10 Rapid-Fire Current Affairs questions in 60s! Streak multipliers, rank badges, and 1-click WhatsApp challenge.
                    </p>
                </div>
                <div class="mt-4 pt-3 border-t border-slate-100 dark:border-neutral-800 flex items-center justify-between text-xs font-bold text-amber-600">
                    <span>Start 60s Battle</span>
                    <span>&rarr;</span>
                </div>
            </a>
'''

target_grid = '<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-6 mb-12">'
if 'Result PDF Roll Number Finder' not in tools_html:
    tools_html = tools_html.replace(target_grid, target_grid + '\n' + new_tools_card, 1)
    with open('frontend/tools.html', 'w', encoding='utf-8') as f:
        f.write(tools_html)
    print("Updated frontend/tools.html with both new tool cards!")
else:
    print("tools.html already contains the new cards.")

# 3. Also update sitemap.xml to add both new URLs for Google indexing
with open('frontend/sitemap.xml', 'r', encoding='utf-8') as f:
    sitemap = f.read()

new_urls = '''  <url>
    <loc>https://rozgarone.online/roll-finder</loc>
    <lastmod>2026-10-26</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://rozgarone.online/quiz-battle</loc>
    <lastmod>2026-10-26</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.9</priority>
  </url>
'''

if 'https://rozgarone.online/roll-finder' not in sitemap:
    sitemap = sitemap.replace('</urlset>', new_urls + '</urlset>')
    with open('frontend/sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(sitemap)
    print("Updated frontend/sitemap.xml with roll-finder and quiz-battle!")
