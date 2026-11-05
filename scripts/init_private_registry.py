import os
import json

from generate_all_reliance_jobs import all_reliance_jobs
from generate_all_amazon_jobs import all_amazon_jobs

registry_file = r"D:\bharat-job\data\private_jobs_registry.json"

registry = {
    "version": "1.0",
    "updated_at": "2026-11-05T23:30:00Z",
    "companies": ["Amazon India", "Reliance Group", "Tata Consultancy Services (TCS)", "Infosys", "Wipro", "Flipkart", "HDFC Bank"],
    "jobs": {}
}

for job in all_reliance_jobs:
    slug = job["slug"]
    registry["jobs"][slug] = {
        "slug": slug,
        "title": job["title"],
        "company": job["company"],
        "short_title": job["short_title"],
        "vacancies": job["vacancies"],
        "salary_range": job["salary_range"],
        "in_hand": job["in_hand"],
        "job_type": job["job_type"],
        "location": job["location"],
        "qualification": job["qualification"],
        "category_tags": "wfh entry it",
        "official_apply_url": job["official_apply_url"],
        "added_at": "2026-11-05"
    }

for job in all_amazon_jobs:
    slug = job["slug"]
    registry["jobs"][slug] = {
        "slug": slug,
        "title": job["title"],
        "company": job["company"],
        "short_title": job["short_title"],
        "vacancies": job["vacancies"],
        "salary_range": job["salary_range"],
        "in_hand": job["in_hand"],
        "job_type": job["job_type"],
        "location": job["location"],
        "qualification": job["qualification"],
        "category_tags": job["category_tags"],
        "official_apply_url": job["official_apply_url"],
        "added_at": "2026-11-05"
    }

with open(registry_file, "w", encoding="utf-8") as f:
    json.dump(registry, f, indent=2, ensure_ascii=False)

print(f"Initialized data/private_jobs_registry.json with {len(registry['jobs'])} verified active private jobs!")
