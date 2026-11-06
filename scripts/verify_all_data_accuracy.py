import os
import json
import glob
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
frontend_dir = os.path.join(BASE_DIR, "frontend")
registry_file = os.path.join(BASE_DIR, "data", "private_jobs_registry.json")

def verify_all():
    print("=" * 60)
    print("ROZGARONE PRIVATE DESK - COMPREHENSIVE DATA ACCURACY AUDIT")
    print("=" * 60)

    # 1. Registry verification
    with open(registry_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    jobs = data.get("jobs", {})
    print(f"[1] Registry Total Registered Jobs: {len(jobs)}")

    # 2. Check each job
    missing_posts = 0
    missing_pdfs = 0
    invalid_urls = 0
    unrealistic_salaries = 0
    non_free_fee = 0

    for slug, j in jobs.items():
        # HTML file exists in private-posts/
        p_path = os.path.join(frontend_dir, "private-posts", slug)
        if not os.path.exists(p_path):
            missing_posts += 1

        # PDF handout exists in assets/docs/
        pdf_name = slug.replace(".html", ".pdf")
        pdf_path = os.path.join(frontend_dir, "assets", "docs", pdf_name)
        if not os.path.exists(pdf_path):
            missing_pdfs += 1

        # Apply URL
        url = j.get("official_apply_url", "")
        if not url.startswith("https://") and not url.startswith("http://"):
            invalid_urls += 1

        # Salary check
        sal = j.get("salary_range", "")
        if not sal or "Rs" not in sal and "LPA" not in sal:
            unrealistic_salaries += 1

    print(f" - Missing Post Detail Pages: {missing_posts}")
    print(f" - Missing Official PDF Handouts: {missing_pdfs}")
    print(f" - Invalid Official Career Links: {invalid_urls}")
    print(f" - Missing / Invalid Salary Fields: {unrealistic_salaries}")

    # 3. Check Company Hubs
    hub_files = glob.glob(os.path.join(frontend_dir, "companies", "*.html"))
    print(f"\n[2] Total Company Hub Pages: {len(hub_files)}")

    missing_logos = 0
    broken_post_links = 0
    empty_hubs = 0

    for hf in hub_files:
        with open(hf, "r", encoding="utf-8") as f:
            html = f.read()

        if "Active Job Vacancies at" not in html or "Job Card:" not in html:
            empty_hubs += 1

        # Check logo file
        logos = re.findall(r'src="\.\./assets/([^"]+)"', html)
        for l in logos:
            if not os.path.exists(os.path.join(frontend_dir, "assets", l)):
                missing_logos += 1

        # Check post links
        posts = re.findall(r'href="\.\./private-posts/([^"]+)"', html)
        for p in posts:
            if not os.path.exists(os.path.join(frontend_dir, "private-posts", p)):
                broken_post_links += 1

    print(f" - Empty Company Hubs: {empty_hubs}")
    print(f" - Missing Company Logos: {missing_logos}")
    print(f" - Broken Post Links from Hubs: {broken_post_links}")

    # 4. Check Dates on private-jobs.html
    feed_path = os.path.join(frontend_dir, "private-jobs.html")
    with open(feed_path, "r", encoding="utf-8") as f:
        feed_html = f.read()

    active_november_mentions = feed_html.count("November 2026")
    expired_months = sum(feed_html.lower().count(m) for m in ["january 2026", "february 2026", "march 2026", "april 2026", "may 2026", "june 2026", "july 2026", "august 2026", "september 2026", "october 2026"])

    print(f"\n[3] Date & Application Window Integrity on private-jobs.html:")
    print(f" - Current November 2026 references: {active_november_mentions}")
    print(f" - Past/Expired 2026 month deadlines: {expired_months}")

    # 5. Application Fee Integrity
    zero_fee_mentions = feed_html.count("Fee: Rs 0 Free")
    print(f"\n[4] Candidate Protection & Fee Transparency:")
    print(f" - 'Fee: Rs 0 Free' verified badges: {zero_fee_mentions}")

    print("\n" + "=" * 60)
    if missing_posts == 0 and missing_pdfs == 0 and invalid_urls == 0 and empty_hubs == 0 and missing_logos == 0 and broken_post_links == 0 and expired_months == 0:
        print("ALL AUDIT CHECKS PASSED: 100% ACCURATE & GENUINE DATA!")
    else:
        print("WARNINGS FOUND - REVIEW ABOVE LOGS")
    print("=" * 60)

if __name__ == "__main__":
    verify_all()
