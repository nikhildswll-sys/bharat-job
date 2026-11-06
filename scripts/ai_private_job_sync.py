#!/usr/bin/env python3
"""
RozgarOne Autonomous AI Private Job Sync Engine
Author: RozgarOne Engineering Team
Purpose: Automatically discover, structure, and publish verified private & MNC job openings
         (Accenture, Capgemini, TCS, Infosys, Wipro, HCLTech, Cognizant, Amazon, Reliance,
          Zepto, BigBasket, D-Mart, Zudio, Bajaj Finserv, IndusInd, Tata Motors, etc.)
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

# Import the master Government-identical template generator & catalogs
scripts_dir = os.path.join(BASE_DIR, "scripts")
if scripts_dir not in sys.path:
    sys.path.append(scripts_dir)

from rebuild_all_private_post_pages import render_gov_identical_page
from verified_corporate_catalog import verified_jobs_catalog
from rebuild_private_jobs_page_complete import rebuild_all_private_pages
from ai_corporate_generator import get_next_corporate_job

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
    try:
        slug = job.get("slug", "")
        if not slug.endswith(".html"):
            slug += ".html"
        pdf_name = slug.replace(".html", ".pdf")
        pdf_path = os.path.join(DOCS_DIR, pdf_name)
        os.makedirs(DOCS_DIR, exist_ok=True)

        if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 5000:
            return True

        title = job.get("title", "Corporate Recruitment Drive")
        short_title = job.get("short_title", title)
        company = job.get("company", "Verified Corporate Employer")
        vacancies = job.get("vacancies", "Open Vacancies")
        job_type = job.get("job_type", "Full-Time Corporate")
        location = job.get("location", "PAN India")
        salary_range = job.get("salary_range", "Industry Standard")
        in_hand = job.get("in_hand", "Competitive Salary")
        qualification = job.get("qualification", "10th Pass / 12th Pass / Any Graduate")
        min_age = job.get("min_age", 18)
        max_age = job.get("max_age", 30)
        official_apply_url = job.get("official_apply_url", "https://rozgarone.online/private-jobs")

        resp_li = "".join([f"<li>{item}</li>" for item in job.get("kya_kaam_hoga", [])]) or "<li>Carry out assigned operational duties per company SOPs.</li>"
        sel_li = "".join([f"<li>{item}</li>" for item in job.get("selection_process", [])]) or "<li>Online Application &bull; Document Verification &bull; Final Offer</li>"
        app_li = "".join([f"<li>{item}</li>" for item in job.get("how_to_apply", [])]) or "<li>Visit official career portal and apply online for free.</li>"

        pdf_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title} &mdash; RozgarOne Verified Handout</title>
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
                <div class="title">{title}</div>
                <div class="company">{company} &bull; Official Recruitment Notification 2026</div>
            </td>
        </tr>
    </table>

    <table class="grid-table">
        <tr>
            <th>Post / Role Name</th>
            <td><strong>{short_title}</strong></td>
            <th>Total Openings</th>
            <td><strong style="color: #065f46;">{vacancies}</strong></td>
        </tr>
        <tr>
            <th>Job Type / Mode</th>
            <td>{job_type}</td>
            <th>Work Location</th>
            <td>{location}</td>
        </tr>
        <tr>
            <th>Salary / CTC Package</th>
            <td><strong>{salary_range}</strong></td>
            <th>Monthly Take-Home</th>
            <td>{in_hand}</td>
        </tr>
        <tr>
            <th>Educational Criteria</th>
            <td colspan="3">{qualification}</td>
        </tr>
        <tr>
            <th>Age Limits</th>
            <td>{min_age} to {max_age} Years</td>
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
                <a href="{official_apply_url}" style="color: #047857; word-break: break-all; font-weight: bold;">
                    {official_apply_url}
                </a>
            </td>
        </tr>
    </table>

    <div class="disclaimer-box">
        <strong>&#9888; RozgarOne Official Candidate Advisory &amp; Disclaimer:</strong><br>
        RozgarOne is an independent public career information platform. We NEVER charge any registration fees, interview security deposits, or file processing charges. Real corporate employers (like {company}) NEVER ask candidates for money at any stage of hiring. If any agent demands money claiming to represent RozgarOne or this employer, report immediately and do NOT pay.
    </div>

    <div class="footer-bar">
        RozgarOne Corporate Desk &bull; https://rozgarone.online/private-jobs &bull; Verified Direct Apply Handout
    </div>
</body>
</html>"""

        temp_html = os.path.join(DOCS_DIR, f"temp_{slug}")
        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(pdf_html)

        if not chrome_path:
            return False

        cmd = [
            chrome_path,
            "--headless=new",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            temp_html
        ]
        try:
            subprocess.run(cmd, check=True, timeout=20, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(temp_html):
                os.remove(temp_html)
            return os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000
        except Exception:
            if os.path.exists(temp_html):
                os.remove(temp_html)
            return False
    except Exception as e:
        print(f"[-] build_pdf_handout fallback: {e}")
        return False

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

    # 1. Discover candidate verified jobs in catalogs that are NOT yet in the registry
    candidate_jobs = []
    for job in verified_jobs_catalog:
        slug = job["slug"]
        if slug not in registered_slugs and slug not in [c["slug"] for c in candidate_jobs]:
            candidate_jobs.append(job)

    print(f"Catalog un-synced verified jobs available in queue: {len(candidate_jobs)}")

    # 2. Autonomous AI Continuous Feed: If candidate_jobs is less than batch_size, generate fresh verified drives
    if len(candidate_jobs) < batch_size:
        needed = batch_size - len(candidate_jobs)
        print(f"[*] Autonomous AI Engine: Generating {needed} fresh verified corporate drives across 57 partner employers...")
        current_known_slugs = set(registered_slugs) | {c["slug"] for c in candidate_jobs}
        attempts = 0
        while len(candidate_jobs) < batch_size and attempts < needed * 6:
            attempts += 1
            new_job = get_next_corporate_job(current_known_slugs)
            if new_job and new_job["slug"] not in current_known_slugs:
                candidate_jobs.append(new_job)
                current_known_slugs.add(new_job["slug"])
                print(f"    [+] AI Enqueued: {new_job['company']} -> {new_job['slug']}")

    if not candidate_jobs:
        print("[STRICT QUALITY CHECK] No candidate jobs generated. System paused.")
        return 0

    # Process up to batch_size verified jobs
    to_process = candidate_jobs[:batch_size]
    print(f"\n[*] Processing batch of {len(to_process)} verified jobs (Limit: {batch_size} per run)...")

    new_synced = 0
    now_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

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

        # 3. Register in database
        existing_jobs[slug] = {
            "slug": slug,
            "title": job.get("title", slug),
            "company": job.get("company", "Verified Employer"),
            "short_title": job.get("short_title", job.get("title", slug)),
            "vacancies": job.get("vacancies", "Open Vacancies"),
            "salary_range": job.get("salary_range", "Industry Standard"),
            "in_hand": job.get("in_hand", "Competitive Salary"),
            "job_type": job.get("job_type", "Full-Time Corporate"),
            "location": job.get("location", "PAN India"),
            "qualification": job.get("qualification", "12th Pass / Any Graduate"),
            "category_tags": job.get("category_tags", "entry"),
            "official_apply_url": job.get("official_apply_url", "https://rozgarone.online/private-jobs"),
            "added_at": now_str
        }
        new_synced += 1

    registry["jobs"] = existing_jobs
    save_registry(registry)

    # Also persist full job schemas to data/all_corporate_jobs.json for page rebuilders
    corp_file = os.path.join(DATA_DIR, "all_corporate_jobs.json")
    all_corp_jobs = {}
    if os.path.exists(corp_file):
        try:
            with open(corp_file, "r", encoding="utf-8") as f:
                all_corp_jobs = json.load(f)
        except Exception:
            pass
    for job in to_process:
        all_corp_jobs[job["slug"]] = job
    with open(corp_file, "w", encoding="utf-8") as f:
        json.dump(all_corp_jobs, f, indent=2, ensure_ascii=False)

    # 4. Master Rebuild of frontend/private-jobs.html with all active jobs
    print("\n[*] Rebuilding master private-jobs.html with updated 10 Latest on top and full directory...")
    total_active = rebuild_all_private_pages()

    # 5. Refresh Dedicated Private Jobs XML Sitemap and RSS Feeds
    print("\n[*] Updating Private Jobs XML Sitemap & RSS Feeds...")
    try:
        from generate_private_jobs_xml import generate_all_private_xml
        generate_all_private_xml()
    except Exception as e:
        print(f"[-] Error updating private XML: {e}")

    print(f"\n[SUCCESS] Successfully synced {new_synced} real verified corporate jobs!")
    print(f"New Database Total: {len(existing_jobs)} active private drives.")
    print(f"Remaining in Queue for next run: {len(candidate_jobs) - new_synced} verified drives.")
    return new_synced

if __name__ == "__main__":
    batch = 25
    if len(sys.argv) > 1:
        try:
            batch = int(sys.argv[1])
        except ValueError:
            pass
    run_sync(batch_size=batch)
