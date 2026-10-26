import re
import json

# 1. Update sarkari_order.js
results_14 = [
    "rrb-section-controller-03-2026",
    "isro-various-post-jul26",
    "up-home-guard-2026",
    "ccl-various-post-july26",
    "ssc-gd-constable-2026",
    "upsc-cds-ii-exam-2026",
    "haryana-hpsc-hcs-2026",
    "upsc-geo-scientist-2021",
    "rbi-officer-grade-b-2026",
    "rrb-technician-cen-02-2026",
    "sbi-po-june26",
    "up-police-constable-jan26",
    "ssb-hc-ministerial-jul21",
    "upsc-nda-ii-exam-2026",
    "sbi-clerk-backlog-aug26",
    "uppsc-lt-grade-teacher-2025",
    "rajasthan-rpsc-senior-teacher-07-2025",
    "upsssc-moharir-07-2022",
    "upsssc-cane-13-exam-2026",
    "india-post-gds-july2026",
    "aiims-norcet-11th-july26",
    "csbc-bihar-constable-special-01-2026",
    "nicl-assistant-july26",
    "rrb-isolated-cen-08-2025",
    "ssc-stenographer-2025",
    "ssc-chsl-2025"
]

formatted_results = ",\n    ".join([f'"{x}"' for x in results_14])
new_results_block = f'"results": [\n    {formatted_results}\n  ]'

with open('frontend/sarkari_order.js', 'r', encoding='utf-8') as f:
    sarkari_content = f.read()

sarkari_content = re.sub(r'"results":\s*\[[\s\S]*?\]', new_results_block, sarkari_content)

with open('frontend/sarkari_order.js', 'w', encoding='utf-8') as f:
    f.write(sarkari_content)
print("Updated frontend/sarkari_order.js with 14 exact sarkariresult.com.cm results")

# 2. Update home_data.js to include all 14 results
with open('frontend/data.js', 'r', encoding='utf-8') as f:
    d_text = f.read()

start = d_text.find('[')
end = d_text.rfind(']')
all_jobs = json.loads(d_text[start:end+1])
slug_map = { (j.get('id') or j.get('slug')): j for j in all_jobs }

with open('frontend/home_data.js', 'r', encoding='utf-8') as f:
    h_text = f.read()

m = re.search(r'BHARAT_HOME_JOBS\s*=\s*(\[[\s\S]*?\]);', h_text)
home_jobs = json.loads(m.group(1))
home_slugs = set((j.get('id') or j.get('slug')) for j in home_jobs)

for s in results_14:
    if s not in home_slugs and s in slug_map:
        job = slug_map[s].copy()
        job['cat'] = 'results'
        job['category_id'] = 'results'
        job['status'] = 'Result Declared'
        home_jobs.append(job)
        print(f"Added {s} to home_data.js")

with open('frontend/home_data.js', 'w', encoding='utf-8') as f:
    f.write(f"window.BHARAT_HOME_JOBS = {json.dumps(home_jobs, ensure_ascii=False, indent=2)};\n")
print(f"Updated home_data.js (total {len(home_jobs)} jobs)")

# 3. Update index.html static #resultsContainer to show top 6 from sarkariresult.com.cm
top_6_sarkari = [
    ("rrb-section-controller-03-2026", "Railway RRB Section Controller CEN 03/2026 Answer Key 2026 – Out"),
    ("isro-various-post-jul26", "ISRO Assistant & Junior Personal Assistant Result 2026 – Out"),
    ("up-home-guard-2026", "UP Home Guard Final Marks 2026 – Out"),
    ("ccl-various-post-july26", "CCI Various Post Result 2026 – Out"),
    ("ssc-gd-constable-2026", "SSC GD Constable Revised Result 2026 – Out"),
    ("upsc-cds-ii-exam-2026", "UPSC CDS-II Result 2026 – Out")
]

items_html = []
for slug, default_title in top_6_sarkari:
    job = slug_map.get(slug, {})
    title = default_title
    clean_title = title.replace("'", "\\'")
    item = (
        '            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">\n'
        f'                <a href="posts/{slug}.html" class="flex items-center gap-3 min-w-0 flex-1">\n'
        '                    <div class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center shrink-0">\n'
        '                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>\n'
        '                    </div>\n'
        '                    <div class="min-w-0">\n'
        f'                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-purple-600 truncate">{title}</h4>\n'
        '                        <span class="text-[10px] text-neutral-400">Result Declared</span>\n'
        '                    </div>\n'
        '                </a>\n'
        '                <div class="flex items-center gap-1 shrink-0 ml-2">\n'
        f'                    <button onclick="if(window.sharePostDirectly){{window.sharePostDirectly(\'{slug}\', \'{clean_title}\', \'\', event);}}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Result Link">\n'
        '                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>\n'
        '                        <span>Share</span>\n'
        '                    </button>\n'
        f'                    <a href="posts/{slug}.html" class="p-1 text-neutral-300 group-hover:text-purple-600 transition-colors">\n'
        '                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>\n'
        '                    </a>\n'
        '                </div>\n'
        '            </div>'
    )
    items_html.append(item)

new_inner = "\n".join(items_html)
new_container = f'<div id="resultsContainer" class="flex flex-col divide-y divide-neutral-100 dark:divide-slate-800">\n{new_inner}\n                            </div>'

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

m = re.search(r'<div id="resultsContainer"[\s\S]*?</div>\s*</div>\s*<div class="pt-3\.5 mt-3', html)
if m:
    matched_text = m.group(0)
    replacement = new_container + '\n                        </div>\n                        <div class="pt-3.5 mt-3'
    html = html.replace(matched_text, replacement)
    with open('frontend/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("frontend/index.html static resultsContainer updated")
else:
    print("Could not find resultsContainer in index.html")
