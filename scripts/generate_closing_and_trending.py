import json
import re
from datetime import datetime

# Read data.js
with open('frontend/data.js', 'r', encoding='utf-8') as f:
    c = f.read()

m = re.search(r'window\.BHARAT_JOBS\s*=\s*(\[.*?\]);?\s*$', c, re.DOTALL)
if not m:
    print('Failed to parse data.js')
    exit(1)

jobs = json.loads(m.group(1))

# Read sarkari_order.js
with open('frontend/sarkari_order.js', 'r', encoding='utf-8') as f:
    sc = f.read()

sm = re.search(r'window\.SARKARI_SLUG_ORDER\s*=\s*(\{.*?\});?\s*$', sc, re.DOTALL)
order = json.loads(sm.group(1)) if sm else {}

today = datetime.now().date()
print(f'Reference date today: {today}')

# 1. Closing soon calculation
closing_list = []
for j in jobs:
    d_str = j.get('deadline')
    if not d_str:
        continue
    try:
        d = datetime.strptime(d_str, '%Y-%m-%d').date()
        diff = (d - today).days
        if diff >= 0:
            closing_list.append({
                "job": {
                    "id": j.get('id'),
                    "title": j.get('title'),
                    "org": j.get('org'),
                    "cat": j.get('cat'),
                    "vac": j.get('vac'),
                    "qualification": j.get('qualification'),
                    "apply_url": j.get('apply_url'),
                    "status": j.get('status')
                },
                "diffDays": diff,
                "deadlineStr": d_str,
                "deadlineDisplay": j.get('deadline_display') or d_str
            })
    except Exception:
        pass

closing_list.sort(key=lambda x: x['diffDays'])
print(f'Generated closing_list items: {len(closing_list)}')

with open('frontend/closing_data.js', 'w', encoding='utf-8') as f:
    f.write(f'window.CLOSING_SOON_JOBS = {json.dumps(closing_list, ensure_ascii=False)};\n')

# 2. Trending calculation
top_slugs = set()
for cat in ['latest_jobs', 'admit_cards', 'results', 'answer_keys']:
    for s in order.get(cat, [])[:10]:
        top_slugs.add(s)

jobs_by_id = {j.get('id'): j for j in jobs}

trending_list = []
seen = set()

# First add items in order
for cat in ['latest_jobs', 'admit_cards', 'results', 'answer_keys']:
    for s in order.get(cat, [])[:10]:
        if s in jobs_by_id and s not in seen:
            seen.add(s)
            j = jobs_by_id[s]
            trending_list.append({
                "id": j.get('id'),
                "title": j.get('title'),
                "org": j.get('org'),
                "cat": j.get('cat'),
                "vac": j.get('vac'),
                "status": j.get('status'),
                "deadline_display": j.get('deadline_display'),
                "date": j.get('date'),
                "apply_url": j.get('apply_url')
            })

# Also add is_trending
for j in jobs:
    jid = j.get('id')
    if j.get('is_trending') and jid not in seen:
        seen.add(jid)
        trending_list.append({
            "id": jid,
            "title": j.get('title'),
            "org": j.get('org'),
            "cat": j.get('cat'),
            "vac": j.get('vac'),
            "status": j.get('status'),
            "deadline_display": j.get('deadline_display'),
            "date": j.get('date'),
            "apply_url": j.get('apply_url')
        })

print(f'Generated trending_list items: {len(trending_list)}')

with open('frontend/trending_data.js', 'w', encoding='utf-8') as f:
    f.write(f'window.TRENDING_JOBS = {json.dumps(trending_list[:36], ensure_ascii=False)};\n')

print('Successfully created frontend/closing_data.js and frontend/trending_data.js!')
