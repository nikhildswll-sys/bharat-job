import json

with open('frontend/data.js', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('[')
end = text.rfind(']')
all_jobs = json.loads(text[start:end+1])
slug_map = { (j.get('id') or j.get('slug')): j for j in all_jobs }

expected = [
    ("rrb-section-controller-03-2026", "RRB Section Controller Answer Key 2026 – Out"),
    ("isro-various-post-jul26", "ISRO Assistant & Junior Personal Assistant Result 2026 – Out"),
    ("up-home-guard-2026", "UP Home Guard Final Marks 2026 – Out"),
    ("ccl-various-post-july26", "CCI Various Post Result 2026 – Out"),
    ("ssc-gd-constable-2026", "SSC GD Constable Revised Result 2026 – Out"),
    ("upsc-cds-ii-exam-2026", "UPSC CDS-II Result 2026 – Out"),
    ("haryana-hpsc-hcs-2026", "HPSC HCS Final Result 2026"),
    ("upsc-geo-scientist-2021", "UPSC Geo Scientist Final Result 2026"),
    ("rbi-officer-grade-b-2026", "RBI Officer Grade-B Final Result 2026"),
    ("rrb-technician-cen-02-2026", "Railway RRB Technician Answer Key 2026 – Out"),
    ("sbi-po-june26", "SBI PO Mains Result 2026"),
    ("up-police-constable-jan26", "UP Police Constable Final Result 2026"),
    ("ssb-hc-ministerial-jul21", "SSB HC (Ministerial) Result 2026 – Out"),
    ("upsc-nda-ii-exam-2026", "UPSC NDA II Result (Name Wise) 2026 – Out")
]

print("Checking presence of the 14 sarkariresult.com.cm results:")
for slug, title in expected:
    if slug in slug_map:
        j = slug_map[slug]
        print(f"  FOUND: {slug} -> '{j.get('title')}'")
    else:
        print(f"  MISSING: {slug}")
