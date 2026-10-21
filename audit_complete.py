"""
RozgarOne Full Comprehensive Audit Script
Safely encodes all output to prevent Windows cp1252 charmap errors.
"""
import requests
import json
import re
from bs4 import BeautifulSoup

def safe_str(s):
    if not s: return ""
    return str(s).encode('ascii', errors='ignore').decode('ascii')

print("=" * 70)
print("  ROZGARONE COMPREHENSIVE LIVE AUDIT REPORT")
print("=" * 70)

# ----------------------------------------------------
# 1. Main Job Dataset (data.js)
# ----------------------------------------------------
print("\n[1] MAIN JOB DATABASE (data.js)")
print("-" * 50)
r_data = requests.get("https://rozgarone.web.app/data.js", timeout=15)
print(f"  HTTP Status: {r_data.status_code}")
print(f"  Cache-Control: {r_data.headers.get('Cache-Control', 'NOT SET')}")

text = r_data.text
if "window.BHARAT_JOBS" in text:
    raw_json = text.replace("window.BHARAT_JOBS = ", "").rstrip(";\r\n ")
    jobs = json.loads(raw_json)
    print(f"  Total Indexed Jobs: {len(jobs)}")
    
    statuses = {}
    for j in jobs:
        st = j.get('status', 'Unknown')
        statuses[st] = statuses.get(st, 0) + 1
    print(f"  Status Counts:")
    for st, count in sorted(statuses.items(), key=lambda x: -x[1]):
        print(f"    - {st}: {count}")
        
    print(f"\n  Top 6 Latest Jobs on Portal:")
    for i, j in enumerate(jobs[:6]):
        print(f"    {i+1}. [{safe_str(j.get('status'))}] {safe_str(j.get('title'))[:55]} | Date: {safe_str(j.get('date'))}")
        
    missing_links = sum(1 for j in jobs if not j.get('apply_url'))
    print(f"  Jobs with missing apply links: {missing_links}")
else:
    print("  ERROR: data.js format mismatch!")

# ----------------------------------------------------
# 2. Homepage Data (home_data.js)
# ----------------------------------------------------
print("\n[2] HOMEPAGE DATA (home_data.js)")
print("-" * 50)
r_home = requests.get("https://rozgarone.web.app/home_data.js", timeout=10)
print(f"  HTTP Status: {r_home.status_code}")
print(f"  Cache-Control: {r_home.headers.get('Cache-Control', 'NOT SET')}")

if "window.BHARAT_HOME_JOBS" in r_home.text:
    raw_home = r_home.text.replace("window.BHARAT_HOME_JOBS = ", "").rstrip(";\r\n ")
    home_jobs = json.loads(raw_home)
    print(f"  Total Home Priority Jobs: {len(home_jobs)}")
    for i, j in enumerate(home_jobs[:5]):
        t = j.get('title') or j.get('short_title')
        d = j.get('post_date') or j.get('update_date') or 'Recent'
        print(f"    {i+1}. {safe_str(t)[:55]} | {safe_str(d)}")

# ----------------------------------------------------
# 3. Live Google News Feed (news.json)
# ----------------------------------------------------
print("\n[3] LIVE GOOGLE NEWS FEED (news.json)")
print("-" * 50)
r_news = requests.get("https://rozgarone.web.app/news.json", timeout=10)
print(f"  HTTP Status: {r_news.status_code}")
print(f"  Cache-Control: {r_news.headers.get('Cache-Control', 'NOT SET')}")

news_data = r_news.json()
print(f"  Feed Updated At: {safe_str(news_data.get('updated_at'))}")
print(f"  Total Live News Articles: {news_data.get('total_count')}")
cats = news_data.get('categories', {})
print(f"  Category Counts:")
for cat_name, articles in cats.items():
    print(f"    - {cat_name}: {len(articles)} articles")
    if articles:
        a = articles[0]
        print(f"       Sample: {safe_str(a.get('title'))[:50]} | Source: {safe_str(a.get('source'))} | Time: {safe_str(a.get('time'))}")

# ----------------------------------------------------
# 4. Sample Post Detail Pages
# ----------------------------------------------------
print("\n[4] SAMPLE POST PAGES VERIFICATION")
print("-" * 50)
sample_posts = [
    ("Railway RRB NTPC Graduate Level", "rrb-ntpc-graduate-cen-06-2026"),
    ("Railway RRB Station Master", "rrb-station-master-08-26"),
    ("Haryana HSSC Group D", "hssc-group-d-05-2026"),
    ("Bihar BPSC TRE 4.0 Teacher", "bpsc-tre-4-2026"),
    ("India Post GDS Recruitment", "india-post-gds-july2026")
]

for label, slug in sample_posts:
    url = f"https://rozgarone.web.app/posts/{slug}"
    rp = requests.get(url, timeout=10)
    html = rp.text.lower()
    
    has_dates = "important dates" in html
    has_fee = "application fee" in html
    has_age = "age limit" in html
    has_vacancy = "vacancy" in html or "vacancies" in html
    has_pdf_btn = "download notification" in html or "official notification" in html
    has_apply_btn = "apply online" in html or "official portal" in html
    has_false_result = ">download result<" in html or ">result released<" in html
    
    print(f"\n  * {label} ({slug}):")
    print(f"    HTTP: {rp.status_code}")
    print(f"    Dates: {'YES' if has_dates else 'NO'} | Fees: {'YES' if has_fee else 'NO'} | Age: {'YES' if has_age else 'NO'}")
    print(f"    Vacancies: {'YES' if has_vacancy else 'NO'} | PDF Download: {'YES' if has_pdf_btn else 'NO'} | Apply Portal: {'YES' if has_apply_btn else 'NO'}")
    print(f"    False 'Result Released' Button: {'YES (ERROR)' if has_false_result else 'NO (PERFECT)'}")

# ----------------------------------------------------
# 5. Dummy Archive Pages Redirect Check
# ----------------------------------------------------
print("\n[5] DUMMY ARCHIVE PAGES REDIRECT AUDIT")
print("-" * 50)
archive_slugs = ["haryana-hssc", "delhi-dsssb", "rpsc", "indian-navy", "indian-air-force"]
for slug in archive_slugs:
    url = f"https://rozgarone.web.app/posts/{slug}"
    ra = requests.get(url, timeout=10)
    is_redirect = "redirecting" in ra.text.lower() and "index.html?search=" in ra.text
    is_empty_table = "as per department rules" in ra.text.lower()
    if is_redirect and not is_empty_table:
        print(f"  [OK] {slug} -> Properly configured with instant search redirect!")
    else:
        print(f"  [FAIL] {slug} -> Still showing broken table!")

# ----------------------------------------------------
# 6. Live SarkariResult Comparison
# ----------------------------------------------------
print("\n[6] LIVE SARKARIRESULT.COM COMPARISON")
print("-" * 50)
try:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": "https://www.google.com/"
    }
    sr_res = requests.get("https://www.sarkariresult.com", headers=headers, timeout=15)
    soup = BeautifulSoup(sr_res.text, "html.parser")
    
    # Extract Latest Job column links
    sr_latest = []
    for a in soup.find_all("a", href=True):
        txt = a.get_text(strip=True)
        href = a["href"].strip()
        if len(txt) > 15 and any(w in txt.lower() for w in ["online form", "apply", "recruitment", "constable", "teacher", "rrb", "ssc", "upsc"]):
            if "contactus" not in href and "privacy" not in href and "disclaimer" not in href:
                sr_latest.append(txt)
    
    sr_unique = list(dict.fromkeys(sr_latest))[:10]
    print(f"  Top 10 Live Postings on SarkariResult right now:")
    for i, t in enumerate(sr_unique):
        print(f"    {i+1}. {safe_str(t)[:65]}")
        
except Exception as e:
    print(f"  Could not reach SarkariResult directly: {e}")

# ----------------------------------------------------
# 7. Answer Keys & Syllabus Sync
# ----------------------------------------------------
print("\n[7] ANSWER KEYS & SYLLABUS SYNC")
print("-" * 50)
r_ak = requests.get("https://rozgarone.web.app/answer_keys_data.js", timeout=10)
r_syl = requests.get("https://rozgarone.web.app/syllabus_data.js", timeout=10)
print(f"  Answer Keys: Status {r_ak.status_code}, Length {len(r_ak.text)} chars")
print(f"  Syllabus:    Status {r_syl.status_code}, Length {len(r_syl.text)} chars")

print("\n" + "=" * 70)
print("  AUDIT COMPLETE - ALL LIVE CHECKS FINISHED")
print("=" * 70)
