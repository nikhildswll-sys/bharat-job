index_path = 'frontend/index.html'
with open(index_path, 'r', encoding='utf-8') as f:
    c = f.read()

target = '<span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 dark:text-slate-500 block">⚡ Live Services</span>'
replacement = '''<span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-slate-400 dark:text-slate-500 block">⚡ Interactive Tools &amp; Services</span>
                            <a href="/quiz-battle" class="flex items-center gap-2 px-3 py-2 text-xs font-bold rounded-xl text-amber-600 dark:text-amber-400 hover:bg-amber-50 dark:hover:bg-amber-950/40 transition-colors">
                                <span>⚡</span> 60s Daily Quiz Battle <span class="ml-auto text-[9px] bg-rose-500 text-white font-extrabold px-1.5 py-0.5 rounded-full uppercase">New</span>
                            </a>
                            <a href="/roll-finder" class="flex items-center gap-2 px-3 py-2 text-xs font-bold rounded-xl text-blue-600 dark:text-blue-400 hover:bg-blue-50 dark:hover:bg-blue-950/40 transition-colors">
                                <span>🔍</span> Result PDF Roll Finder <span class="ml-auto text-[9px] bg-blue-600 text-white font-extrabold px-1.5 py-0.5 rounded-full uppercase">New</span>
                            </a>'''

if target in c:
    c = c.replace(target, replacement, 1)
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(c)
    print("SUCCESS: Added to More dropdown")
else:
    print("FAILED: Target not found")
