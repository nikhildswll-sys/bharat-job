import json
import re

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    d_text = f.read()

start = d_text.find('[')
end = d_text.rfind(']')
all_jobs = json.loads(d_text[start:end+1])
slug_to_job = { (j.get('id') or j.get('slug')): j for j in all_jobs }

top_results = [
    ("isro-various-post-jul26", "ISRO Various Post Recruitment 2026 Result"),
    ("ccl-various-post-july26", "The Cotton Corporation of India Ltd. CCI Recruitment 2026 Result"),
    ("ssc-gd-constable-2026", "SSC GD Constable Revised Result 2026"),
    ("ibps-so-16th-june26", "IBPS Specialist Officer XVI 16th Pre Score Card 2026"),
    ("upsc-cds-ii-exam-2026", "UPSC Combined Defence Service CDS II Recruitment 2026 Result"),
    ("sbi-clerk-backlog-aug26", "State Bank of India SBI Junior Associates Clerk Pre Result 2026")
]

items_html = []
for slug, default_title in top_results:
    job = slug_to_job.get(slug, {})
    title = job.get('title') or default_title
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
    print("frontend/index.html static resultsContainer successfully updated!")
else:
    print("Could not find matching resultsContainer in index.html")
