import json
import re

with open('frontend/home_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'BHARAT_HOME_JOBS\s*=\s*(\[[\s\S]*?\]);', text)
if m:
    jobs = json.loads(m.group(1))
    print(f"Total jobs in home_data.js: {len(jobs)}")
    result_jobs = [j for j in jobs if (j.get('cat') == 'results' or 'result' in (j.get('status') or '').lower() or 'result' in (j.get('title') or '').lower())]
    print(f"Result jobs in home_data.js ({len(result_jobs)}):")
    for r in result_jobs[:10]:
        print(" ", r.get('id'), "|", r.get('title'))
