import os
import sys
import glob
import json
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
POSTS_DIR = os.path.join(BASE_DIR, "frontend", "posts")
MASTER_FILE = os.path.join(BASE_DIR, "data", "master_index.json")

sys.path.insert(0, BASE_DIR)
from scripts.job_profile_engine import render_job_profile_html

def load_master_lookup():
    lookup = {}
    if os.path.exists(MASTER_FILE):
        try:
            with open(MASTER_FILE, "r", encoding="utf-8") as f:
                items = json.load(f)
                for item in items:
                    jid = item.get("id") or item.get("slug")
                    if jid:
                        lookup[jid.lower()] = item
        except Exception as e:
            print(f"[WARN] Error loading master index: {e}")
    return lookup

def extract_job_fallback_from_html(html_content, slug):
    # Extract title
    title_match = re.search(r'<h1[^>]*>(.*?)</h1>', html_content, re.DOTALL | re.IGNORECASE)
    title = re.sub(r'<[^>]+>', '', title_match.group(1)).strip() if title_match else slug.replace("-", " ").title()

    # Extract org
    org = "Government Department"
    if "upsssc" in slug:
        org = "Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)"
    elif "uppsc" in slug:
        org = "Uttar Pradesh Public Service Commission (UPPSC)"
    elif "dsssb" in slug:
        org = "Delhi Subordinate Services Selection Board (DSSSB)"
    elif "rrb" in slug or "rrc" in slug:
        org = "Railway Recruitment Board (RRB / RRC)"
    elif "ssc" in slug:
        org = "Staff Selection Commission (SSC)"
    elif "upsc" in slug:
        org = "Union Public Service Commission (UPSC)"
    elif "bpsc" in slug:
        org = "Bihar Public Service Commission (BPSC)"
    elif "bank" in slug or "ibps" in slug or "sbi" in slug:
        org = "Banking Recruitment Board"

    return {
        "id": slug,
        "slug": slug,
        "title": title,
        "short_title": title,
        "organization": org,
        "total_vacancies": "Various Posts"
    }

def inject_profiles():
    lookup = load_master_lookup()
    post_files = glob.glob(os.path.join(POSTS_DIR, "*.html"))
    total_files = len(post_files)
    print(f"[*] Found {total_files} post HTML files in {POSTS_DIR}...")

    injected_count = 0
    already_had_count = 0
    error_count = 0

    insertion_markers = [
        "<!-- Selection Process & How to Apply Instructions -->",
        "<!-- Official Links Table -->",
        "<!-- RELATED NOTIFICATIONS SECTION",
        "<!-- CANDIDATE UTILITY TOOLS",
        "<!-- Footer -->",
        "<footer"
    ]

    for idx, filepath in enumerate(post_files):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            # Check if Job Profile already present
            if "job-profile-section" in content or "Job Profile &amp; Nature of Work" in content or "Job Profile & Nature of Work" in content or "पद विवरण एवं कार्य" in content:
                already_had_count += 1
                continue

            slug = os.path.splitext(os.path.basename(filepath))[0]
            job = lookup.get(slug.lower())
            if not job:
                job = extract_job_fallback_from_html(content, slug)

            profile_html = render_job_profile_html(job)

            # Find best insertion marker
            inserted = False
            for marker in insertion_markers:
                if marker in content:
                    parts = content.split(marker, 1)
                    new_content = parts[0] + "\n        " + profile_html + "\n\n        " + marker + parts[1]
                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(new_content)
                    injected_count += 1
                    inserted = True
                    break

            if not inserted:
                # Append before closing main container
                if "</main>" in content:
                    parts = content.rsplit("</main>", 1)
                    new_content = parts[0] + "\n        " + profile_html + "\n    </main>" + parts[1]
                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(new_content)
                    injected_count += 1

        except Exception as e:
            error_count += 1
            if error_count < 10:
                print(f"[ERR] Error processing {filepath}: {e}")

        if (idx + 1) % 500 == 0 or (idx + 1) == total_files:
            print(f"[*] Progress: {idx + 1}/{total_files} (Injected: {injected_count}, Already Had: {already_had_count}, Errors: {error_count})")

    print(f"\n[DONE] Injected: {injected_count}, Already Had: {already_had_count}, Errors: {error_count}")

if __name__ == "__main__":
    inject_profiles()
