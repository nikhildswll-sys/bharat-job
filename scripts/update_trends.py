import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import concurrent.futures
import re
import time
import os

print("=== RozgarOne Google Trends Automated Updater ===")

def fetch_google_trends():
    url = 'https://trends.google.com/trending?geo=IN'
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9'
    })
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')

    matches = re.findall(r'AF_initDataCallback\(\{key:\s*[\'"]ds:0[\'"].*?data:(.*?)\}\);', html, re.DOTALL)
    if not matches:
        raise Exception("Could not find ds:0 in Google Trends response")

    text = matches[0].strip()
    idx = text.rfind(', sideChannel:')
    if idx == -1:
        idx = text.rfind(',sideChannel:')
    if idx != -1:
        text = text[:idx].strip()

    data = json.loads(text)
    trends_raw = data[1]
    print(f"Successfully scraped {len(trends_raw)} raw trends from Google Trends India")
    return trends_raw

def clean_str(val):
    if val is None: return ''
    return str(val)

def classify_trend(q, rel, articles):
    full_text = f"{q.lower()} {' '.join(rel).lower()} {' '.join([a.get('title', '') for a in articles]).lower()}"
    if any(k in full_text for k in ['exam', 'board', 'cbse', 'admit card', 'result', 'date sheet', 'syllabus', 'school', 'college', 'university', 'neet', 'jee', 'nta', 'upsc', 'ssc', 'rrb', 'recruitment', 'vacancy', 'education', 'scholarship', 'answer key', 'counselling']):
        return 'education'
    if any(k in full_text for k in ['cricket', ' vs ', 'match', 'scorecard', 'innings', 'wicket', 'football', 'fifa', 'champions league', 'messi', 'ronaldo', 'ipl', 't20', 'test match', 'odi', 'kabaddi', 'tennis', 'badminton', 'olympic', 'wrestl', 'f1', 'race']):
        return 'sports'
    if any(k in full_text for k in ['movie', 'trailer', 'box office', 'actor', 'actress', 'release date', 'review', 'netflix', 'cinema', 'song', 'teaser', 'bigg boss', 'ott', 'film', 'song', 'episode', 'series', 'directed', 'bollywood', 'hollywood', 'kollywood', 'tollywood']):
        return 'entertainment'
    if any(k in full_text for k in ['sensex', 'nifty', 'share price', 'stock', 'shares', 'gold rate', 'silver rate', 'ipo', 'earnings', 'q2', 'q3', 'profit', 'crypto', 'bitcoin', 'ai', 'nvidia', 'apple', 'google', 'launch', 'smartphone', 'electric vehicle']):
        return 'business'
    if any(k in full_text for k in ['modi', 'bjp', 'congress', 'election', 'government', 'police', 'supreme court', 'high court', 'arrest', 'accident', 'minister', 'cm', 'pm', 'bjp', 'rahul gandhi', 'assembly', 'weather', 'cyclone', 'rain', 'imd', 'earthquake']):
        return 'politics_news'
    return 'national'

def format_traffic(num):
    if not num: return '10K+'
    try:
        n = int(num)
        if n >= 1000000:
            val = n / 1000000
            return f"{val:.1f}M+".replace('.0M', 'M')
        if n >= 1000:
            return f"{n//1000}K+"
        return str(n)
    except:
        return '50K+'

def fetch_news_articles(query):
    try:
        encoded = urllib.parse.quote(query)
        url = f"https://news.google.com/rss/search?q={encoded}&hl=en-IN&gl=IN&ceid=IN:en"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=6) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        items = root.findall('.//item')
        articles = []
        for item in items[:6]:
            title = item.find('title').text if item.find('title') is not None else ''
            link = item.find('link').text if item.find('link') is not None else ''
            pubDate = item.find('pubDate').text if item.find('pubDate') is not None else ''
            source = item.find('source').text if item.find('source') is not None else ''
            desc = item.find('description').text if item.find('description') is not None else ''
            clean_desc = re.sub(r'<[^>]+>', '', desc).strip()
            articles.append({
                'title': title,
                'url': link,
                'source': source,
                'time': pubDate,
                'snippet': clean_desc[:250]
            })
        return query, articles
    except:
        return query, []

def main():
    try:
        trends_raw = fetch_google_trends()
    except Exception as e:
        print(f"Fallback to parsed_ds0.json if exists: {e}")
        if os.path.exists('parsed_ds0.json'):
            with open('parsed_ds0.json', 'r', encoding='utf-8') as f:
                trends_raw = json.load(f)[1]
        else:
            raise e

    # Fetch news for top 100 trends
    queries_to_fetch = [t[0] for t in trends_raw[:100]]
    print(f"Fetching real-time news headlines for top {len(queries_to_fetch)} queries...")
    news_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as executor:
        results = executor.map(fetch_news_articles, queries_to_fetch)
        for q, arts in results:
            news_map[q] = arts

    final_trends = []
    cat_counts = {}

    for idx, item in enumerate(trends_raw):
        query = clean_str(item[0])
        traffic_raw = item[6] if len(item) > 6 else 0
        traffic_display = format_traffic(traffic_raw)
        related_queries = [clean_str(x) for x in item[9]][:12] if len(item) > 9 and isinstance(item[9], list) else []
        
        articles = news_map.get(query, [])
        cat = classify_trend(query, related_queries, articles)
        cat_counts[cat] = cat_counts.get(cat, 0) + 1

        # Fallback generated overview if no news
        overview = ""
        if articles:
            top_titles = [a.get('title', '') for a in articles[:3]]
            overview = f"Live updates for '{query}' in India: " + " &bull; ".join(top_titles)
        else:
            overview = f"Trending search in India with over {traffic_display} searches. Popular related searches include {', '.join(related_queries[:3])}."

        final_trends.append({
            'id': f"trend-{idx+1}",
            'rank': idx + 1,
            'query': query,
            'traffic': traffic_raw,
            'traffic_display': traffic_display,
            'category': cat,
            'overview': overview,
            'related': related_queries,
            'articles': articles,
            'updated_at': time.strftime('%Y-%m-%d %H:%M:%S IST', time.localtime())
        })

    print("Category Breakdown:", cat_counts)
    
    # Write to frontend/trends_data.js
    out_path = 'frontend/trends_data.js'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f"window.GOOGLE_TRENDS_DATA = {json.dumps(final_trends, ensure_ascii=False)};\n")
    print(f"Wrote {len(final_trends)} enriched trends to {out_path} ({os.path.getsize(out_path)//1024} KB)")

if __name__ == '__main__':
    main()
