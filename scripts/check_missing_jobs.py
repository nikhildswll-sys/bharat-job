import json
import re

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Find window.ALL_JOBS
m = re.search(r'window\.ALL_JOBS\s*=\s*(\[[\s\S]*?\]);', text)
if m:
    all_jobs = json.loads(m.group(1))
    print(f"Total jobs in data.js: {len(all_jobs)}")
    for j in all_jobs:
        jid = j.get('id') or j.get('slug')
        if jid in ['rrb-section-controller-03-2026', 'isroassistant', 'up-home-guard-2026']:
            print("Found job in ALL_JOBS:")
            print("  id:", jid)
            print("  title:", j.get('title'))
            print("  category_id:", j.get('category_id') or j.get('cat'))
            print("  status:", j.get('status'))
            print("  is_expired:", j.get('is_expired'))
else:
    print("Could not parse ALL_JOBS")
