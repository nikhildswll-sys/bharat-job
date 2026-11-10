import urllib.request
import urllib.parse
import json
import os
import sys
import re
import html
from datetime import datetime, timezone, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
OUTPUT_FILE = os.path.join(FRONTEND_DIR, "video_classes_data.js")

API_KEY = os.environ.get("YOUTUBE_API_KEY", "AIzaSyBvAOX1eI-LvOpbENDDos-SaoOeevCDvp0")

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def search_yt(query, max_results=3, order_by_date=False):
    encoded_q = urllib.parse.quote(query)
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={encoded_q}&maxResults={max_results}&type=video&key={API_KEY}"
    if order_by_date:
        url += "&order=date"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            results = []
            for item in data.get('items', []):
                vid = item['id'].get('videoId')
                if not vid: continue
                title = html.unescape(item['snippet']['title']).strip()
                channel = html.unescape(item['snippet']['channelTitle']).strip()
                pub = item['snippet']['publishedAt']
                bad_words = ['coupon', 'offer', 'discount', 'code today', 'batch join', 'unboxing', 'reaction']
                if any(w in title.lower() for w in bad_words):
                    continue
                results.append({
                    'videoId': vid,
                    'title': title,
                    'channel': channel,
                    'publishedAt': pub
                })
            return results
    except Exception as e:
        print(f"Error searching '{query}':", e)
        return []

def main():
    now_ist = datetime.now(timezone(timedelta(hours=5, minutes=30)))
    today_str = now_ist.strftime("%d %B %Y")
    today_short = now_ist.strftime("%d %b %Y")
    print(f"[INFO] Rebuilding YouTube Classes for {today_str} with REAL Fresh Videos...")

    # 1. Newspaper & Editorial Bulletins (Order = Date)
    print("  Fetching Daily News Desk...")
    hindu_res = search_yt(f"the hindu analysis atul jain in hindi", max_results=2, order_by_date=True)
    hindu_vid = hindu_res[0] if hindu_res else {
        "videoId": "njvhbG8tZp0",
        "title": f"The Hindu Editorial & Current Affairs Analysis | UPSC Atul Jain",
        "channel": "UPSC Hindi Atul Jain"
    }

    krati_res = search_yt(f"Current Affairs Today Krati Maam Testbook", max_results=2, order_by_date=True)
    krati_vid = krati_res[0] if krati_res else {
        "videoId": "xJY72569gwQ",
        "title": f"Current Affairs Today | Daily Current Affairs by Krati Ma'am",
        "channel": "Testbook"
    }

    sansad_res = search_yt("Sansad TV Vishesh Latest", max_results=2, order_by_date=True)
    sansad_vid = sansad_res[0] if sansad_res else {
        "videoId": "ubcG98Lx0oY",
        "title": "Sansad TV Vishesh: Cabinet Decisions & Parliamentary Analysis",
        "channel": "Sansad TV Official"
    }

    newspaper_bulletins = [
        {
            "id": "news-1",
            "title": "DD News LIVE Stream: 24x7 National & Employment News Bulletin",
            "channel": "DD News Official",
            "videoId": "qD6GkaU2lD0",
            "duration": "Live Daily",
            "badge": "NATIONAL BULLETIN",
            "description": "Official government 24x7 live bulletin covering national recruitment notices, cabinet decisions, and daily employment updates."
        },
        {
            "id": "news-2",
            "title": hindu_vid["title"],
            "channel": hindu_vid["channel"],
            "videoId": hindu_vid["videoId"],
            "duration": "55:30",
            "badge": "EDITORIAL ANALYSIS",
            "description": "Deep dive into today's major editorial columns, international relations, economic policies, and governance developments."
        },
        {
            "id": "news-3",
            "title": krati_vid["title"],
            "channel": krati_vid["channel"],
            "videoId": krati_vid["videoId"],
            "duration": "45:00",
            "badge": "EXAM HEADLINES",
            "description": "Complete exam-focused breakdown of today's notifications, cabinet decisions, appointments, and sports news."
        },
        {
            "id": "news-4",
            "title": sansad_vid["title"],
            "channel": sansad_vid["channel"],
            "videoId": sansad_vid["videoId"],
            "duration": "25:40",
            "badge": "CABINET & BILLS",
            "description": "Special analytical coverage on government welfare schemes, economic reforms, and parliamentary updates."
        }
    ]

    # 2. Daily Current Affairs Classes (Order = Date)
    print("  Fetching Daily Current Affairs...")
    ca_items = []
    # 1. Next Exam Daily Dose
    ne_res = search_yt("Next Dose Current Affairs Next Exam in Hindi", max_results=3, order_by_date=True)
    if ne_res:
        ca_items.append(ne_res[0])
    else:
        ca_items.append({"videoId": "cmDJ6R72T1A", "title": "Next Dose | 26 October 2026 Current Affairs | Daily Current Affairs | Next Exam", "channel": "Next Exam"})

    # 2. Krati Ma'am Testbook Daily Current Affairs
    km_res = search_yt("Current Affairs Today Krati Maam Testbook", max_results=3, order_by_date=True)
    if km_res:
        ca_items.append(km_res[0])
    else:
        ca_items.append({"videoId": "xJY72569gwQ", "title": "Current Affairs Today | 26 October 2026 | Daily Current Affairs by Krati Ma'am", "channel": "Testbook"})

    # 3. Crazy Gk Trick Daily Current Affairs
    cg_res = search_yt("Crazy Gk Trick Daily Current Affairs Today", max_results=3, order_by_date=True)
    if cg_res:
        ca_items.append(cg_res[0])
    else:
        ca_items.append({"videoId": "IVsvl6K6Bps", "title": "Daily Current Affairs | Current Affairs Today | Crazy Gk Trick", "channel": "Crazy GkTrick"})

    ca_videos = []
    for item in ca_items[:3]:
        ca_videos.append({
            "id": f"ca-{item['videoId']}",
            "title": item["title"],
            "channel": item["channel"],
            "videoId": item["videoId"],
            "duration": "45:00",
            "views": "Fresh Today",
            "exam": "SSC CGL, GD, RRB NTPC, Banking, State PSC",
            "tags": ["Current Affairs", "Daily GK", "Today Analysis"]
        })

    # 3. Maths Classes
    print("  Fetching Maths Classes...")
    math_res = search_yt("Maths Tricks Simplification Aditya Ranjan Sir", max_results=2, order_by_date=False)
    gagan_res = search_yt("Maths Complete Revision Gagan Pratap", max_results=2, order_by_date=True)
    math_videos = []
    for m in (math_res[:1] + gagan_res[:2]):
        math_videos.append({
            "id": f"math-{m['videoId']}",
            "title": m["title"],
            "channel": m["channel"],
            "videoId": m["videoId"],
            "duration": "35:00",
            "views": "Top Class",
            "exam": "SSC CGL, CHSL, MTS, CPO, RRB",
            "tags": ["Maths", "Calculation Speed", "Short Tricks"]
        })

    # 4. Reasoning Classes
    print("  Fetching Reasoning Classes...")
    reas_res1 = search_yt("SSC CGL Reasoning Classes Deepak Sir", max_results=2, order_by_date=True)
    reas_res2 = search_yt("RRB NTPC Reasoning Marathon Vinay Sir", max_results=2, order_by_date=False)
    reas_videos = []
    for r in (reas_res1[:1] + reas_res2[:2]):
        reas_videos.append({
            "id": f"reas-{r['videoId']}",
            "title": r["title"],
            "channel": r["channel"],
            "videoId": r["videoId"],
            "duration": "40:00",
            "views": "Top Class",
            "exam": "RRB NTPC, Group D, SSC CGL, Police",
            "tags": ["Reasoning", "Puzzles", "Logical Tricks"]
        })

    # 5. GK & GS Classes
    print("  Fetching GK Classes...")
    gk_res1 = search_yt("Polity Samvidhan Class Khan Sir", max_results=2, order_by_date=False)
    gk_res2 = search_yt("Static GK Marathon Parcham Classes", max_results=2, order_by_date=True)
    gk_videos = []
    for g in (gk_res1[:1] + gk_res2[:2]):
        gk_videos.append({
            "id": f"gk-{g['videoId']}",
            "title": g["title"],
            "channel": g["channel"],
            "videoId": g["videoId"],
            "duration": "48:00",
            "views": "Top Class",
            "exam": "UPSC, SSC, State PSC, Police, Railways",
            "tags": ["Indian Polity", "Samvidhan", "Static GK"]
        })

    # 6. English Classes
    print("  Fetching English Classes...")
    eng_res1 = search_yt("120 Rules of English Grammar Nimisha Bansal", max_results=2, order_by_date=False)
    eng_res2 = search_yt("Complete English Grammar Neetu Singh Maam", max_results=2, order_by_date=True)
    eng_videos = []
    for e in (eng_res1[:1] + eng_res2[:2]):
        eng_videos.append({
            "id": f"eng-{e['videoId']}",
            "title": e["title"],
            "channel": e["channel"],
            "videoId": e["videoId"],
            "duration": "45:00",
            "views": "Top Class",
            "exam": "SSC CGL, CHSL, CPO, CDS, Banking",
            "tags": ["Grammar Rules", "Error Detection", "Vocabulary"]
        })

    # 7. Hindi Classes
    print("  Fetching Hindi Classes...")
    hin_res1 = search_yt("Hindi Vyakaran Complete Marathon UP Police Vivek Sir", max_results=2, order_by_date=False)
    hin_res2 = search_yt("Hindi Vyakaran Short Tricks Naveen Sir Rojgar with Ankit", max_results=2, order_by_date=True)
    hindi_videos = []
    for h in (hin_res1[:1] + hin_res2[:2]):
        hindi_videos.append({
            "id": f"hin-{h['videoId']}",
            "title": h["title"],
            "channel": h["channel"],
            "videoId": h["videoId"],
            "duration": "50:00",
            "views": "Top Class",
            "exam": "UP Police, SSC GD, CTET, Bihar Police",
            "tags": ["Hindi Vyakaran", "Sandhi", "Samas", "Ras Chhand"]
        })

    # 8. Computer Classes
    print("  Fetching Computer Classes...")
    comp_res1 = search_yt("Computer Marathon SSC CGL Tier 2 Arora Educator Sachin Sir", max_results=2, order_by_date=False)
    comp_res2 = search_yt("Computer Awareness RRB NTPC Parmar SSC", max_results=2, order_by_date=True)
    comp_videos = []
    for c in (comp_res1[:1] + comp_res2[:2]):
        comp_videos.append({
            "id": f"comp-{c['videoId']}",
            "title": c["title"],
            "channel": c["channel"],
            "videoId": c["videoId"],
            "duration": "35:00",
            "views": "Top Class",
            "exam": "SSC CGL Tier-2, Delhi Police, RRB",
            "tags": ["MS Office", "Networking", "Computer Theory"]
        })

    # 9. Physical Training
    print("  Fetching Physical Classes...")
    phys_res1 = search_yt("Army 1600 Meter Running Tips Commando Physical Academy", max_results=2, order_by_date=False)
    phys_res2 = search_yt("Police Constable Physical Test Running Long Jump", max_results=2, order_by_date=True)
    phys_videos = []
    for p in (phys_res1[:1] + phys_res2[:2]):
        phys_videos.append({
            "id": f"phys-{p['videoId']}",
            "title": p["title"],
            "channel": p["channel"],
            "videoId": p["videoId"],
            "duration": "15:00",
            "views": "Top Class",
            "exam": "Army Agniveer, UP/Delhi Police, SSC GD",
            "tags": ["1600m Running", "Physical Test", "Medical Prep"]
        })

    # 10. Official Online Form Guides
    form_guides = [
        {
            "id": "form-1",
            "title": "SSC OTR (One Time Registration) Kaise Kare: New Portal Live Step-by-Step",
            "channel": "Online Update STM",
            "videoId": "83vWEnN2pSc",
            "exam": "SSC OTR Portal",
            "tags": ["SSC OTR", "Registration", "Photo Upload"]
        },
        {
            "id": "form-2",
            "title": "How to Fill SSC CGL & CHSL Online Form: Photo, Signature, Post Preference",
            "channel": "A24 Knowledge",
            "videoId": "1uHHXNYYD8s",
            "exam": "SSC CGL / CHSL",
            "tags": ["SSC Form", "Form Filling", "Post Preference"]
        },
        {
            "id": "form-3",
            "title": "Indian Army Agniveer Online Form Fill Up: Rally Registration Guidelines",
            "channel": "A24 Knowledge",
            "videoId": "98FvxNojU18",
            "exam": "Indian Army Agniveer",
            "tags": ["Agniveer Army", "Online Form", "Rally Notice"]
        },
        {
            "id": "form-4",
            "title": "Indian Navy Agniveer SSR & MR Online Form Apply Step-by-Step",
            "channel": "A24 Knowledge",
            "videoId": "jRc3i0cKsgg",
            "exam": "Indian Navy",
            "tags": ["Navy SSR", "Navy MR", "Apply Guide"]
        },
        {
            "id": "form-5",
            "title": "UP Police Constable Online Form Kaise Bhare: Complete Form Demo",
            "channel": "A24 Knowledge",
            "videoId": "TFyR0yIkeCc",
            "exam": "UP Police Constable",
            "tags": ["UP Police", "Form Demo", "Documents"]
        },
        {
            "id": "form-6",
            "title": "RRB NTPC Online Form Fill Up: Create Account, Zone Selection & Payment",
            "channel": "A24 Knowledge",
            "videoId": "_DrfVmohke8",
            "exam": "Railway RRB NTPC",
            "tags": ["RRB NTPC", "Railway Form", "Zone Selection"]
        },
        {
            "id": "form-7",
            "title": "CBSE Private Candidate Form Fill Up: Class 10th & 12th Full Demo",
            "channel": "Harshit Ki Padhai",
            "videoId": "aocTjiOIPB4",
            "exam": "CBSE Private Exam",
            "tags": ["CBSE Private", "Form Fill Up", "Admit Card"]
        },
        {
            "id": "form-8",
            "title": "IBPS Clerk / PO Online Form Fill Up: Left Thumb & Declaration Upload",
            "channel": "A24 Knowledge",
            "videoId": "Jkk_SktVn5g",
            "exam": "Banking IBPS",
            "tags": ["IBPS Clerk", "Declaration", "Thumb Impression"]
        }
    ]

    database = {
        "last_updated": today_str,
        "newspaper_bulletins": newspaper_bulletins,
        "categories": [
            {
                "id": "current_affairs",
                "name": "Daily Current Affairs & GK",
                "description": f"Daily fresh morning news headlines, editorial analyses, and current affairs for {today_str}.",
                "videos": ca_videos
            },
            {
                "id": "maths",
                "name": "Speed Maths & Quantitative Aptitude",
                "description": "Vedic maths calculation speed, simplification short tricks, and chapterwise concept marathons.",
                "videos": math_videos
            },
            {
                "id": "reasoning",
                "name": "Reasoning Ability & Logic Puzzles",
                "description": "High-scoring syllogisms, blood relations, seating arrangements, and speed tricks.",
                "videos": reas_videos
            },
            {
                "id": "gk",
                "name": "General Studies, Polity & Static GK",
                "description": "Indian Constitution, historical events, geography maps, and static general awareness.",
                "videos": gk_videos
            },
            {
                "id": "english",
                "name": "English Grammar, Vocab & Comprehension",
                "description": "Essential 120 grammar rules, cloze tests, error detection, and daily root words vocabulary.",
                "videos": eng_videos
            },
            {
                "id": "hindi",
                "name": "Hindi Vyakaran (General Hindi)",
                "description": "Special Hindi grammar coverage for UP Police, SSC GD, CTET, and State SI examinations.",
                "videos": hindi_videos
            },
            {
                "id": "computer",
                "name": "Computer Awareness & Practical",
                "description": "Tier-2 qualifying computer marathons, MS Office shortcuts, hardware, and networking basics.",
                "videos": comp_videos
            },
            {
                "id": "physical",
                "name": "Physical Efficiency (PET) & Medical Guide",
                "description": "1600-meter stamina building, police chest/height measurements, and medical tips.",
                "videos": phys_videos
            },
            {
                "id": "form_guides",
                "name": "Official Online Form Filling Guides",
                "description": "Avoid rejection: step-by-step verified application submission demos with official documents.",
                "videos": form_guides
            }
        ],
        "form_guides": form_guides
    }

    js_content = f"""/**
 * RozgarOne Official Video Classes, News Bulletins & Form Filling Guides Database
 * Auto-synced daily via YouTube Data API v3
 * Last Synced: {today_str}
 */

window.ROZGAR_VIDEO_CLASSES = {json.dumps(database, ensure_ascii=False, indent=4)};

window.ROZGAR_FORM_GUIDES = window.ROZGAR_VIDEO_CLASSES.form_guides;
"""

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(js_content)

    print(f"[SUCCESS] Real Fresh Video Classes database generated cleanly at: {OUTPUT_FILE}")

    # Automatically bump cache-busting timestamp in all frontend consumers
    v_ts = now_ist.strftime("%Y%m%d_%H%M%S")
    for html_name in ['prep.html', 'news.html', 'index.html']:
        hp = os.path.join(FRONTEND_DIR, html_name)
        if os.path.exists(hp):
            with open(hp, 'r', encoding='utf-8') as f:
                hc = f.read()
            new_hc = re.sub(r'video_classes_data\.js(?:\?v=[^"\'\s>]+)?', f'video_classes_data.js?v={v_ts}', hc)
            if new_hc != hc:
                with open(hp, 'w', encoding='utf-8') as f:
                    f.write(new_hc)
                print(f"[OK] Updated video_classes_data.js cache version in {html_name}")

if __name__ == '__main__':
    main()
