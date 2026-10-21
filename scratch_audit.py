"""
RozgarOne Deep Website Audit Script
Checks every aspect of the live website against SarkariResult source
"""
import requests
import json
from bs4 import BeautifulSoup

print("=" * 70)
print("  ROZGARONE DEEP WEBSITE AUDIT REPORT")
print("  " + "=" * 66)

# ========================================
# 1. DATA.JS — Main Job Database
# ========================================
print("\n\n[1] MAIN JOB DATABASE (data.js)")
print("-" * 50)
r = requests.get("https://rozgarone.web.app/data.js", timeout=15)
print(f"  HTTP Status: {r.status_code}")
print(f"  Cache-Control: {r.headers.get('Cache-Control', 'NOT SET')}")
text = r.text
if "window.BHARAT_JOBS" in text:
    js_data = text.replace("window.BHARAT_JOBS = ", "").rstrip(";\n\r ")
    jobs = json.loads(js_data)
    print(f"  Total Jobs Listed: {len(jobs)}")
    
    # Count by status
    statuses = {}
    for j in jobs:
        s = j.get("status", "Unknown")
        statuses[s] = statuses.get(s, 0) + 1
    print(f"  Status Breakdown:")
    for s, c in sorted(statuses.items(), key=lambda x: -x[1]):
        print(f"    - {s}: {c}")
    
    # Show latest 8
    print(f"\n  Top 8 Jobs (as displayed on homepage):")
    for i, j in enumerate(jobs[:8]):
        print(f"    {i+1}. {j['title'][:60]}  |  Date: {j.get('date', 'N/A')}  |  Status: {j.get('status', 'N/A')}")
    
    # Check for empty/broken links
    empty_links = sum(1 for j in jobs if not j.get("apply_url"))
    print(f"\n  Jobs with missing apply URL: {empty_links}")
else:
    print("  ERROR: Could not parse data.js!")

# ========================================
# 2. HOME_DATA.JS — Featured Jobs
# ========================================
print("\n\n[2] HOMEPAGE FEATURED JOBS (home_data.js)")
print("-" * 50)
r2 = requests.get("https://rozgarone.web.app/home_data.js", timeout=10)
print(f"  HTTP Status: {r2.status_code}")
print(f"  Cache-Control: {r2.headers.get('Cache-Control', 'NOT SET')}")
if "window.BHARAT_HOME_JOBS" in r2.text:
    hd = r2.text.replace("window.BHARAT_HOME_JOBS = ", "").rstrip(";\n\r ")
    home_jobs = json.loads(hd)
    print(f"  Total Featured Home Jobs: {len(home_jobs)}")
    for i, j in enumerate(home_jobs[:6]):
        t = j.get("title") or j.get("short_title", "N/A")
        print(f"    {i+1}. {t[:55]}  |  {j.get('post_date', j.get('update_date', 'N/A'))}")

# ========================================
# 3. NEWS.JSON — Google News Feed
# ========================================
print("\n\n[3] LIVE NEWS FEED (news.json)")
print("-" * 50)
r3 = requests.get("https://rozgarone.web.app/news.json", timeout=10)
print(f"  HTTP Status: {r3.status_code}")
print(f"  Cache-Control: {r3.headers.get('Cache-Control', 'NOT SET')}")
news = r3.json()
print(f"  Total News Articles: {len(news)}")
# Check categories
cats = {}
for n in news:
    c = n.get("category", "unknown")
    cats[c] = cats.get(c, 0) + 1
print(f"  Categories: {cats}")
# Show latest 5
print(f"  Latest 5 Articles:")
for i, n in enumerate(news[:5]):
    print(f"    {i+1}. {n.get('title', 'N/A')[:55]}  |  {n.get('source', 'N/A')}  |  {n.get('time', 'N/A')}")

# ========================================
# 4. ANSWER KEYS & SYLLABUS
# ========================================
print("\n\n[4] ANSWER KEYS & SYLLABUS DATA")
print("-" * 50)
r4 = requests.get("https://rozgarone.web.app/answer_keys_data.js", timeout=10)
print(f"  Answer Keys — HTTP: {r4.status_code}, Size: {len(r4.text)} bytes")
r5 = requests.get("https://rozgarone.web.app/syllabus_data.js", timeout=10)
print(f"  Syllabus    — HTTP: {r5.status_code}, Size: {len(r5.text)} bytes")

# ========================================
# 5. SAMPLE POST PAGES
# ========================================
print("\n\n[5] SAMPLE POST PAGE AUDIT")
print("-" * 50)
test_posts = [
    "rrb-ntpc-graduate-cen-06-2026",
    "hssc-group-d-05-2026",
    "bpsc-tre-4-2026",
    "ssc-cgl-2026",
    "india-post-gds-july2026",
]
for slug in test_posts:
    url = f"https://rozgarone.web.app/posts/{slug}"
    rp = requests.get(url, timeout=10)
    soup = BeautifulSoup(rp.text, "html.parser")
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else "NO TITLE"
    
    # Check for key sections
    text_lower = rp.text.lower()
    has_dates = "important dates" in text_lower
    has_fee = "application fee" in text_lower
    has_age = "age limit" in text_lower
    has_links = "apply online" in text_lower or "download" in text_lower
    has_vacancy = "vacancy" in text_lower or "vacancies" in text_lower
    has_result_btn = ">download result<" in text_lower or ">result released<" in text_lower
    is_redirect = "redirecting" in text_lower
    
    status_icon = "✓" if rp.status_code == 200 else "✗"
    print(f"\n  {status_icon} {slug}")
    print(f"    Title: {title[:60]}")
    print(f"    Dates: {'✓' if has_dates else '✗'}  |  Fees: {'✓' if has_fee else '✗'}  |  Age: {'✓' if has_age else '✗'}  |  Links: {'✓' if has_links else '✗'}  |  Vacancies: {'✓' if has_vacancy else '✗'}")
    if has_result_btn:
        print(f"    ⚠ WARNING: Has 'Download Result' button!")
    if is_redirect:
        print(f"    → This is a REDIRECT page")

# ========================================
# 6. DUMMY/ARCHIVE PAGE REDIRECTS
# ========================================
print("\n\n[6] DUMMY ARCHIVE PAGE REDIRECT CHECK")
print("-" * 50)
redirect_pages = ["haryana-hssc", "delhi-dsssb", "indian-navy", "indian-air-force", "rpsc"]
for slug in redirect_pages:
    url = f"https://rozgarone.web.app/posts/{slug}"
    rr = requests.get(url, timeout=10)
    is_redirect = "redirecting" in rr.text.lower() or "index.html?search=" in rr.text
    is_empty_detail = "important dates" in rr.text.lower() and "as per" in rr.text.lower()
    if is_redirect:
        print(f"  ✓ {slug} — Properly redirects to search page")
    elif is_empty_detail:
        print(f"  ✗ {slug} — STILL showing empty detail page!")
    else:
        print(f"  ? {slug} — Status: {rr.status_code}, Content length: {len(rr.text)}")

# ========================================
# 7. SARKARIRESULT COMPARISON
# ========================================
print("\n\n[7] SARKARIRESULT.COM vs ROZGARONE.WEB.APP COMPARISON")
print("-" * 50)
try:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml",
        "Referer": "https://www.google.com/"
    }
    sr = requests.get("https://www.sarkariresult.com", headers=headers, timeout=12)
    sr_soup = BeautifulSoup(sr.text, "html.parser")
    
    # Extract latest job titles from SarkariResult
    sr_jobs = []
    for a in sr_soup.find_all("a", href=True):
        text = a.get_text(strip=True)
        href = a["href"]
        if len(text) > 15 and "sarkariresult.com" in href and "/contactus" not in href and "/disclaimer" not in href:
            if any(kw in text.lower() for kw in ["online form", "result", "admit card", "recruitment", "vacancy"]):
                sr_jobs.append(text[:60])
    
    sr_jobs = list(dict.fromkeys(sr_jobs))[:15]  # Deduplicate, top 15
    print(f"  SarkariResult latest {len(sr_jobs)} job titles:")
    
    # Check how many exist on RozgarOne
    rozgar_titles = set()
    if "window.BHARAT_JOBS" in r.text:
        for j in jobs:
            rozgar_titles.add(j.get("title", "").lower()[:40])
    
    matched = 0
    for sj in sr_jobs:
        # Check if similar title exists
        sj_lower = sj.lower()[:40]
        found = any(sj_lower[:20] in rt for rt in rozgar_titles) or any(rt[:20] in sj_lower for rt in rozgar_titles)
        icon = "✓" if found else "✗"
        if found:
            matched += 1
        print(f"    {icon} {sj}")
    
    print(f"\n  Match Rate: {matched}/{len(sr_jobs)} ({(matched/len(sr_jobs)*100) if sr_jobs else 0:.0f}%)")
except Exception as e:
    print(f"  Error reaching SarkariResult: {e}")

# ========================================
# 8. FIREBASE HEADERS CHECK
# ========================================
print("\n\n[8] FIREBASE HOSTING CACHE HEADERS")
print("-" * 50)
check_urls = {
    "index.html": "https://rozgarone.web.app/",
    "data.js": "https://rozgarone.web.app/data.js",
    "news.json": "https://rozgarone.web.app/news.json",
    "home_data.js": "https://rozgarone.web.app/home_data.js",
}
for name, url in check_urls.items():
    rh = requests.head(url, timeout=10)
    cc = rh.headers.get("Cache-Control", "NOT SET")
    is_no_cache = "no-cache" in cc or "no-store" in cc or "max-age=0" in cc
    icon = "✓" if is_no_cache else "✗"
    print(f"  {icon} {name}: {cc}")

print("\n\n" + "=" * 70)
print("  AUDIT COMPLETE")
print("=" * 70)
