import os
import re

BASE_DIR = os.path.abspath('.')
POSTS_DIR = os.path.join(BASE_DIR, 'frontend', 'posts')
GENERATE_ALL_PATH = os.path.join(BASE_DIR, 'generate_all.py')

print("Starting fix for Prep Zone banner button overflow on mobile...")

# 1. Update generate_all.py
with open(GENERATE_ALL_PATH, 'r', encoding='utf-8') as f:
    gen_content = f.read()

pattern = r'<div class="flex items-center gap-2 shrink-0">\s*<a href="(?:\.\./)?prep\.html"[^>]*>.*?<span>🎯 Start CBT Mock</span>.*?</a>\s*<a href="(?:\.\./)?prep\.html\?tab=videos"[^>]*>.*?<span>▶ Watch Classes</span>.*?</a>\s*</div>'

replacement = '''<div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 w-full sm:w-auto shrink-0">
                    <a href="../prep.html" class="inline-flex items-center justify-center gap-1.5 bg-white hover:bg-slate-100 text-blue-950 font-black text-xs px-4 py-2.5 sm:py-2 rounded-xl transition-all shadow-xs whitespace-nowrap text-center">
                        <span>🎯 Start CBT Mock</span>
                        <span>&rarr;</span>
                    </a>
                    <a href="../prep.html?tab=videos" class="inline-flex items-center justify-center gap-1.5 bg-gradient-to-r from-red-600 to-rose-600 hover:from-red-700 text-white font-black text-xs px-4 py-2.5 sm:py-2 rounded-xl transition-all shadow-xs whitespace-nowrap text-center">
                        <span>▶ Watch Classes</span>
                    </a>
                </div>'''

if re.search(pattern, gen_content, flags=re.DOTALL):
    gen_content = re.sub(pattern, replacement, gen_content, flags=re.DOTALL)
    with open(GENERATE_ALL_PATH, 'w', encoding='utf-8') as f:
        f.write(gen_content)
    print("[OK] Updated generate_all.py with responsive buttons layout.")
else:
    print("[!] Pattern not matched in generate_all.py")

# 2. Batch update all post HTML files
updated_posts = 0
compiled_regex = re.compile(pattern, re.DOTALL)

for fname in os.listdir(POSTS_DIR):
    if not fname.endswith('.html'):
        continue
    fpath = os.path.join(POSTS_DIR, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    if compiled_regex.search(content):
        new_content = compiled_regex.sub(replacement, content)
        if new_content != content:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            updated_posts += 1

print(f"[OK] Updated {updated_posts} post HTML files in frontend/posts/")

# 3. Also check any other HTML files in frontend
for fname in os.listdir(os.path.join(BASE_DIR, 'frontend')):
    fpath = os.path.join(BASE_DIR, 'frontend', fname)
    if os.path.isfile(fpath) and fname.endswith('.html'):
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        if compiled_regex.search(content):
            new_content = compiled_regex.sub(replacement, content)
            if new_content != content:
                with open(fpath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"[OK] Updated frontend/{fname}")

print("\nBanner overflow fix completed successfully!")
