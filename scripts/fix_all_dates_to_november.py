import os
import re

files_to_fix = [
    r"D:\bharat-job\scripts\generate_all_amazon_jobs.py",
    r"D:\bharat-job\scripts\generate_all_reliance_jobs.py",
    r"D:\bharat-job\scripts\generate_all_gig_jobs.py",
    r"D:\bharat-job\scripts\verified_corporate_catalog.py"
]

date_replacements = [
    (r'"start_date":\s*"[^"]+"', '"start_date": "01 November 2026"'),
    (r'"last_date":\s*"[^"]*January[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*February[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*March[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*April[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*May[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*June[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"'),
    (r'"last_date":\s*"[^"]*July[^"]*"', '"last_date": "15 December 2026 (Winter Intake)"'),
    (r'"last_date":\s*"[^"]*August[^"]*"', '"last_date": "15 December 2026 (Winter Intake)"'),
    (r'"last_date":\s*"[^"]*September[^"]*"', '"last_date": "31 December 2026 (Rolling Hiring / Ongoing Batches)"'),
    (r'"last_date":\s*"[^"]*October[^"]*"', '"last_date": "30 November 2026 (Active November Batch)"')
]

for fpath in files_to_fix:
    if os.path.exists(fpath):
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
        
        for pat, rep in date_replacements:
            content = re.sub(pat, rep, content)
            
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Fixed dates in: {os.path.basename(fpath)}")

print("All source generator dates successfully updated to current November 2026 onwards!")
