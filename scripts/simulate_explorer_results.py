import json
import re

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('[')
end = text.rfind(']')
all_jobs = json.loads(text[start:end+1])

with open('frontend/sarkari_order.js', 'r', encoding='utf-8') as f:
    s_text = f.read()

# Parse sarkari_order
order_results = []
m = re.search(r'"results":\s*\[([\s\S]*?)\]', s_text)
if m:
    order_results = [x.strip().strip('"\'') for x in m.group(1).split(',') if x.strip()]

print(f"order_results ({len(order_results)}):", order_results[:10])

# Now run the exact filter and sort from app.js
currentCategory = 'results'
scoredJobs = []

for j in all_jobs:
    jid = j.get('id') or j.get('slug')
    c = (j.get('category_id') or j.get('cat') or '').lower()
    title = (j.get('title') or '').lower()
    status = (j.get('status') or '').lower()

    if status.find('application open') != -1 and ('result' not in title and 'marks' not in title and 'scorecard' not in title and 'merit list' not in title):
        continue
    if not (c == 'results' or 'result' in status or 'result' in title or 'marks' in title or 'scorecard' in title or 'merit list' in title or 'cut off' in title):
        continue
    scoredJobs.append({'job': j, 'score': 0})

print(f"Filtered results count: {len(scoredJobs)}")

activeOrderList = order_results

def is_expired(job):
    # simplistic check or as in app.js
    return job.get('is_expired') == True or (job.get('status') or '').lower() == 'application closed'

def sort_key(item):
    j = item['job']
    jid = j.get('id') or j.get('slug')
    idx = activeOrderList.index(jid) if jid in activeOrderList else 999999
    return idx

scoredJobs.sort(key=sort_key)

print("\nFirst 10 items in Explorer Results:")
for i, item in enumerate(scoredJobs[:10]):
    j = item['job']
    jid = j.get('id') or j.get('slug')
    print(f"{i+1}. [{jid}] {j.get('title')} | cat: {j.get('cat')} | status: {j.get('status')} | deadline: {j.get('deadline_display')}")
