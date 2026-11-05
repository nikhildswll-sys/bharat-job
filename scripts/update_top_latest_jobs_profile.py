import sys
import os
import json

BASE_DIR = r"D:\bharat-job"
sys.path.insert(0, BASE_DIR)

import generate_all

FRONTEND_POSTS = os.path.join(BASE_DIR, "frontend", "posts")
PUBLIC_POSTS = os.path.join(BASE_DIR, "public", "posts")

# Read home_data.js to get exact top jobs shown on homepage
home_data_path = os.path.join(BASE_DIR, "frontend", "home_data.js")
with open(home_data_path, "r", encoding="utf-8") as f:
    c = f.read()
idx = c.find("[")
home_jobs = json.loads(c[idx:c.rfind("]")+1])

# Also load master_index to have full data objects
master_path = os.path.join(BASE_DIR, "data", "master_index.json")
with open(master_path, "r", encoding="utf-8") as f:
    master_index = json.load(f)

master_by_slug = {j.get("slug"): j for j in master_index if j.get("slug")}

top_slugs = [
    "rrb-isolated-categories-2026",
    "rrb-ntpc-inter-level-07-2026",
    "rrc-cr-apprentice-2026",
    "upsssc-junior-engineer-je-mechanical-2026",
    "rrb-ntpc-graduate-level-06-2026",
    "afcat-01-2027-nov26",
    "upsc-nda-2-2026",
    "upsssc-pet-2026",
    "bpsc-school-teacher-tre-4-0-2026"
]

print(f"Generating rich bilingual Job Profile section for {len(top_slugs)} top jobs...")

for slug in top_slugs:
    job = master_by_slug.get(slug)
    if not job:
        # Check in home_jobs
        matched = [hj for hj in home_jobs if hj.get("slug") == slug]
        if matched:
            job = matched[0]
    
    if not job:
        print(f"Skipping {slug} (not found)")
        continue

    # Ensure slug is present
    job["slug"] = slug

    html_content = generate_all.render_post_page(job)

    # Save to frontend/posts/{slug}.html
    f_path = os.path.join(FRONTEND_POSTS, f"{slug}.html")
    with open(f_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    if os.path.exists(PUBLIC_POSTS):
        p_path = os.path.join(PUBLIC_POSTS, f"{slug}.html")
        with open(p_path, "w", encoding="utf-8") as f:
            f.write(html_content)

    # Verify presence of the new section
    has_section = "Job Profile &amp; Nature of Work" in html_content or "Job Profile & Nature of Work" in html_content
    has_hindi = "पद विवरण एवं कार्य" in html_content
    print(f"[OK] Generated: {slug} (Section: {has_section}, Hindi: {has_hindi})")

print("All top latest jobs updated with bilingual Job Profile section!")
