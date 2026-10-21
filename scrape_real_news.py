"""
RozgarOne — Live Google News Feed Scraper
Fetches 100% genuine, real-time news articles from Google News RSS feeds
for Govt Jobs, Exam Notifications, Results, Admit Cards, and Employment headlines.
"""

import os
import re
import json
import email.utils
from datetime import datetime, timezone
import urllib.request
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
NEWS_DIR = os.path.join(FRONTEND_DIR, "assets", "news")
os.makedirs(NEWS_DIR, exist_ok=True)

# Google News RSS Feeds by Category
GOOGLE_FEEDS = [
    # 1. Top News / Latest Govt Recruitments
    {
        'category': 'top_news',
        'query': 'sarkari naukri OR govt job recruitment when:2d'
    },
    {
        'category': 'top_news',
        'query': 'railway rrb OR ssc cgl recruitment when:2d'
    },
    # 2. Editorial / Exam Updates, Admit Cards & Results
    {
        'category': 'editorial',
        'query': 'education exam admit card OR result when:2d'
    },
    {
        'category': 'editorial',
        'query': 'upsc civil services OR state psc exam when:2d'
    },
    # 3. Economy & Employment Trends
    {
        'category': 'economy',
        'query': 'employment news OR hiring india when:3d'
    },
    {
        'category': 'economy',
        'query': 'jobs market india hiring salary when:3d'
    },
    # 4. Government Schemes & Central Sector
    {
        'category': 'government',
        'query': 'central government jobs recruitment board when:2d'
    },
    {
        'category': 'government',
        'query': 'government scheme employment education youth when:2d'
    }
]


def format_relative_time(pub_date_str):
    if not pub_date_str:
        return 'Recent'
    try:
        parsed_tuple = email.utils.parsedate_tz(pub_date_str)
        if not parsed_tuple:
            return 'Recent'
        pub_dt = datetime.fromtimestamp(email.utils.mktime_tz(parsed_tuple), tz=timezone.utc)
        now = datetime.now(timezone.utc)
        diff = now - pub_dt
        secs = int(diff.total_seconds())
        if secs < 0:
            return 'Just now'
        if secs < 3600:
            m = max(1, secs // 60)
            return f'{m} minute{"s" if m > 1 else ""} ago'
        if secs < 86400:
            h = secs // 3600
            return f'{h} hour{"s" if h > 1 else ""} ago'
        days = secs // 86400
        if days == 1:
            return 'Yesterday'
        if days < 7:
            return f'{days} days ago'
        return pub_dt.strftime('%d %b %Y')
    except Exception:
        return 'Recent'


def clean_headline(title_raw, source_tag):
    if not title_raw:
        return "", source_tag
    title = title_raw.strip()
    source = (source_tag or "").strip()
    
    # Google News appends " - Source Name" at the end of titles
    if ' - ' in title:
        parts = title.rsplit(' - ', 1)
        if len(parts) == 2 and len(parts[1]) < 40:
            title = parts[0].strip()
            if not source or len(source) < 2:
                source = parts[1].strip()
    
    # Clean unwanted punctuation / HTML
    title = re.sub(r'<[^>]+>', '', title)
    title = title.replace('&quot;', '"').replace('&amp;', '&').replace('&#39;', "'")
    return title.strip(), source or "Google News"


def scrape_all_real_news():
    print("[*] Fetching live Google News feed for RozgarOne...")
    
    categories = {
        'top_news': [],
        'editorial': [],
        'economy': [],
        'government': []
    }
    all_articles = []
    seen_urls = set()
    seen_titles = set()

    # Available realistic images pool in assets/news/
    available_images = []
    if os.path.exists(NEWS_DIR):
        for f in os.listdir(NEWS_DIR):
            if f.endswith(('.jpg', '.jpeg', '.png', '.webp')):
                available_images.append(f"assets/news/{f}")
    if not available_images:
        available_images = ['assets/hero-banner.jpg']

    img_idx = 0

    for feed_info in GOOGLE_FEEDS:
        cat = feed_info['category']
        q = urllib.parse.quote_plus(feed_info['query'])
        url = f"https://news.google.com/rss/search?q={q}&hl=en-IN&gl=IN&ceid=IN:en"

        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
            })
            with urllib.request.urlopen(req, timeout=12) as resp:
                xml_data = resp.read().decode('utf-8', errors='ignore')
            
            root = ET.fromstring(xml_data)
            items = root.findall('.//item')
            print(f"  [+] Google News [{cat}] -> {len(items)} articles found")

            for it in items:
                title_el = it.find('title')
                link_el = it.find('link')
                pubdate_el = it.find('pubDate')
                source_el = it.find('source')

                raw_title = title_el.text if title_el is not None and title_el.text else ""
                link_url = link_el.text.strip() if link_el is not None and link_el.text else ""
                pub_date = pubdate_el.text.strip() if pubdate_el is not None and pubdate_el.text else ""
                source_txt = source_el.text.strip() if source_el is not None and source_el.text else "National Media"

                if not raw_title or not link_url:
                    continue

                title, source = clean_headline(raw_title, source_txt)

                # Deduplicate by url or near-identical title
                t_lower = title.lower()[:50]
                if link_url in seen_urls or t_lower in seen_titles:
                    continue

                seen_urls.add(link_url)
                seen_titles.add(t_lower)

                assigned_img = available_images[img_idx % len(available_images)]
                img_idx += 1

                article = {
                    'title': title,
                    'source': source,
                    'url': link_url,
                    'time_ago': format_relative_time(pub_date),
                    'category': cat,
                    'image': assigned_img
                }

                categories[cat].append(article)
                all_articles.append(article)

        except Exception as e:
            print(f"  [-] Failed fetching Google News query '{feed_info['query']}': {e}")

    total_count = sum(len(v) for v in categories.values())
    print(f"[OK] Total live Google News articles collected: {total_count}")

    output_data = {
        'updated_at': datetime.now().strftime('%d %B %Y, %I:%M %p'),
        'total_count': total_count,
        'categories': categories,
        'all': all_articles
    }

    # 1. Save frontend/news.json
    json_path = os.path.join(FRONTEND_DIR, "news.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    # 2. Save frontend/news_data.js
    js_path = os.path.join(FRONTEND_DIR, "news_data.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.BHARAT_NEWS_DATA = " + json.dumps(output_data, ensure_ascii=False) + ";\n")

    print("[SUCCESS] Live Google News feed generated for RozgarOne!")
    return output_data


if __name__ == "__main__":
    scrape_all_real_news()
