import json
import re

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Match the JS array: var ALL_JOBS = [...] or window.ALL_JOBS = [...]
m = re.search(r'ALL_JOBS\s*=\s*(\[[\s\S]*?\]);', text)
if not m:
    # try find brackets
    start = text.find('[')
    end = text.rfind(']')
    raw = text[start:end+1]
    all_jobs = json.loads(raw)
else:
    all_jobs = json.loads(m.group(1))

print(f"Loaded {len(all_jobs)} jobs.")

# Let's inspect rrb-section-controller-03-2026 and isroassistant
for j in all_jobs:
    jid = j.get('id') or j.get('slug')
    if jid in ['rrb-section-controller-03-2026', 'isroassistant', 'up-home-guard-2026', 'ccl-various-post-july26']:
        print("JOB:", jid)
        print("  title:", j.get('title'))
        print("  category_id:", j.get('category_id'))
        print("  cat:", j.get('cat'))
        print("  status:", j.get('status'))
        print("  is_expired:", j.get('is_expired'))

        # Let's test the filtering logic in app.js:
        # } else if (currentCategory === 'results') {
        #     if (status.includes('application open') && !title.includes('result') && !title.includes('marks') && !title.includes('scorecard') && !title.includes('merit list')) {
        #         return;
        #     }
        #     if (!(c === 'results' || status.includes('result') || title.includes('result') || title.includes('marks') || title.includes('scorecard') || title.includes('merit list') || title.includes('cut off'))) {
        #         return;
        #     }
        # }
        c = (j.get('category_id') or j.get('cat') or '').lower()
        title = (j.get('title') or '').lower()
        status = (j.get('status') or '').lower()

        # check filter:
        passes = True
        if status.find('application open') != -1 and ('result' not in title and 'marks' not in title and 'scorecard' not in title and 'merit list' not in title):
            passes = False
            reason = "status contains application open and no result keywords"
        elif not (c == 'results' or 'result' in status or 'result' in title or 'marks' in title or 'scorecard' in title or 'merit list' in title or 'cut off' in title):
            passes = False
            reason = "doesn't match results keywords"
        else:
            reason = "PASSES"
        print(f"  Filtering for 'results': {passes} ({reason})")
