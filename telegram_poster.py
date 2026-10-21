"""
RozgarOne — Automated Telegram Channel Poster
Automatically broadcasts new government job notifications, admit cards, and results
to the Telegram channel @rozgarone every 15 minutes.
"""

import os
import sys
import re
import json
import time
import argparse
import urllib.request
import urllib.parse
from datetime import datetime

# ==========================================
# CONFIGURATION
# ==========================================
_DEFAULT_BOT_TOKEN = "8436024834:AAEcIv31LaCxAPEqAMRHxMKQ6gSiF0ZhfY4"
_DEFAULT_CHAT_ID = "@rozgarone"

_env_token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
_env_chat = os.getenv("TELEGRAM_CHAT_ID", "").strip()

BOT_TOKEN = _env_token if _env_token else _DEFAULT_BOT_TOKEN
CHAT_ID = _env_chat if _env_chat else _DEFAULT_CHAT_ID

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "posted_telegram.json")
BASE_URL = "https://rozgarone.web.app"


def load_posted_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return set(data) if isinstance(data, list) else set()
        except Exception as e:
            print(f"[!] Warning reading history: {e}")
            return set()
    return set()


def sync_git_pull():
    try:
        import subprocess
        subprocess.run("git pull origin main --quiet", cwd=BASE_DIR, shell=True, timeout=30)
    except Exception:
        pass


def sync_git_push():
    try:
        import subprocess
        subprocess.run("git add posted_telegram.json", cwd=BASE_DIR, shell=True, timeout=20)
        subprocess.run('git commit -m "Auto update posted_telegram.json [skip ci]"', cwd=BASE_DIR, shell=True, timeout=20)
        subprocess.run("git push origin main --quiet", cwd=BASE_DIR, shell=True, timeout=30)
    except Exception:
        pass


def save_posted_history(history_set):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(list(history_set), f, indent=2)
        sync_git_push()
    except Exception as e:
        print(f"[!] Warning saving history: {e}")


def clean_html(text):
    if not text:
        return ""
    # Strip HTML tags but preserve inner text
    text = re.sub(r'<[^>]+>', '', str(text))
    # Escape Telegram HTML reserved characters
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').strip()


def send_telegram_job(job):
    """
    Sends a formatted notification to Telegram with banner and inline action buttons.
    """
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("[!] Invalid Telegram Bot Token")
        return False

    job_id = job.get("id") or job.get("slug")
    if not job_id:
        return False

    title = clean_html(job.get("title") or "Government Recruitment 2026")
    org = clean_html(job.get("org") or job.get("organization") or "Government of India")
    vac = clean_html(job.get("vac") or job.get("total_vacancies") or "Multiple Posts")
    status = (job.get("status") or "Application Open").strip()
    post_date = clean_html(job.get("date") or job.get("post_date") or "2026")

    post_url = f"{BASE_URL}/posts/{job_id}.html"

    # Status-specific header, icon, and caption details
    status_lower = status.lower()
    if 'result' in status_lower:
        badge = "🏆 <b>EXAM RESULT DECLARED</b>"
        detail_line = f"📊 <b>Status:</b> Scorecard / Merit List Declared"
    elif 'admit' in status_lower:
        badge = "🎫 <b>ADMIT CARD / HALL TICKET OUT</b>"
        detail_line = f"📥 <b>Status:</b> Download Exam Hall Ticket"
    elif 'answer key' in status_lower:
        badge = "🔑 <b>OFFICIAL ANSWER KEY RELEASED</b>"
        detail_line = f"📝 <b>Status:</b> Answer Key &amp; Objection Link Live"
    elif 'admission' in status_lower:
        badge = "🎓 <b>ADMISSION NOTIFICATION 2026</b>"
        detail_line = f"👥 <b>Seats / Intake:</b> {vac}"
    else:
        badge = "🚨 <b>NEW GOVT RECRUITMENT 2026</b>"
        detail_line = f"👥 <b>Total Vacancies:</b> {vac}\n⏰ <b>Notification Date:</b> {post_date}"

    caption = (
        f"{badge}\n\n"
        f"📌 <b>{title}</b>\n\n"
        f"🏢 <b>Recruiter:</b> {org}\n"
        f"{detail_line}\n\n"
        f"⚡ <i>Fastest verified updates by RozgarOne</i>\n"
        f"🌐 <b>Website:</b> {BASE_URL}"
    )

    # Clean, professional interactive buttons
    inline_keyboard = {
        "inline_keyboard": [
            [
                {"text": "🌐 Check Full Notification & Details", "url": post_url}
            ],
            [
                {"text": "📢 Join Telegram Channel", "url": "https://t.me/rozgarone"},
                {"text": "⚡ View All Latest Jobs", "url": BASE_URL}
            ]
        ]
    }

    photo_url = f"{BASE_URL}/assets/hero-banner.jpg"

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
        req = urllib.request.Request(api_url, data=data, headers={"User-Agent": "RozgarOneBot/2.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            if res.get("ok"):
                msg_id = res.get("result", {}).get("message_id")
                print(f"[OK] Broadcasted to Telegram: {title[:45]}... (Msg #{msg_id})")
                return True
            else:
                print(f"[ERROR] Telegram API Error: {res}")
                return False
    except Exception as e:
        print(f"[ERROR] Failed to send Telegram photo: {e}")
        # Fallback to sendMessage if photo fails
        try:
            msg_payload = {
                "chat_id": CHAT_ID,
                "text": caption,
                "parse_mode": "HTML",
                "reply_markup": json.dumps(inline_keyboard)
            }
            msg_data = urllib.parse.urlencode(msg_payload).encode("utf-8")
            req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data=msg_data, headers={"User-Agent": "RozgarOneBot/2.0"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                return bool(res.get("ok"))
        except Exception as ex2:
            print(f"[ERROR] Fallback text failed too: {ex2}")
            return False


def load_candidate_jobs():
    """
    Loads all jobs from frontend/data.js (or master_index.json) sorted by recency and relevance.
    """
    jobs = []
    data_js_path = os.path.join(BASE_DIR, "frontend", "data.js")
    master_index_path = os.path.join(BASE_DIR, "data", "master_index.json")

    if os.path.exists(data_js_path):
        try:
            with open(data_js_path, "r", encoding="utf-8") as f:
                content = f.read()
                raw = content.split("=", 1)[1].strip().rstrip(";")
                jobs = json.loads(raw)
        except Exception as e:
            print(f"[-] Error loading data.js: {e}")

    if not jobs and os.path.exists(master_index_path):
        try:
            with open(master_index_path, "r", encoding="utf-8") as f:
                jobs = json.load(f)
        except Exception as e:
            print(f"[-] Error loading master_index.json: {e}")

    # Prioritize:
    # 1. Active 2026 recruitment jobs
    # 2. Trending jobs
    # 3. Admit cards and results
    def score_job(j):
        title = (j.get("title") or "").lower()
        status = (j.get("status") or "").lower()
        score = 0
        if "2026" in title:
            score += 50
        elif "2025" in title:
            score += 20
        if j.get("is_trending"):
            score += 30
        if "application open" in status:
            score += 15
        elif "admit card" in status:
            score += 12
        elif "result" in status:
            score += 10
        return score

    # Stable sort by score descending
    jobs_sorted = sorted(jobs, key=score_job, reverse=True)
    return jobs_sorted


def post_next_batch(count=1):
    """
    Finds the next unposted jobs and broadcasts them to Telegram.
    """
    sync_git_pull()
    history = load_posted_history()
    all_jobs = load_candidate_jobs()

    if not all_jobs:
        print("[!] No jobs available to post.")
        return 0

    unposted = [j for j in all_jobs if (j.get("id") or j.get("slug")) not in history]
    print(f"[*] Found {len(unposted)} unposted jobs out of {len(all_jobs)} total available.")

    if not unposted:
        print("[OK] All jobs have already been posted to Telegram! Resetting old history cycle...")
        history.clear()
        unposted = all_jobs

    posted_now = 0
    for job in unposted:
        jid = job.get("id") or job.get("slug")
        success = send_telegram_job(job)
        if success:
            history.add(jid)
            posted_now += 1
            # Rate limiting delay between successive posts in batch
            time.sleep(2.5)
            if posted_now >= count:
                break

    save_posted_history(history)
    print(f"[DONE] Posted {posted_now} updates to Telegram channel. Total in history: {len(history)}")
    return posted_now


def run_continuous_loop(interval_minutes=15, posts_per_cycle=1):
    """
    Runs continuously, posting new jobs every interval_minutes (default: 15 min).
    """
    print(f"===========================================================")
    print(f"[*] RozgarOne Telegram Auto-Poster started!")
    print(f"[*] Interval: Every {interval_minutes} minutes")
    print(f"[*] Posts per cycle: {posts_per_cycle}")
    print(f"[*] Channel: {CHAT_ID}")
    print(f"===========================================================")

    while True:
        try:
            print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Checking for unposted updates...")
            post_next_batch(count=posts_per_cycle)
        except Exception as e:
            print(f"[ERROR] Exception in cycle: {e}")

        print(f"[*] Sleeping for {interval_minutes} minutes until next cycle...")
        time.sleep(interval_minutes * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RozgarOne Telegram Auto-Poster")
    parser.add_argument("--batch", type=int, default=1, help="Number of jobs to post immediately (default: 1)")
    parser.add_argument("--loop", type=int, default=0, help="Run continuously in a loop every N minutes (e.g. 15)")
    args = parser.parse_args()

    if args.loop > 0:
        run_continuous_loop(interval_minutes=args.loop, posts_per_cycle=args.batch)
    else:
        post_next_batch(count=args.batch)
