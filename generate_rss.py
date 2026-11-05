import os
import json
import glob
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
MASTER_INDEX_FILE = os.path.join(BASE_DIR, "data", "master_index.json")

BASE_URL = "https://rozgarone.online"

def escape_xml(s):
    if not s:
        return ""
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;").replace("'", "&apos;")

def generate_rss(max_items=50):
    posts = []
    if os.path.exists(MASTER_INDEX_FILE):
        try:
            with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
                posts = json.load(f)
        except Exception as e:
            print(f"[-] Error loading master index for RSS: {e}")

    now_rfc822 = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S GMT")

    items_xml = []
    seen_slugs = set()

    for p in posts[:max_items]:
        slug = p.get('slug') or p.get('id')
        if not slug or slug in seen_slugs:
            continue

        # Exclude redirect stubs
        pf = os.path.join(FRONTEND_DIR, "posts", f"{slug}.html")
        if not os.path.exists(pf):
            continue

        seen_slugs.add(slug)
        title = escape_xml(p.get('title') or p.get('short_title') or slug)
        link = f"{BASE_URL}/posts/{slug}"
        org = escape_xml(p.get('organization') or p.get('org') or 'Government of India')
        vac = escape_xml(p.get('total_vacancies') or p.get('vac') or '')
        cat = escape_xml(p.get('category_id') or p.get('cat') or 'Jobs')
        status = escape_xml(p.get('status') or 'Application Open')
        
        desc = escape_xml(f"Official recruitment alert by {org}. Total Vacancies: {vac}. Status: {status}. Read full notification and apply online at RozgarOne.")

        items_xml.append(f"""    <item>
      <title>{title}</title>
      <link>{link}</link>
      <guid isPermaLink="true">{link}</guid>
      <description>{desc}</description>
      <category>{cat}</category>
      <pubDate>{now_rfc822}</pubDate>
    </item>""")

    rss_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>RozgarOne - Latest Government Jobs, Admit Cards &amp; Results</title>
    <link>{BASE_URL}</link>
    <description>100% verified daily sarkari naukri alerts, admit cards, exam results, and official vacancy updates.</description>
    <language>hi-IN</language>
    <lastBuildDate>{now_rfc822}</lastBuildDate>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(items_xml)}
  </channel>
</rss>"""

    for base in [FRONTEND_DIR, PUBLIC_DIR]:
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, "feed.xml"), "w", encoding="utf-8") as f:
            f.write(rss_content)
        with open(os.path.join(base, "rss.xml"), "w", encoding="utf-8") as f:
            f.write(rss_content)

    print(f"[SUCCESS] Generated RSS feed with {len(items_xml)} items at /feed.xml and /rss.xml")
    return len(items_xml)

if __name__ == '__main__':
    generate_rss()
