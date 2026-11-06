#!/usr/bin/env python3
"""
RozgarOne Dedicated Private Jobs XML Sitemap & RSS Feed Generator
Generates:
1. sitemap-private-jobs.xml (Landing, Company Hubs, and Detail Posts)
2. private-jobs-feed.xml & private-jobs-rss.xml (Dedicated RSS 2.0 Corporate Feed)
"""

import os
import sys
import json
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
DATA_DIR = os.path.join(BASE_DIR, "data")

scripts_dir = os.path.join(BASE_DIR, "scripts")
if scripts_dir not in sys.path:
    sys.path.append(scripts_dir)

from generate_company_hubs import BRAND_DEFINITIONS

BASE_URL = "https://rozgarone.online"

def escape_xml(s):
    if not s:
        return ""
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;").replace("'", "&apos;")

def write_both(rel_path, content):
    for base in [FRONTEND_DIR, PUBLIC_DIR]:
        os.makedirs(base, exist_ok=True)
        dest = os.path.join(base, rel_path)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(content)

def build_private_jobs_sitemap():
    today = datetime.now().strftime("%Y-%m-%d")
    entries = []

    # 1. Main Private Desk Landing Page
    entries.append((f"{BASE_URL}/private-jobs", today, "daily", 1.0))

    # 2. Company Hub Pages
    for brand_slug in BRAND_DEFINITIONS.keys():
        entries.append((f"{BASE_URL}/companies/{brand_slug}", today, "daily", 0.9))
        entries.append((f"{BASE_URL}/company/{brand_slug}", today, "daily", 0.8))

    # 3. Individual Registered Private Posts
    reg_file = os.path.join(DATA_DIR, "private_jobs_registry.json")
    registered_jobs = {}
    if os.path.exists(reg_file):
        try:
            with open(reg_file, "r", encoding="utf-8") as f:
                registered_jobs = json.load(f).get("jobs", {})
        except Exception:
            pass

    for slug in registered_jobs.keys():
        # Both canonical path and fallback /posts/
        entries.append((f"{BASE_URL}/private-posts/{slug}", today, "daily", 0.9))
        entries.append((f"{BASE_URL}/posts/{slug}", today, "daily", 0.8))

    # Build XML
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    for loc, lastmod, freq, prio in entries:
        lines.append('  <url>')
        lines.append(f'    <loc>{loc}</loc>')
        lines.append(f'    <lastmod>{lastmod}</lastmod>')
        lines.append(f'    <changefreq>{freq}</changefreq>')
        lines.append(f'    <priority>{prio:.1f}</priority>')
        lines.append('  </url>')
    lines.append('</urlset>')

    sitemap_xml = "\n".join(lines)
    write_both("sitemap-private-jobs.xml", sitemap_xml)
    print(f"[SUCCESS] Generated sitemap-private-jobs.xml with {len(entries)} URLs.")
    return len(entries)

def build_private_jobs_rss(max_items=60):
    now_rfc822 = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S GMT")
    
    # Load all jobs map
    corp_file = os.path.join(DATA_DIR, "all_corporate_jobs.json")
    all_jobs = {}
    if os.path.exists(corp_file):
        try:
            with open(corp_file, "r", encoding="utf-8") as f:
                all_jobs = json.load(f)
        except Exception:
            pass

    reg_file = os.path.join(DATA_DIR, "private_jobs_registry.json")
    registered_slugs = []
    if os.path.exists(reg_file):
        try:
            with open(reg_file, "r", encoding="utf-8") as f:
                registered_slugs = list(json.load(f).get("jobs", {}).keys())
        except Exception:
            pass

    # Reverse order for newest first
    registered_slugs.reverse()

    items_xml = []
    for slug in registered_slugs[:max_items]:
        job = all_jobs.get(slug, {})
        title = escape_xml(job.get("title") or slug)
        company = escape_xml(job.get("company") or "Verified Corporate Employer")
        vacancies = escape_xml(job.get("vacancies") or "Open Vacancies")
        salary = escape_xml(job.get("salary_range") or "Industry Standard")
        qual = escape_xml(job.get("qualification") or "Graduate / 12th Pass")
        last_date = escape_xml(job.get("last_date") or "November/December 2026")
        link = f"{BASE_URL}/private-posts/{slug}"

        desc = escape_xml(
            f"Official corporate recruitment drive by {company}. "
            f"Vacancies: {vacancies} | Salary: {salary} | Qualification: {qual} | "
            f"Application Deadline: {last_date}. 100% Free Application via official company portal."
        )

        category = escape_xml(job.get("category_tags", "Corporate Jobs"))

        items_xml.append(f"""    <item>
      <title>{title}</title>
      <link>{link}</link>
      <guid isPermaLink="true">{link}</guid>
      <description>{desc}</description>
      <category>{category}</category>
      <pubDate>{now_rfc822}</pubDate>
    </item>""")

    rss_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>RozgarOne - Verified Private, MNC &amp; Work-From-Home Jobs</title>
    <link>{BASE_URL}/private-jobs</link>
    <description>100% verified corporate hiring drives from TCS, Infosys, Amazon, Wipro, Accenture, HDFC Bank, Blinkit, and leading Fortune 500 employers. Zero recruitment charges.</description>
    <language>en-IN</language>
    <lastBuildDate>{now_rfc822}</lastBuildDate>
    <atom:link href="{BASE_URL}/private-jobs-feed.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(items_xml)}
  </channel>
</rss>"""

    write_both("private-jobs-feed.xml", rss_content)
    write_both("private-jobs-rss.xml", rss_content)
    print(f"[SUCCESS] Generated private-jobs-feed.xml and private-jobs-rss.xml with {len(items_xml)} items.")
    return len(items_xml)

def generate_all_private_xml():
    sitemap_count = build_private_jobs_sitemap()
    rss_count = build_private_jobs_rss()
    return sitemap_count, rss_count

if __name__ == "__main__":
    generate_all_private_xml()
