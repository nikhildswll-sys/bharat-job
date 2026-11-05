import os
import sys
import json

sys.path.append(r"D:\bharat-job\scripts")
from generate_all_gig_jobs import gig_jobs

feed_path = r"D:\bharat-job\frontend\private-jobs.html"
registry_path = r"D:\bharat-job\data\private_jobs_registry.json"

with open(feed_path, "r", encoding="utf-8") as f:
    feed_content = f.read()

# Build feed card HTML for all 15 gig jobs
cards_html_list = []

for job in gig_jobs:
    slug = job["slug"]
    pdf_file = slug.replace(".html", ".pdf")
    company = job["company"]
    short_title = job["short_title"]
    title = job["title"]
    logo = job["logo_file"]
    salary_range = job["salary_range"]
    in_hand = job["in_hand"].split("+")[0].strip()
    location = job["location"]
    qualification = job["qualification"]
    min_age = job["min_age"]
    max_age = job["max_age"]
    cat = job["category_tags"]

    is_wfh = "wfh" in cat
    badge_pill = '<span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Work From Home</span>' if is_wfh else '<span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Quick Commerce / Delivery</span>'

    card = f"""
                        <!-- {short_title} -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="{cat}">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/{logo}" alt="{company}" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold px-2 py-0.5 rounded text-[10px]">{company.split('(')[-1].replace(')', '')}</span>
                                        {badge_pill}
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">{salary_range.split('Per')[0].strip()}</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/{slug}" class="hover:underline">
                                            {title}
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        {company} &bull; {job['vacancies']} &bull; {short_title}
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; {location[:35]}...</span>
                                        <span>&#127891; {qualification[:30]}...</span>
                                        <span>&#128197; Age: {min_age}-{max_age} Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">{in_hand}</span>
                                <div class="flex items-center gap-1.5">
                                    <button onclick="openPdfModal('assets/docs/{pdf_file}', '{short_title}')" class="px-2.5 py-1.5 rounded-lg border border-emerald-300 dark:border-emerald-700 bg-emerald-50 dark:bg-emerald-950/60 hover:bg-emerald-100 dark:hover:bg-emerald-900 text-emerald-800 dark:text-emerald-200 text-xs font-bold transition-colors inline-flex items-center gap-1 shadow-2xs" title="View PDF Online without downloading">
                                        <span>&#128065; View PDF</span>
                                    </button>
                                    <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>"""
    cards_html_list.append(card)

all_gig_cards_str = "\n".join(cards_html_list)

# Inject into private-jobs.html right at the top of privateJobsList
target = '<div id="privateJobsList" class="flex flex-col divide-y divide-slate-100 dark:divide-slate-800">'

if target in feed_content:
    feed_content = feed_content.replace(target, target + "\n" + all_gig_cards_str)
    # Update count to 25,000+
    feed_content = feed_content.replace('15,200+', '28,500+')
    with open(feed_path, "w", encoding="utf-8") as f:
        f.write(feed_content)
    print("Injected all 15 gig jobs into frontend/private-jobs.html!")
else:
    print("Target container not found in private-jobs.html!")

# Update registry
if os.path.exists(registry_path):
    with open(registry_path, "r", encoding="utf-8") as f:
        registry = json.load(f)
else:
    registry = {"version": "1.0", "updated_at": "", "companies": [], "jobs": {}}

for c in ["Zomato", "Blinkit", "Rapido", "Swiggy", "Swiggy Instamart"]:
    if c not in registry.get("companies", []):
        registry["companies"].append(c)

for job in gig_jobs:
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

with open(registry_path, "w", encoding="utf-8") as f:
    json.dump(registry, f, indent=2, ensure_ascii=False)

print(f"Updated registry: Total jobs now = {len(registry['jobs'])}!")
