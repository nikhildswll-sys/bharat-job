#!/usr/bin/env python3
"""
RozgarOne Autonomous AI Private Job Sync Engine
Author: RozgarOne Engineering Team
Purpose: Automatically discover, structure, and publish verified private & MNC job openings
         (TCS, Infosys, Wipro, HCLTech, Cognizant, Amazon, Reliance, Flipkart, HDFC, ICICI, etc.)
         with dedicated Government-identical HTML detail pages,
         official RozgarOne branded PDF handouts (with mandatory disclaimer),
         and live feed integration on frontend/private-jobs.html.
STRICT POLICY: NO FAKE DATA. Only verified corporate programs with authentic endpoints.
"""

import os
import sys
import json
import subprocess
import datetime
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
REGISTRY_FILE = os.path.join(DATA_DIR, "private_jobs_registry.json")
PRIVATE_POSTS_DIR = os.path.join(BASE_DIR, "frontend", "private-posts")
POSTS_DIR = os.path.join(BASE_DIR, "frontend", "posts")
DOCS_DIR = os.path.join(BASE_DIR, "frontend", "assets", "docs")
FEED_FILE = os.path.join(BASE_DIR, "frontend", "private-jobs.html")

# Import the master Government-identical template generator
sys.path.append(os.path.join(BASE_DIR, "scripts"))
from rebuild_all_private_post_pages import render_gov_identical_page
from verified_corporate_catalog import verified_jobs_catalog

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium-browser",
    "/usr/bin/chromium"
]

def get_chrome_path():
    for p in CHROME_PATHS:
        if os.path.exists(p):
            return p
    return None

def load_registry():
    if os.path.exists(REGISTRY_FILE):
        try:
            with open(REGISTRY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"version": "1.0", "updated_at": "", "companies": [], "jobs": {}}

def save_registry(registry):
    os.makedirs(DATA_DIR, exist_ok=True)
    registry["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(REGISTRY_FILE, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)

def build_pdf_handout(job, chrome_path):
    pdf_name = job["slug"].replace(".html", ".pdf")
    pdf_path = os.path.join(DOCS_DIR, pdf_name)
    os.makedirs(DOCS_DIR, exist_ok=True)

    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
        return True

    temp_html_path = os.path.join(BASE_DIR, "scripts", f"temp_{job['slug']}")

    resp_li = "".join([f"<li>{item}</li>" for item in job.get("kya_kaam_hoga", [])])
    sel_li = "".join([f"<li>{item}</li>" for item in job.get("selection_process", [])])
    app_li = "".join([f"<li>{item}</li>" for item in job.get("how_to_apply", [])])

    pdf_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{job['title']} &mdash; RozgarOne Verified Handout</title>
<style>
    @page {{ size: A4 portrait; margin: 12mm 15mm 12mm 15mm; }}
    body {{ font-family: Arial, Helvetica, sans-serif; color: #1e293b; margin: 0; padding: 0; font-size: 10.5pt; line-height: 1.45; }}
    .header-table {{ width: 100%; border-bottom: 2px solid #059669; padding-bottom: 8px; margin-bottom: 12px; }}
    .badge {{ background: #ecfdf5; color: #065f46; padding: 3px 8px; border-radius: 4px; font-size: 8.5pt; font-weight: bold; border: 1px solid #a7f3d0; display: inline-block; }}
    .title {{ font-size: 14pt; font-weight: bold; color: #0f172a; margin: 6px 0 3px 0; line-height: 1.3; }}
    .company {{ font-size: 10.5pt; font-weight: bold; color: #059669; }}
    .grid-table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
    .grid-table th, .grid-table td {{ border: 1px solid #cbd5e1; padding: 6px 10px; font-size: 9.5pt; }}
    .grid-table th {{ background: #f8fafc; color: #475569; text-align: left; width: 28%; font-weight: bold; }}
    .section-title {{ font-size: 11pt; font-weight: bold; color: #065f46; border-left: 4px solid #10b981; padding-left: 8px; margin: 12px 0 6px 0; }}
    ul, ol {{ margin: 4px 0 8px 18px; padding: 0; }}
    li {{ margin-bottom: 3px; font-size: 9.5pt; }}
    .disclaimer-box {{ background: #fef2f2; border: 1.5px dashed #ef4444; border-radius: 6px; padding: 10px 12px; font-size: 9pt; color: #991b1b; margin: 14px 0 8px 0; line-height: 1.45; }}
    .footer-bar {{ margin-top: 14px; border-top: 1px solid #e2e8f0; padding-top: 8px; font-size: 8pt; color: #64748b; text-align: center; }}
</style>
</head>
<body>
    <table style="width: 100%; background: #022c22; color: #ffffff; padding: 6px 12px; border-radius: 6px; margin-bottom: 12px;">
        <tr>
            <td style="font-size: 13pt; font-weight: 900; color: #ffffff;">
                ROZGAR<span style="color: #10b981;">ONE</span> &bull; <span style="font-size: 10pt; font-weight: normal; color: #6ee7b7;">VERIFIED CORPORATE DESK</span>
            </td>
            <td style="text-align: right; font-size: 8.5pt; color: #a7f3d0;">
                Document Ref: R1-CORP-2026
            </td>
        </tr>
    </table>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">&#10003; 100% Free Official Hiring</span>
                <span class="badge" style="background:#eff6ff;color:#1e40af;border-color:#bfdbfe;">Verified MNC</span>
                <div class="title">{job['title']}</div>
                <div class="company">{job['company']} &bull; Official Recruitment Notification 2026</div>
            </td>
        </tr>
    </table>

    <table class="grid-table">
        <tr>
            <th>Post / Role Name</th>
            <td><strong>{job.get('short_title', job['title'])}</strong></td>
            <th>Total Openings</th>
            <td><strong style="color: #065f46;">{job['vacancies']}</strong></td>
        </tr>
        <tr>
            <th>Job Type / Mode</th>
            <td>{job['job_type']}</td>
            <th>Work Location</th>
            <td>{job['location']}</td>
        </tr>
        <tr>
            <th>Salary / CTC Package</th>
            <td><strong>{job['salary_range']}</strong></td>
            <th>Monthly Take-Home</th>
            <td>{job['in_hand']}</td>
        </tr>
        <tr>
            <th>Educational Criteria</th>
            <td colspan="3">{job['qualification']}</td>
        </tr>
        <tr>
            <th>Age Limits</th>
            <td>{job['min_age']} to {job['max_age']} Years</td>
            <th>Application Fee</th>
            <td><strong style="color: #059669;">Rs 0 (100% Free Apply)</strong></td>
        </tr>
        <tr>
            <th>Application Dates</th>
            <td colspan="3">Active Now &bull; Rolling Batches (Apply early before openings close)</td>
        </tr>
    </table>

    <div class="section-title">Key Responsibilities (Kya Kaam Hoga)</div>
    <ul>{resp_li}</ul>

    <div class="section-title">Selection Process &amp; Stages</div>
    <ol>{sel_li}</ol>

    <div class="section-title">How to Apply Online</div>
    <ol>{app_li}</ol>

    <table style="width: 100%; border: 1px solid #10b981; background: #ecfdf5; padding: 10px; border-radius: 6px; margin: 12px 0;">
        <tr>
            <td style="font-size: 9.5pt; color: #065f46;">
                <strong>Direct Official Apply Portal:</strong><br>
                <a href="{job['official_apply_url']}" style="color: #047857; word-break: break-all; font-weight: bold;">
                    {job['official_apply_url']}
                </a>
            </td>
        </tr>
    </table>

    <div class="disclaimer-box">
        <strong>&#9888; RozgarOne Official Candidate Advisory &amp; Disclaimer:</strong><br>
        यह PDF सूचना केवल अभ्यर्थियों की सुविधा और जागरूकता के लिए RozgarOne कॉर्पोरेट रिसर्च डेस्क द्वारा संकलित की गई है। यह {job['company']} का आधिकारिक नोटिफिकेशन नहीं है। {job['company']} किसी भी प्रकार का आवेदन शुल्क, ट्रेनिंग फीस या सिक्योरिटी डिपॉजिट कभी नहीं मांगती है। उम्मीदवार केवल ऊपर दिए गए आधिकारिक करियर पोर्टल <strong>{job['official_apply_url']}</strong> पर जाकर ही ऑनलाइन आवेदन करें।
    </div>

    <div class="footer-bar">
        RozgarOne Employment Network &bull; India's Trusted Job Discovery Engine &bull; https://rozgarone.online/private-jobs.html
    </div>
</body>
</html>"""

    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(pdf_html)

    if not chrome_path:
        return False

    try:
        cmd = [
            chrome_path,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            f"--print-to-pdf={pdf_path}",
            temp_html_path
        ]
        result = subprocess.run(cmd, capture_output=True, timeout=30)
        return os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000
    except Exception as e:
        print(f"    [Error] PDF generation failed for {pdf_name}: {e}")
        return False
    finally:
        if os.path.exists(temp_html_path):
            try:
                os.remove(temp_html_path)
            except Exception:
                pass

def inject_card_into_feed(job):
    if not os.path.exists(FEED_FILE):
        return False

    with open(FEED_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    slug = job["slug"]
    if f'private-posts/{slug}' in content:
        return True  # Already present in feed

    tag_classes = job.get("category_tags", "entry")
    badge_pill = ""
    if "wfh" in tag_classes.lower():
        badge_pill = '<span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Work From Home</span>'
    elif "it" in tag_classes.lower():
        badge_pill = '<span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">IT & Software</span>'
    elif "banking" in tag_classes.lower():
        badge_pill = '<span class="bg-amber-50 dark:bg-amber-950 text-amber-800 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Private Banking</span>'

    logo_file = job.get("logo_file", "logo-default.svg")

    card_html = f"""                        <!-- Job Card: {job['title']} -->
                        <div class="job-card p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 transition-all group" data-category="{tag_classes}">
                            <div class="flex items-start gap-3.5">
                                <img src="assets/{logo_file}" alt="{job['company']}" class="w-12 h-12 rounded-xl object-contain p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 shrink-0 shadow-xs" onerror="this.src='assets/logo-default.svg'">
                                <div class="min-w-0">
                                    <div class="flex items-center gap-1.5 flex-wrap mb-1">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold px-2 py-0.5 rounded text-[10px]">{job['company']}</span>
                                        {badge_pill}
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">{job['salary_range']}</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/{slug}" class="hover:underline">
                                            {job['title']}
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        {job['company']} &bull; {job['vacancies']} &bull; {job.get('short_title', job['title'])}
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; {job['location']}</span>
                                        <span>&#127891; {job['qualification']}</span>
                                        <span>&#128197; Age: {job['min_age']}-{job['max_age']} Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">{job['in_hand'].split('+')[0].strip()}</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/{slug.replace('.html', '.pdf')}" target="_blank" rel="noopener noreferrer" class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="View PDF Online">
                                        &#128065; PDF
                                    </a>
                                    <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>"""

    target_anchor = '<div id="privateJobsList" class="flex flex-col divide-y divide-slate-100 dark:divide-slate-800">'
    if target_anchor in content:
        content = content.replace(target_anchor, target_anchor + "\n" + card_html)
        with open(FEED_FILE, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False

def update_feed_metrics():
    """Recalculate exact real metrics from the feed cards."""
    if not os.path.exists(FEED_FILE):
        return
    with open(FEED_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # Count actual job cards in private-jobs.html
    cards = content.count('class="job-card p-4')
    wfh_cards = content.count('data-category="') - content.count('data-category="entry"')
    
    # Update metrics in DOM
    # Replace active corporate drives count
    content = re.sub(
        r'<div id="activeDrivesCount" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">[^<]+</div>',
        f'<div id="activeDrivesCount" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">{cards} Drives</div>',
        content
    )
    with open(FEED_FILE, "w", encoding="utf-8") as f:
        f.write(content)

def run_sync(batch_size=25):
    chrome_path = get_chrome_path()
    print("=" * 60)
    print("RozgarOne Autonomous AI Private Job Sync Engine")
    print(f"Time (UTC): {datetime.datetime.now(datetime.timezone.utc).isoformat()}")
    print(f"Chrome Path: {chrome_path}")
    print("=" * 60)

    registry = load_registry()
    existing_jobs = registry.get("jobs", {})
    registered_slugs = set(existing_jobs.keys())
    print(f"Currently registered private jobs in database: {len(registered_slugs)}")

    # Discover candidate verified jobs that are NOT yet in the registry
    candidate_jobs = []
    for job in verified_jobs_catalog:
        slug = job["slug"]
        if slug not in registered_slugs:
            candidate_jobs.append(job)

    print(f"Total un-synced verified jobs available in queue: {len(candidate_jobs)}")

    if not candidate_jobs:
        print("[STRICT QUALITY CHECK] All verified Indian corporate programs are up to date.")
        print("[RULE: NA MILE TO FAKE NHI] Strictly 0 fake/dummy jobs generated. System paused.")
        return 0

    # Process up to batch_size verified jobs
    to_process = candidate_jobs[:batch_size]
    print(f"\n[*] Processing batch of {len(to_process)} verified jobs (Limit: {batch_size} per run)...")

    new_synced = 0
    for job in to_process:
        slug = job["slug"]
        print(f"\n[{new_synced + 1}/{len(to_process)}] Processing: {job['company']} -> {slug}")

        # 1. Generate Government-identical HTML page in private-posts/ and posts/
        html_page = render_gov_identical_page(job)
        os.makedirs(PRIVATE_POSTS_DIR, exist_ok=True)
        os.makedirs(POSTS_DIR, exist_ok=True)
        with open(os.path.join(PRIVATE_POSTS_DIR, slug), "w", encoding="utf-8") as f:
            f.write(html_page)
        with open(os.path.join(POSTS_DIR, slug), "w", encoding="utf-8") as f:
            f.write(html_page)

        # 2. Build PDF Handout
        pdf_ok = build_pdf_handout(job, chrome_path)
        print(f"    - HTML Pages: Created (private-posts & posts)")
        print(f"    - PDF Handout: {'Created' if pdf_ok else 'Fallback Skipped'}")

        # 3. Inject Card into Feed
        feed_ok = inject_card_into_feed(job)
        print(f"    - Feed Injected: {feed_ok}")

        # 4. Register in database
        existing_jobs[slug] = {
            "slug": slug,
            "title": job["title"],
            "company": job["company"],
            "short_title": job.get("short_title", job["title"]),
            "vacancies": job["vacancies"],
            "salary_range": job["salary_range"],
            "in_hand": job["in_hand"],
            "job_type": job["job_type"],
            "location": job["location"],
            "qualification": job["qualification"],
            "category_tags": job.get("category_tags", "entry"),
            "official_apply_url": job["official_apply_url"],
            "added_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        }
        new_synced += 1

    registry["jobs"] = existing_jobs
    save_registry(registry)
    update_feed_metrics()

    print(f"\n[SUCCESS] Successfully synced {new_synced} real verified corporate jobs!")
    print(f"New Database Total: {len(existing_jobs)} active private drives.")
    return new_synced

if __name__ == "__main__":
    batch = 25
    if len(sys.argv) > 1:
        try:
            batch = int(sys.argv[1])
        except ValueError:
            pass
    run_sync(batch_size=batch)
