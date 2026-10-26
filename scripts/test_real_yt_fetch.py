import urllib.request
import urllib.parse
import json
from datetime import datetime, timezone, timedelta

API_KEY = 'AIzaSyBvAOX1eI-LvOpbENDDos-SaoOeevCDvp0'

def search_yt(query, max_results=3, order_by_date=True):
    encoded_q = urllib.parse.quote(query)
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={encoded_q}&maxResults={max_results}&type=video&key={API_KEY}"
    if order_by_date:
        url += "&order=date"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            results = []
            for item in data.get('items', []):
                vid = item['id'].get('videoId')
                if not vid: continue
                title = item['snippet']['title']
                channel = item['snippet']['channelTitle']
                pub = item['snippet']['publishedAt']
                results.append({'videoId': vid, 'title': title, 'channel': channel, 'publishedAt': pub})
            return results
    except Exception as e:
        print(f"Error searching '{query}':", e)
        return []

# Test queries for Daily Current Affairs
queries = [
    "Next Exam Current Affairs Today",
    "Current Affairs Today Testbook Krati Maam",
    "Crazy Gk Trick Current Affairs Today",
    "The Hindu Analysis in Hindi Atul Jain Today",
    "Sansad TV Vishesh Latest"
]

print("=== REAL YOUTUBE LIVE SEARCH RESULTS ===")
for q in queries:
    items = search_yt(q, max_results=2, order_by_date=True)
    print(f"\nQuery: '{q}' -> Found {len(items)} videos:")
    for it in items:
        safe_t = it['title'].encode('ascii', errors='ignore').decode('ascii')
        print(f"  [{it['videoId']}] ({it['publishedAt']}) {safe_t}")
