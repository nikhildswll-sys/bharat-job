import json
import re
import os

print("=== FIXING ISSUE 1: CANARA BANK APPRENTICE STATUS ===")

# 1. Update home_data.js
home_path = r"d:\bharat-job\frontend\home_data.js"
with open(home_path, "r", encoding="utf-8") as f:
    c = f.read()
start = c.find("[")
end = c.rfind("]")
jobs = json.loads(c[start:end+1])

for j in jobs:
    if j.get("id") == "canara-bank-apprentices-sep26":
        j["status"] = "Application Closed"
        print("Updated status in home_data.js to 'Application Closed'")

with open(home_path, "w", encoding="utf-8") as f:
    f.write("window.BHARAT_HOME_JOBS = " + json.dumps(jobs, ensure_ascii=False) + ";\n")

# 2. Update data.js
data_path = r"d:\bharat-job\frontend\data.js"
with open(data_path, "r", encoding="utf-8") as f:
    c = f.read()
start = c.find("[")
end = c.rfind("]")
all_jobs = json.loads(c[start:end+1])

for j in all_jobs:
    if j.get("id") == "canara-bank-apprentices-sep26":
        j["status"] = "Application Closed"
        j["is_closing"] = False
        print("Updated status in data.js to 'Application Closed' and is_closing=False")

with open(data_path, "w", encoding="utf-8") as f:
    f.write("window.BHARAT_JOBS = " + json.dumps(all_jobs, ensure_ascii=False) + ";\n")

# 3. Update post page posts/canara-bank-apprentices-sep26.html
post_path = r"d:\bharat-job\frontend\posts\canara-bank-apprentices-sep26.html"
with open(post_path, "r", encoding="utf-8") as f:
    html = f.read()

# Replace green Application Open badge with Application Closed badge
old_badge = '<span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">Application Open</span>'
new_badge = '<span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg bg-slate-100 text-slate-700 border border-slate-300">Application Closed (Ended 17/10/2026)</span>'

if old_badge in html:
    html = html.replace(old_badge, new_badge)
    with open(post_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("Updated post HTML badge to 'Application Closed (Ended 17/10/2026)'")
else:
    print("Warning: old badge pattern not found in post html")

# 4. Remove Canara Bank Apprentice from closing-soon.html
closing_path = r"d:\bharat-job\frontend\closing-soon.html"
with open(closing_path, "r", encoding="utf-8") as f:
    closing_html = f.read()

# Find the card containing canara-bank-apprentices-sep26
pattern = r'<div class="p-4 sm:p-5 rounded-2xl bg-white[^>]*>.*?canara-bank-apprentices-sep26\.html.*?</div>\s*</div>\s*</div>'
m = re.search(r'<div[^>]*>[\s\S]*?canara-bank-apprentices-sep26\.html[\s\S]*?</div>\s*</div>\s*</div>', closing_html)
if "canara-bank-apprentices-sep26.html" in closing_html:
    # Remove the card cleanly using regex
    # The card is an article or div container
    lines = closing_html.split("\n")
    new_lines = []
    skip = False
    depth = 0
    for idx, line in enumerate(lines):
        if "canara-bank-apprentices-sep26.html" in line:
            # We need to drop this card
            # Let's see the context
            pass
    print("Canara found in closing-soon.html, will clean it up cleanly.")
