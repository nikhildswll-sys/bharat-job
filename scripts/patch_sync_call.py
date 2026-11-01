import os

SYNC_PATH = os.path.abspath('sync_all_live_sarkari.py')

with open(SYNC_PATH, 'r', encoding='utf-8') as f:
    c = f.read()

target = 'subprocess.run(["python", os.path.join(BASE_DIR, "scripts", "inject_preloaded_pages.py")], check=True)'

replacement = '''subprocess.run([sys.executable, os.path.join(BASE_DIR, "scripts", "fix_mobile_trending_and_closing.py")], check=True)
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "scripts", "generate_category_pages.py")], check=True)'''

if target in c:
    c = c.replace(target, replacement)
    with open(SYNC_PATH, 'w', encoding='utf-8') as f:
        f.write(c)
    print("[OK] Replaced inject_preloaded_pages with fix_mobile_trending_and_closing and generate_category_pages!")
else:
    print("[!] Target not found in sync_all_live_sarkari.py")
