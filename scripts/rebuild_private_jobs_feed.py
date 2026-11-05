import os
import sys

sys.path.append(r"D:\bharat-job\scripts")
from generate_all_reliance_jobs import all_reliance_jobs
from generate_all_amazon_jobs import all_amazon_jobs
from generate_all_gig_jobs import gig_jobs

# Zomato, Blinkit, Rapido, Swiggy, Instamart, Amazon, Reliance
all_jobs = gig_jobs + all_amazon_jobs + all_reliance_jobs
print(f"Total jobs to render into feed: {len(all_jobs)}")

feed_path = r"D:\bharat-job\frontend\private-jobs.html"
with open(feed_path, "r", encoding="utf-8") as f:
    feed = f.read()

# Generate clean, balanced cards
cards_html = []
for job in all_jobs:
    slug = job["slug"]
    pdf = slug.replace(".html", ".pdf")
    company = job["company"].split("(")[0].strip()
    short_title = job["short_title"]
    title = job["title"]
    vacancies = job["vacancies"]
    salary_range = job["salary_range"].split("Per")[0].strip()
    in_hand = job["in_hand"].split("+")[0].strip()
    location = job["location"]
    if len(location) > 42: location = location[:40] + "..."
    qualification = job["qualification"]
    if len(qualification) > 38: qualification = qualification[:36] + "..."
    min_age = job["min_age"]
    max_age = job["max_age"]
    cat = job.get("category_tags", "entry")
    logo = job.get("logo_file", "logo-amazon.svg")

    is_wfh = "wfh" in cat
    badge_pill = '<span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Work From Home</span>' if is_wfh else '<span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Verified MNC</span>'

    card = f"""
                        <!-- {short_title} -->
                        <div class="job-item py-4 sm:py-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3.5 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 sm:p-4 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="{cat}">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/{logo}" alt="{company}" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold px-2 py-0.5 rounded text-[10px]">{company}</span>
                                        {badge_pill}
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">{salary_range}</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/{slug}" class="hover:underline">
                                            {title}
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        {company} &bull; {vacancies} &bull; {short_title}
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; {location}</span>
                                        <span>&#127891; {qualification}</span>
                                        <span>&#128197; Age: {min_age}-{max_age} Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">{in_hand}</span>
                                <div class="flex items-center gap-1.5">
                                    <button onclick="openPdfModal('assets/docs/{pdf}', '{short_title}')" class="px-2.5 py-1.5 rounded-lg border border-emerald-300 dark:border-emerald-700 bg-emerald-50 dark:bg-emerald-950/60 hover:bg-emerald-100 dark:hover:bg-emerald-900 text-emerald-800 dark:text-emerald-200 text-xs font-bold transition-colors inline-flex items-center gap-1 shadow-2xs" title="View PDF Online without downloading">
                                        <span>&#128065; View PDF</span>
                                    </button>
                                    <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>"""
    cards_html.append(card)

new_cards_block = "\n".join(cards_html)

start_marker = '<div id="privateJobsList" class="flex flex-col divide-y divide-slate-100 dark:divide-slate-800">'
start_idx = feed.find(start_marker)
end_marker = '<!-- RIGHT COLUMN: CORPORATE SIDEBAR'
end_idx = feed.find(end_marker)

if start_idx != -1 and end_idx != -1:
    left_column_closing = "\n                    </div>\n                </div>\n            </div>\n\n            "
    feed = feed[:start_idx + len(start_marker)] + "\n" + new_cards_block + left_column_closing + feed[end_idx:]
    print("Replaced entire privateJobsList cleanly!")
else:
    print(f"Markers not found! start_idx={start_idx}, end_idx={end_idx}")

# Also update the top header nav links to hook up filtering
old_nav = """                    <a href="#work-from-home" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Work From Home</a>
                    <a href="#it-freshers" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">IT &amp; Software</a>
                    <a href="#banking-careers" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Banking &amp; Finance</a>
                    <a href="#walk-in-drives" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Fresher Drives</a>"""

new_nav = """                    <a href="javascript:void(0)" onclick="filterCategory('wfh')" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Work From Home</a>
                    <a href="javascript:void(0)" onclick="filterCategory('it')" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">IT &amp; Software</a>
                    <a href="javascript:void(0)" onclick="filterCategory('banking')" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Banking &amp; Finance</a>
                    <a href="javascript:void(0)" onclick="filterCategory('entry')" class="hover:text-emerald-600 px-3 py-1.5 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">Fresher Drives</a>"""

if old_nav in feed:
    feed = feed.replace(old_nav, new_nav)
    print("Updated top nav links with filterCategory handlers!")

with open(feed_path, "w", encoding="utf-8") as f:
    f.write(feed)

print("Saved updated frontend/private-jobs.html!")
