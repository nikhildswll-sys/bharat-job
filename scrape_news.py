"""
Bharat Job Portal — Automated Employment & Government Recruitment News Scraper
Scrapes live news feeds from top Indian publishers with direct redirect URLs.
Categorizes into:
- top_news (Latest recruitment alerts & govt exams)
- editorial (Expert analysis & employment policies)
- economy (Job market growth, hiring trends)
- government (Cabinet decisions, ministry notifications)
"""

import urllib.request
import xml.etree.ElementTree as ET
import json
import os
import re
from datetime import datetime, timezone
import email.utils

NEWS_CATEGORIES = {
    'top_news': 'https://news.google.com/rss/search?q=government+jobs+recruitment+india+2026&hl=en-IN&gl=IN&ceid=IN:en',
    'editorial': 'https://news.google.com/rss/search?q=india+employment+policy+jobs+editorial&hl=en-IN&gl=IN&ceid=IN:en',
    'economy': 'https://news.google.com/rss/search?q=india+economy+job+market+hiring+employment+growth&hl=en-IN&gl=IN&ceid=IN:en',
    'government': 'https://news.google.com/rss/search?q=union+cabinet+decisions+government+scheme+vacancies&hl=en-IN&gl=IN&ceid=IN:en'
}

SVG_IMAGES = [
    'assets/news-1.svg',
    'assets/news-2.svg',
    'assets/news-3.svg',
    'assets/news-4.svg',
    'assets/news-5.svg'
]

def format_relative_time(pub_date_str):
    if not pub_date_str:
        return 'Recently'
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

def clean_title_and_source(raw_title):
    if not raw_title:
        return '', 'Official News'
    # Google news titles are typically: "Headline - Source Name"
    if ' - ' in raw_title:
        parts = raw_title.rsplit(' - ', 1)
        headline = parts[0].strip()
        source = parts[1].strip()
        return headline, source
    return raw_title.strip(), 'Official News'

def scrape_news():
    news_by_category = {
        'top_news': [],
        'editorial': [],
        'economy': [],
        'government': []
    }
    all_articles = []

    print("[*] Starting Live Government & Employment News Scraper...")

    img_idx = 0
    for cat_key, feed_url in NEWS_CATEGORIES.items():
        try:
            req = urllib.request.Request(feed_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            with urllib.request.urlopen(req, timeout=12) as response:
                xml_data = response.read()

            root = ET.fromstring(xml_data)
            items = root.findall('.//item')
            print(f"  [+] Fetched {len(items)} items for '{cat_key}'")

            cat_items = []
            for it in items[:15]: # Take top 15 most recent per category
                raw_title = it.find('title').text if it.find('title') is not None else ''
                link = it.find('link').text if it.find('link') is not None else ''
                pub_date = it.find('pubDate').text if it.find('pubDate') is not None else ''
                
                headline, source = clean_title_and_source(raw_title)
                if not headline or not link:
                    continue

                rel_time = format_relative_time(pub_date)
                img = SVG_IMAGES[img_idx % len(SVG_IMAGES)]
                img_idx += 1

                article = {
                    'title': headline,
                    'source': source,
                    'url': link,
                    'time_ago': rel_time,
                    'category': cat_key,
                    'image': img
                }
                cat_items.append(article)
                all_articles.append(article)

            news_by_category[cat_key] = cat_items

        except Exception as e:
            print(f"  [-] Error fetching feed for '{cat_key}': {e}")

    # Fallback if any category failed
    for cat_key in news_by_category:
        if not news_by_category[cat_key]:
            news_by_category[cat_key] = all_articles[:10]

    output_payload = {
        'updated_at': datetime.now(timezone.utc).isoformat(),
        'total_count': len(all_articles),
        'categories': news_by_category,
        'all': all_articles
    }

    out_file = os.path.join('frontend', 'news.json')
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(output_payload, f, indent=2, ensure_ascii=False)

    print(f"[OK] Saved {len(all_articles)} real news articles to {out_file}!")
    return output_payload

if __name__ == '__main__':
    scrape_news()
