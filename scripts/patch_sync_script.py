import os

SYNC_PATH = os.path.abspath('sync_all_live_sarkari.py')

with open(SYNC_PATH, 'r', encoding='utf-8') as f:
    c = f.read()

# Update the end_markers
c = c.replace('<a href="tools.html"', '<a href="documents.html"')
c = c.replace('<a href="latest-jobs.html"', '<a href="admission.html"', 1) # First occurrence is admission
c = c.replace('<a href="latest-jobs.html"', '<a href="outsourcing-jobs.html"', 1) # Next occurrence is outsourcing
c = c.replace('<a href="prep.html"', '<a href="syllabus.html"', 1) # Syllabus

# Ensure at the end of sync_live_portal(), we also call the category page and mobile fix scripts
hook_target = 'print("\\n======================================================\\n[DONE] Live sync complete! RozgarOne is now 100% matched to SarkariResult CM\\n======================================================")'

hook_code = '''
    # Regenerate static dedicated category pages & mobile trending/closing
    try:
        import subprocess, sys
        subprocess.run([sys.executable, "scripts/generate_category_pages.py"], check=True)
        subprocess.run([sys.executable, "scripts/fix_mobile_trending_and_closing.py"], check=True)
        print("[OK] Category pages and mobile pre-rendered views updated.")
    except Exception as e:
        print(f"[!] Warning updating extra static views: {e}")
'''

if hook_target in c and 'generate_category_pages.py' not in c:
    c = c.replace(hook_target, hook_code + '\n    ' + hook_target)

with open(SYNC_PATH, 'w', encoding='utf-8') as f:
    f.write(c)

print("[OK] sync_all_live_sarkari.py patched successfully!")
