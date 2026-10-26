import urllib.request
import urllib.parse
import json

API_KEY = 'AIzaSyBvAOX1eI-LvOpbENDDos-SaoOeevCDvp0'

categories_queries = {
    "maths": [
        ("Maths Marathon Class SSC CGL RRB NTPC Aditya Ranjan", 3, "viewCount"),
        ("Maths Complete Revision Gagan Pratap", 2, "date")
    ],
    "reasoning": [
        ("Reasoning Marathon Class RRB NTPC SSC CGL Deepak Sir", 3, "viewCount"),
        ("Reasoning Puzzles Tricks Vinay Sir", 2, "date")
    ],
    "gk": [
        ("Polity Samvidhan Marathon Class Khan Sir", 3, "viewCount"),
        ("Static GK Marathon Parcham Classes", 2, "date")
    ],
    "english": [
        ("Complete English Grammar Marathon Neetu Singh", 3, "viewCount"),
        ("120 Rules of English Grammar Nimisha Bansal", 2, "date")
    ],
    "hindi": [
        ("Hindi Vyakaran Complete Marathon UP Police Vivek Sir", 3, "viewCount"),
        ("Hindi Vyakaran Short Tricks Naveen Sir Rojgar with Ankit", 2, "date")
    ],
    "computer": [
        ("Computer Marathon SSC CGL Tier 2 Arora Educator Sachin Sir", 3, "viewCount"),
        ("Computer Awareness RRB NTPC Parmar SSC", 2, "date")
    ],
    "physical": [
        ("Army 1600 Meter Running Tips Commando Physical Academy", 3, "viewCount"),
        ("Police Constable Physical Test Running Long Jump", 2, "date")
    ]
}

def query_yt(q, max_res=2, order="date"):
    encoded_q = urllib.parse.quote(q)
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={encoded_q}&maxResults={max_res}&type=video&order={order}&key={API_KEY}"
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
        print(f"Error {q}:", e)
        return []

print("=== VERIFYING SUBJECT QUERIES ===")
for cat, q_list in categories_queries.items():
    print(f"\n--- {cat.upper()} ---")
    for q, max_r, order in q_list:
        vids = query_yt(q, max_r, order)
        for v in vids:
            safe_t = v['title'][:60].encode('ascii', errors='ignore').decode('ascii')
            print(f"  [{v['videoId']}] ({v['publishedAt']}) {safe_t} | {v['channel'][:25]}")
