"""
RozgarOne — Automated Telegram Channel Poster
Automatically broadcasts new government job notifications with photos, formatted captions,
and interactive inline buttons to your Telegram channel.
"""

import os
import json
import urllib.request
import urllib.parse
from datetime import datetime

# ==========================================
# CONFIGURATION (Enter your details here)
# ==========================================
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "@YOUR_CHANNEL_USERNAME")  # e.g. @rozgarone_alerts

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "posted_telegram.json")
BASE_URL = "https://rozgarone.web.app"


def load_posted_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_posted_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def send_telegram_job(job):
    """
    Sends a job notification with photo, styled HTML caption, and inline buttons.
    """
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("[!] Please provide a valid TELEGRAM_BOT_TOKEN in telegram_poster.py")
        return False

    title = job.get("title", "Government Job Recruitment 2026")
    org = job.get("org", "Government of India")
    vac = job.get("vac", "Refer Notification")
    last_date = job.get("last_date", "Check Circular")
    job_id = job.get("id") or job.get("slug")
    post_url = f"{BASE_URL}/posts/{job_id}.html"
    apply_url = job.get("apply_url") or post_url
    pdf_url = job.get("pdf") or post_url

    # Image to send with post
    photo_url = f"{BASE_URL}/assets/hero-banner.jpg"

    # Elegant HTML Caption
    caption = (
        f"🔥 <b>{title}</b>\n\n"
        f"🏢 <b>Recruiter:</b> {org}\n"
        f"👥 <b>Total Posts:</b> {vac}\n"
        f"⏰ <b>Last Date:</b> {last_date}\n\n"
        f"⚡ <i>Fast &amp; Verified updates by RozgarOne</i>\n"
        f"🌐 <b>Website:</b> {BASE_URL}"
    )

    # Inline Interactive Buttons
    inline_keyboard = {
        "inline_keyboard": [
            [
                {"text": "🌐 View Full Details & Apply", "url": post_url}
            ],
            [
                {"text": "📄 Download Official PDF", "url": pdf_url},
                {"text": "🎮 Play Free Games", "url": "https://playzoragame.online"}
            ]
        ]
    }

    payload = {
        "chat_id": CHAT_ID,
        "photo": photo_url,
        "caption": caption,
        "parse_mode": "HTML",
        "reply_markup": json.dumps(inline_keyboard)
    }

    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    data = urllib.parse.urlencode(payload).encode("utf-8")

    try:
        req = urllib.request.Request(api_url, data=data, headers={"User-Agent": "RozgarOneBot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            if result.get("ok"):
                print(f"[OK] Broadcasted to Telegram: {title[:50]}...")
                return True
            else:
                print(f"[ERROR] Telegram API Error: {result}")
                return False
    except Exception as e:
        print(f"[ERROR] Failed to send to Telegram: {e}")
        return False


def post_new_jobs(max_posts=3):
    """
    Checks recent jobs from home_data.js and broadcasts any that haven't been posted yet.
    """
    home_data_path = os.path.join(os.path.dirname(__file__), "frontend", "home_data.js")
    if not os.path.exists(home_data_path):
        print("[!] home_data.js not found")
        return

    with open(home_data_path, "r", encoding="utf-8") as f:
        text = f.read()

    try:
        raw = text.split("=", 1)[1].strip().rstrip(";")
        jobs = json.loads(raw)
    except Exception as e:
        print("[!] Failed to parse jobs data:", e)
        return

    history = load_posted_history()
    posted_count = 0

    for job in jobs:
        job_id = job.get("id") or job.get("slug")
        if not job_id:
            continue

        # If not posted yet, post it!
        if job_id not in history:
            success = send_telegram_job(job)
            if success:
                history.append(job_id)
                posted_count += 1
                if posted_count >= max_posts:
                    break

    save_posted_history(history)
    print(f"[DONE] Successfully sent {posted_count} new job alerts to Telegram.")


if __name__ == "__main__":
    post_new_jobs()
