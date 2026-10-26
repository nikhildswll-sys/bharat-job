import json

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('[')
end = text.rfind(']')
all_jobs = json.loads(text[start:end+1])

# Check slugs in all_jobs matching the live SarkariResult results
targets = [
    'isro-various-post-jul26', 'isro-ursc-feb24', 'ccl-various-post-july26',
    'ssc-gd-2025-exam-2026', 'ssc-gd-constable-2026', 'ibps-so-16th-june26',
    'upsc-cds-ii-exam-2026', 'sbi-clerk-backlog-aug26', 'uppsc-lt-grade-teacher-2025',
    'sbi-po-june26', 'up-police-constable', 'up-police-constable-jan26',
    'ssb-hc-ministerial-jul21', 'upsc-nda-ii-exam-2026', 'rajasthan-rpsc-senior-teacher-07-2025',
    'rpsc-2nd-grade-teacher-2025', 'delhi-latest-result', 'upsssc-moharir-07-2022',
    'upsssc-cane-13-exam-2026', 'india-post-gds-july2026', 'india-post-gds-july-2026',
    'aiims-norcet-11th-july26', 'csbc-bihar-constable-special-01-2026',
    'nicl-assistant-july26', 'rrb-isolated-cen-08-2025', 'ssc-stenographer-2025',
    'ssc-chsl-2025', 'up-home-guard-2026', 'haryana-hpsc-hcs-2026', 'rbi-officer-grade-b-2026',
    'rrb-technician-cen-02-2026'
]

found = {}
slug_to_job = { (j.get('id') or j.get('slug')): j for j in all_jobs }

for t in targets:
    if t in slug_to_job:
        found[t] = slug_to_job[t].get('title')

print(f"Matched {len(found)} out of {len(targets)} targets:")
for k, v in found.items():
    print(f"  {k} -> {v}")
