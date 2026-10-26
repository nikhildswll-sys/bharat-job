import json
import re

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    d_text = f.read()

start = d_text.find('[')
end = d_text.rfind(']')
all_jobs = json.loads(d_text[start:end+1])
slug_to_job = { (j.get('id') or j.get('slug')): j for j in all_jobs }

with open('frontend/home_data.js', 'r', encoding='utf-8') as f:
    h_text = f.read()

m = re.search(r'BHARAT_HOME_JOBS\s*=\s*(\[[\s\S]*?\]);', h_text)
home_jobs = json.loads(m.group(1))

home_slugs = set((j.get('id') or j.get('slug')) for j in home_jobs)

top_result_slugs = [
    "isro-various-post-jul26",
    "ccl-various-post-july26",
    "ssc-gd-constable-2026",
    "ibps-so-16th-june26",
    "upsc-cds-ii-exam-2026",
    "sbi-clerk-backlog-aug26",
    "uppsc-lt-grade-teacher-2025",
    "sbi-po-june26",
    "up-police-constable-jan26",
    "ssb-hc-ministerial-jul21",
    "upsc-nda-ii-exam-2026",
    "rajasthan-rpsc-senior-teacher-07-2025",
    "upsssc-moharir-07-2022",
    "upsssc-cane-13-exam-2026",
    "india-post-gds-july2026",
    "aiims-norcet-11th-july26",
    "csbc-bihar-constable-special-01-2026",
    "nicl-assistant-july26",
    "rrb-isolated-cen-08-2025",
    "ssc-stenographer-2025",
    "ssc-chsl-2025",
    "up-home-guard-2026",
    "haryana-hpsc-hcs-2026",
    "rbi-officer-grade-b-2026"
]

added_count = 0
for s in top_result_slugs:
    if s not in home_slugs and s in slug_to_job:
        job = slug_to_job[s].copy()
        job['cat'] = 'results'
        job['category_id'] = 'results'
        job['status'] = 'Result Declared'
        home_jobs.append(job)
        added_count += 1
        print(f"Added {s} to home_data.js")

new_home_content = f"window.BHARAT_HOME_JOBS = {json.dumps(home_jobs, ensure_ascii=False, indent=2)};\n"
with open('frontend/home_data.js', 'w', encoding='utf-8') as f:
    f.write(new_home_content)

print(f"home_data.js updated: total {len(home_jobs)} items (added {added_count}).")
