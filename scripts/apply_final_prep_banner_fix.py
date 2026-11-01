import os
import re

BASE_DIR = os.path.abspath('.')
POSTS_DIR = os.path.join(BASE_DIR, 'frontend', 'posts')
GENERATE_ALL_PATH = os.path.join(BASE_DIR, 'generate_all.py')

pattern = re.compile(
    r'<!-- Free Preparation Video Classes Banner -->\s*'
    r'<div class="[^"]*rounded-2xl bg-gradient-to-r from-blue-900[^"]*"(?: style="[^"]*")?>\s*'
    r'<div class="flex items-start sm:items-center gap-3">\s*'
    r'<div class="w-10 h-10 rounded-xl bg-red-600/30 text-red-400 border border-red-500/40 flex items-center justify-center text-lg shrink-0">\s*'
    r'📺\s*'
    r'</div>\s*'
    r'<div>\s*'
    r'<div class="flex items-center gap-2 mb-0.5">\s*'
    r'<span class="text-\[10px\] font-black uppercase px-2 py-0.5 rounded bg-red-600 text-white">RozgarOne Prep Zone</span>\s*'
    r'<span class="text-\[10px\] text-emerald-400 font-bold">&bull; 100% Free CBT Tests &amp; Classes</span>\s*'
    r'</div>\s*'
    r'<h4 class="text-xs sm:text-sm font-bold text-white">Live CBT Mock Tests &bull; Speed Maths &bull; Daily Video Classes</h4>\s*'
    r'<p class="text-\[11px\] text-slate-300">Attempt 50-Q CBT tests with instant scoring and watch daily morning current affairs with zero ads\.</p>\s*'
    r'</div>\s*'
    r'</div>\s*'
    r'<div class="[^"]*">\s*'
    r'<a href="(?:\.\./)?prep\.html"[^>]*>.*?<span>🎯 Start CBT Mock</span>.*?</a>\s*'
    r'<a href="(?:\.\./)?prep\.html\?tab=videos"[^>]*>.*?<span>▶ Watch Classes</span>.*?</a>\s*'
    r'</div>\s*'
    r'</div>',
    re.DOTALL
)

replacement = '''<!-- Free Preparation Video Classes Banner -->
            <div class="p-4 sm:p-5 rounded-2xl bg-gradient-to-r from-blue-900 via-indigo-950 to-slate-900 text-white flex flex-col lg:flex-row lg:items-center justify-between gap-4 overflow-hidden" style="overflow: hidden;">
                <div class="flex items-start sm:items-center gap-3">
                    <div class="w-10 h-10 rounded-xl bg-red-600/30 text-red-400 border border-red-500/40 flex items-center justify-center text-lg shrink-0">
                        📺
                    </div>
                    <div class="min-w-0">
                        <div class="flex items-center gap-2 mb-0.5">
                            <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-red-600 text-white shrink-0">RozgarOne Prep Zone</span>
                            <span class="text-[10px] text-emerald-400 font-bold truncate">&bull; 100% Free CBT Tests &amp; Classes</span>
                        </div>
                        <h4 class="text-xs sm:text-sm font-bold text-white">Live CBT Mock Tests &bull; Speed Maths &bull; Daily Video Classes</h4>
                        <p class="text-[11px] text-slate-300">Attempt 50-Q CBT tests with instant scoring and watch daily morning current affairs with zero ads.</p>
                    </div>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:flex lg:items-center gap-2.5 w-full lg:w-auto shrink-0">
                    <a href="../prep.html" class="inline-flex items-center justify-center gap-1.5 bg-white hover:bg-slate-100 text-blue-950 font-black text-xs px-4 py-2.5 rounded-xl transition-all shadow-xs text-center w-full lg:w-auto">
                        <span>🎯 Start CBT Mock</span>
                        <span>&rarr;</span>
                    </a>
                    <a href="../prep.html?tab=videos" class="inline-flex items-center justify-center gap-1.5 bg-gradient-to-r from-red-600 to-rose-600 hover:from-red-700 text-white font-black text-xs px-4 py-2.5 rounded-xl transition-all shadow-xs text-center w-full lg:w-auto">
                        <span>▶ Watch Classes</span>
                    </a>
                </div>
            </div>'''

# 1. Update generate_all.py
with open(GENERATE_ALL_PATH, 'r', encoding='utf-8') as f:
    gen_content = f.read()

if pattern.search(gen_content):
    gen_content = pattern.sub(replacement, gen_content)
    with open(GENERATE_ALL_PATH, 'w', encoding='utf-8') as f:
        f.write(gen_content)
    print("[OK] Successfully updated generate_all.py")
else:
    print("[ERR] Pattern not matched in generate_all.py")

# 2. Update all post files
updated_count = 0
for fname in os.listdir(POSTS_DIR):
    if not fname.endswith('.html'):
        continue
    fpath = os.path.join(POSTS_DIR, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        cnt = f.read()
    if pattern.search(cnt):
        new_cnt = pattern.sub(replacement, cnt)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(new_cnt)
        updated_count += 1

print(f"[OK] Successfully updated {updated_count} post HTML files!")
