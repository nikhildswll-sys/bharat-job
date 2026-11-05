"""
RozgarOne - Daily Morning 7:00 AM AI Sarkari News Digest Engine
Synthesizes the top 5 Sarkari alerts (Jobs, Results, Admit Cards) every morning
for Google Discover, News Article Schema, and Instant Telegram/WhatsApp Broadcasts.
"""

import os
import re
import json
from datetime import datetime, timezone, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
DATA_DIR = os.path.join(BASE_DIR, "data")

IST = timezone(timedelta(hours=5, minutes=30))

def get_ist_now():
    return datetime.now(IST)

def load_top_alerts():
    """Extracts top active jobs, results, and admit cards."""
    alerts = []
    
    # 1. From home_data.js
    home_data_path = os.path.join(FRONTEND_DIR, "home_data.js")
    if os.path.exists(home_data_path):
        try:
            with open(home_data_path, "r", encoding="utf-8") as f:
                c = f.read()
            idx = c.find("[")
            if idx != -1:
                home_jobs = json.loads(c[idx:c.rfind("]")+1])
                for j in home_jobs[:10]:
                    title = j.get("title") or j.get("short_title") or ""
                    vac = j.get("total_vacancies") or "Various"
                    slug = j.get("slug") or ""
                    org = j.get("organization") or "Govt"
                    alerts.append({
                        "type": "JOB",
                        "title": title,
                        "vacancies": vac,
                        "org": org,
                        "slug": slug,
                        "url": f"https://rozgarone.online/posts/{slug}" if slug else "https://rozgarone.online/latest-jobs"
                    })
        except Exception as e:
            print(f"[!] Error loading home_data.js: {e}")

    # 2. From master_index.json for latest results and admit cards
    master_path = os.path.join(DATA_DIR, "master_index.json")
    if os.path.exists(master_path):
        try:
            with open(master_path, "r", encoding="utf-8") as f:
                master = json.load(f)
            
            for j in master[:100]:
                cat = (j.get("category_id") or j.get("cat") or "").lower()
                title = j.get("title") or ""
                slug = j.get("slug") or ""
                url = f"https://rozgarone.online/posts/{slug}" if slug else "https://rozgarone.online/"

                if "result" in cat or "result" in title.lower():
                    alerts.append({
                        "type": "RESULT",
                        "title": title,
                        "vacancies": j.get("total_vacancies") or "",
                        "org": j.get("organization") or "Commission",
                        "slug": slug,
                        "url": url
                    })
                elif "admit" in cat or "admit" in title.lower():
                    alerts.append({
                        "type": "ADMIT",
                        "title": title,
                        "vacancies": j.get("total_vacancies") or "",
                        "org": j.get("organization") or "Commission",
                        "slug": slug,
                        "url": url
                    })
        except Exception as e:
            print(f"[!] Error loading master_index.json: {e}")

    return alerts


def build_digest():
    now = get_ist_now()
    date_str_hi = now.strftime("%d %B %Y").replace("November", "नवंबर").replace("December", "दिसंबर").replace("January", "जनवरी").replace("February", "फरवरी").replace("March", "मार्च").replace("April", "अप्रैल").replace("May", "मई").replace("June", "जून").replace("July", "जुलाई").replace("August", "अगस्त").replace("September", "सितंबर").replace("October", "अक्टूबर")
    date_str_en = now.strftime("%d %B %Y")
    day_name_hi = {"Monday": "सोमवार", "Tuesday": "मंगलवार", "Wednesday": "बुधवार", "Thursday": "गुरुवार", "Friday": "शुक्रवार", "Saturday": "शनिवार", "Sunday": "रविवार"}.get(now.strftime("%A"), "दैनिक")

    alerts = load_top_alerts()
    top_jobs = [a for a in alerts if a["type"] == "JOB"][:4]
    top_results = [a for a in alerts if a["type"] == "RESULT"][:2]
    top_admits = [a for a in alerts if a["type"] == "ADMIT"][:2]

    # Headline
    headline_hi = f"दैनिक सरकारी रोजगार बुलेटिन ({date_str_hi}): रेलवे, यूपीएसएसएससी और रक्षा भर्ती में 5 बड़े अपडेट"
    headline_en = f"Daily Sarkari Employment Digest ({date_str_en}): Top 5 Vacancy & Result Alerts"

    # 5 Big News Bullets
    bullets = []
    
    # Bullet 1: Top Job 1
    if len(top_jobs) > 0:
        j1 = top_jobs[0]
        bullets.append({
            "badge": "LATEST RECRUITMENT",
            "badge_color": "blue",
            "title_hi": f"{j1['title']} ({j1['vacancies']} पद) के लिए आवेदन प्रक्रिया सक्रिय",
            "desc_hi": f"विभाग द्वारा आधिकारिक विज्ञापन जारी। इच्छुक उम्मीदवार पात्रता व अंतिम तिथि की जांच कर RozgarOne पर सीधे ऑनलाइन आवेदन कर सकते हैं।",
            "url": j1["url"]
        })

    # Bullet 2: Top Job 2
    if len(top_jobs) > 1:
        j2 = top_jobs[1]
        bullets.append({
            "badge": "TOP VACANCY",
            "badge_color": "emerald",
            "title_hi": f"{j2['title']} के लिए ऑनलाइन रजिस्ट्रेशन शुरू",
            "desc_hi": f"कुल {j2['vacancies']} रिक्तियों के लिए शैक्षिक योग्यता और आयु सीमा की पूर्ण जानकारी पोर्टल पर उपलब्ध है।",
            "url": j2["url"]
        })

    # Bullet 3: Top Job 3 (State / Technical)
    if len(top_jobs) > 2:
        j3 = top_jobs[2]
        bullets.append({
            "badge": "STATE & TECHNICAL",
            "badge_color": "indigo",
            "title_hi": f"{j3['title']} भर्ती सूचना जारी",
            "desc_hi": f"पात्र युवा अंतिम तिथि से पूर्व आवेदन फॉर्म भरें ताकि सर्वर कंजेशन से बचा जा सके।",
            "url": j3["url"]
        })

    # Bullet 4: Top Result / Cutoff
    if len(top_results) > 0:
        r1 = top_results[0]
        bullets.append({
            "badge": "RESULT OUT",
            "badge_color": "rose",
            "title_hi": f"{r1['title']} आधिकारिक पोर्टल पर घोषित",
            "desc_hi": f"परीक्षार्थी अपना रोल नंबर व स्कोर कार्ड सीधे आधिकारिक सर्वर लिंक से चेक कर सकते हैं।",
            "url": r1["url"]
        })
    elif len(top_jobs) > 3:
        j4 = top_jobs[3]
        bullets.append({
            "badge": "CENTRAL GOVT",
            "badge_color": "amber",
            "title_hi": f"{j4['title']} नोटिफिकेशन अपडेट",
            "desc_hi": f"विभागीय दिशा-निर्देशों के अनुसार आवेदन प्रक्रिया चालू है।",
            "url": j4["url"]
        })

    # Bullet 5: Top Admit Card / Exam Schedule
    if len(top_admits) > 0:
        a1 = top_admits[0]
        bullets.append({
            "badge": "ADMIT CARD",
            "badge_color": "purple",
            "title_hi": f"{a1['title']} परीक्षा के लिए हॉल टिकट जारी",
            "desc_hi": f"उम्मीदवार अपने परीक्षा शहर व शिफ्ट टाइमिंग का विवरण तुरंत डाउनलोड करें।",
            "url": a1["url"]
        })
    elif len(top_jobs) > 4:
        j5 = top_jobs[4]
        bullets.append({
            "badge": "DEFENSE & POLICE",
            "badge_color": "cyan",
            "title_hi": f"{j5['title']} भर्ती प्रक्रिया विवरण",
            "desc_hi": f"शारीरिक दक्षता व लिखित परीक्षा के मानक वेबसाइट पर देखें।",
            "url": j5["url"]
        })

    # Format Telegram / WhatsApp Ready Share Text
    share_lines = [
        f"🌅 *रोजगार वन दैनिक बुलेटिन | {date_str_hi} ({day_name_hi})*",
        f"🇮🇳 *आज की 5 सबसे बड़ी सरकारी नौकरियां व रिजल्ट्स*\n"
    ]
    for i, b in enumerate(bullets, 1):
        share_lines.append(f"{i}️⃣ *{b['title_hi']}*")
        share_lines.append(f"   👉 लिंक: {b['url']}\n")
    
    share_lines.append("⚡ *सभी ऑफिशियल पीडीएफ व ऑनलाइन आवेदन लिंक:*")
    share_lines.append("🌐 https://rozgarone.online")
    share_lines.append("\n📢 *अपने सभी दोस्तों और ग्रुप्स में तुरंत शेयर करें!*")
    share_text = "\n".join(share_lines)

    digest_data = {
        "date_hi": date_str_hi,
        "date_en": date_str_en,
        "day_hi": day_name_hi,
        "updated_at": now.strftime("%Y-%m-%d %H:%M:%S IST"),
        "headline_hi": headline_hi,
        "headline_en": headline_en,
        "bullets": bullets,
        "share_text": share_text
    }

    # Save to JSON
    json_path = os.path.join(FRONTEND_DIR, "daily_digest.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(digest_data, f, ensure_ascii=False, indent=2)

    # Save to JS for client-side rendering
    js_path = os.path.join(FRONTEND_DIR, "daily_digest_data.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(f"window.ROZGAR_DAILY_DIGEST = {json.dumps(digest_data, ensure_ascii=False, indent=2)};\n")

    print(f"[OK] Daily AI News Digest successfully generated for {date_str_en}!")
    return digest_data


if __name__ == "__main__":
    build_digest()
