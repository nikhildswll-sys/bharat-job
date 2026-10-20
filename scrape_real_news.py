"""
Bharat Job Portal — Real News Scraper with Real Photos
Fetches live articles from The Indian Express, Times of India, and LiveMint.
Downloads authentic high-res news photos to frontend/assets/news/
Generates news.json and news_data.js.
"""

import urllib.request
import xml.etree.ElementTree as ET
import json
import os
import re
from datetime import datetime, timezone
import email.utils

NEWS_DIR = os.path.join('frontend', 'assets', 'news')
os.makedirs(NEWS_DIR, exist_ok=True)

FEEDS = [
    {
        'category': 'top_news',
        'source': 'The Indian Express Jobs',
        'url': 'https://indianexpress.com/section/jobs/feed/'
    },
    {
        'category': 'top_news',
        'source': 'Times of India Jobs',
        'url': 'https://timesofindia.indiatimes.com/rssfeeds/913168846.cms'
    },
    {
        'category': 'top_news',
        'source': 'Economic Times',
        'url': 'https://economictimes.indiatimes.com/jobs/rssfeeds/107115.cms'
    },
    {
        'category': 'editorial',
        'source': 'The Indian Express',
        'url': 'https://indianexpress.com/section/opinion/editorials/feed/'
    },
    {
        'category': 'economy',
        'source': 'LiveMint Education',
        'url': 'https://www.livemint.com/rss/education'
    },
    {
        'category': 'economy',
        'source': 'Indian Express Education',
        'url': 'https://indianexpress.com/section/education/feed/'
    },
    {
        'category': 'government',
        'source': 'The Hindu National',
        'url': 'https://www.thehindu.com/news/national/feeder/default.rss'
    },
    {
        'category': 'government',
        'source': 'The Indian Express',
        'url': 'https://indianexpress.com/section/india/feed/'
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

def download_image(img_url, filename):
    try:
        req = urllib.request.Request(img_url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://www.google.com/'
        })
        dest = os.path.join(NEWS_DIR, filename)
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
        
        import io
        from PIL import Image
        with Image.open(io.BytesIO(data)) as im:
            im = im.convert('RGB')
            im.thumbnail((240, 180), Image.Resampling.LANCZOS)
            im.save(dest, 'JPEG', quality=75, optimize=True)
            
        if os.path.exists(dest) and os.path.getsize(dest) > 500:
            return f'assets/news/{filename}'
    except Exception as e:
        print(f"    [-] Failed to download image {img_url[:40]}: {e}")
    return None

def scrape_all_real_news():
    print("[*] Starting Real News & Photo Scraper...")
    news_by_category = {
        'top_news': [],
        'editorial': [],
        'economy': [],
        'government': []
    }
    all_articles = []
    img_counter = 0

    for feed_info in FEEDS:
        cat = feed_info['category']
        src_name = feed_info['source']
        feed_url = feed_info['url']

        print(f"[*] Fetching from {src_name} ({cat})...")
        try:
            req = urllib.request.Request(feed_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            with urllib.request.urlopen(req, timeout=10) as r:
                xml_data = r.read()

            root = ET.fromstring(xml_data)
            items = root.findall('.//item')
            print(f"  [+] Found {len(items)} items in feed")

            for it in items[:30]:
                title = it.find('title').text if it.find('title') is not None else ''
                link = it.find('link').text if it.find('link') is not None else ''
                pub_date = it.find('pubDate').text if it.find('pubDate') is not None else ''

                if not title or not link:
                    continue

                # Clean CDATA or html tags
                title = re.sub(r'<[^>]+>', '', title).strip()

                # Extract real photo URL
                img_url = None
                media = it.find('{http://search.yahoo.com/mrss/}content')
                thumb = it.find('{http://search.yahoo.com/mrss/}thumbnail')
                enclosure = it.find('enclosure')

                if media is not None and 'url' in media.attrib:
                    img_url = media.attrib['url']
                elif thumb is not None and 'url' in thumb.attrib:
                    img_url = thumb.attrib['url']
                elif enclosure is not None and 'url' in enclosure.attrib:
                    img_url = enclosure.attrib['url']

                local_img = None
                if img_url:
                    img_counter += 1
                    local_img = download_image(img_url, f'real_news_{img_counter}.jpg')

                # Fallback to direct web URL or crisp SVG news graphic
                final_img = local_img or img_url or f'assets/news-{(img_counter % 5) + 1}.svg'

                article = {
                    'title': title,
                    'source': src_name,
                    'url': link,
                    'time_ago': format_relative_time(pub_date),
                    'category': cat,
                    'image': final_img
                }

                news_by_category[cat].append(article)
                all_articles.append(article)

        except Exception as e:
            print(f"  [-] Feed failed: {e}")

    # Fallbacks for empty categories
    for k in news_by_category:
        if not news_by_category[k]:
            news_by_category[k] = all_articles[:10]

    output_payload = {
        'updated_at': datetime.now(timezone.utc).isoformat(),
        'total_count': len(all_articles),
        'categories': news_by_category,
        'all': all_articles
    }

    # Save to news.json
    with open('frontend/news.json', 'w', encoding='utf-8') as f:
        json.dump(output_payload, f, indent=2, ensure_ascii=False)

    # Save to news_data.js
    with open('frontend/news_data.js', 'w', encoding='utf-8') as f:
        f.write('window.BHARAT_NEWS = ' + json.dumps(output_payload, ensure_ascii=False) + ';\nwindow.BHARAT_NEWS_DATA = window.BHARAT_NEWS;\n')

    print(f"[OK] Done! Scraped {len(all_articles)} real news articles with authentic photos!")

if __name__ == '__main__':
    scrape_all_real_news()
