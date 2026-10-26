import re

new_results_order = [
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

formatted_list = ",\n    ".join([f'"{x}"' for x in new_results_order])
replacement = f'"results": [\n    {formatted_list}\n  ]'

with open('frontend/sarkari_order.js', 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'"results":\s*\[[\s\S]*?\]', replacement, content)

with open('frontend/sarkari_order.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated frontend/sarkari_order.js with fresh live results sequence!")
