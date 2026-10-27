"""
RozgarOne — Automated Telegram Channel Poster
Automatically broadcasts genuine NEW government job notifications, admit cards, and results
to the Telegram channel @rozgarone.

Key Principles:
1. ONLY POSTS LATEST: Only picks live front-page items from frontend/sarkari_order.js.
2. NO ARCHIVE/OLD SPAM: Never digs into historical archives. If all live items are already posted, DOES NOT POST ANYTHING.
3. DIRECT WEBSITE LINKS: Every message and inline button provides direct 1-click links to rozgarone.online.
4. UNIQUE DYNAMIC CARDS: Generates a distinct branded card graphic for every single post.
"""

import os
import sys
import re
import json
import time
import argparse
import textwrap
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
BASE_URL = "https://rozgarone.online"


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
        subprocess.run('git commit -m "Auto: Update Telegram posted history [skip ci]"', cwd=BASE_DIR, shell=True, timeout=20)
        subprocess.run("git push origin main --quiet", cwd=BASE_DIR, shell=True, timeout=30)
    except Exception:
        pass


def save_posted_history(history_set):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted(list(history_set)), f, indent=2)
        sync_git_push()
    except Exception as e:
        print(f"[!] Warning saving history: {e}")


def clean_html(text):
    if not text:
        return ""
    text = re.sub(r'<[^>]+>', '', str(text))
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').strip()


def get_font(size, bold=False):
    """
    Attempts to load a crisp TrueType font across Windows & Ubuntu runners,
    falling back cleanly to default PIL font.
    """
    try:
        from PIL import ImageFont
        candidate_paths = [
            'C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf',
            'C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf',
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
            '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
        ]
        for p in candidate_paths:
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    continue
        try:
            return ImageFont.load_default(size=size)
        except:
            return ImageFont.load_default()
    except Exception:
        return None


def generate_post_banner_card(job, out_path):
    """
    Creates a unique, high-definition 1200x675 graphic card tailored to the job's
    exact category (Result, Admit Card, Answer Key, or Recruitment).
    """
    try:
        from PIL import Image, ImageDraw

        title = (job.get("title") or "Government Recruitment Notification 2026").strip()
        org = (job.get("org") or job.get("organization") or "Government of India").strip()
        vac = (job.get("vac") or job.get("total_vacancies") or "Official Vacancy").strip()
        status = (job.get("status") or "Application Open").strip()
        cat = (job.get("category_id") or job.get("cat") or "").lower()
        status_lower = status.lower()

        # Category styling
        if 'result' in status_lower or 'result' in cat:
            badge_text = "🏆 EXAM RESULT DECLARED"
            badge_bg = "#9333ea"
            accent_color = "#fde047"
            bg_top = "#3b0764"
            bg_bot = "#0f172a"
        elif 'admit' in status_lower or 'admit' in cat:
            badge_text = "🎫 ADMIT CARD / HALL TICKET OUT"
            badge_bg = "#059669"
            accent_color = "#6ee7b7"
            bg_top = "#064e3b"
            bg_bot = "#022c22"
        elif 'answer' in status_lower or 'answer' in cat:
            badge_text = "🔑 ANSWER KEY & OBJECTIONS LIVE"
            badge_bg = "#0284c7"
            accent_color = "#7dd3fc"
            bg_top = "#083344"
            bg_bot = "#0f172a"
        elif 'admission' in status_lower or 'admission' in cat:
            badge_text = "🎓 ADMISSION NOTIFICATION 2026"
            badge_bg = "#d97706"
            accent_color = "#fcd34d"
            bg_top = "#78350f"
            bg_bot = "#18181b"
        else:
            badge_text = "🚨 NEW GOVT RECRUITMENT 2026"
            badge_bg = "#e11d48"
            accent_color = "#fda4af"
            bg_top = "#1e1b4b"
            bg_bot = "#0f172a"

        width, height = 1200, 675
        img = Image.new("RGB", (width, height), color=bg_top)
        draw = ImageDraw.Draw(img)

        # Subtle vertical gradient
        for y_step in range(150, height):
            ratio = (y_step - 150) / (height - 150)
            r = int(15 * ratio + 30 * (1 - ratio))
            g = int(23 * ratio + 27 * (1 - ratio))
            b = int(42 * ratio + 75 * (1 - ratio))
            draw.line([(0, y_step), (width, y_step)], fill=(r, g, b))

        # Top Accent Strip
        draw.rectangle([(0, 0), (width, 18)], fill=badge_bg)

        font_badge = get_font(26, bold=True)
        font_title = get_font(42, bold=True)
        font_meta = get_font(28, bold=True)
        font_footer = get_font(22, bold=False)

        # Badge Pill
        badge_w = len(badge_text) * 16 + 50
        draw.rounded_rectangle([(70, 50), (70 + badge_w, 115)], radius=16, fill=badge_bg)
        if font_badge:
            draw.text((95, 68), badge_text, font=font_badge, fill="#ffffff")
        else:
            draw.text((95, 75), badge_text, fill="#ffffff")

        # Clean wrapped Title
        wrapped = textwrap.wrap(title, width=38)
        y = 150
        for line in wrapped[:4]:
            if font_title:
                draw.text((70, y), line, font=font_title, fill="#ffffff")
            else:
                draw.text((70, y), line, fill="#ffffff")
            y += 58

        # Meta Details Card
        draw.rounded_rectangle([(70, 420), (width - 70, 550)], radius=20, fill="#1e293b", outline="#334155", width=2)
        if font_meta:
            draw.text((100, 445), f"Recruiter: {org[:52]}", font=font_meta, fill=accent_color)
            draw.text((100, 495), f"Vacancies / Status: {vac[:40]}  •  {status}", font=font_meta, fill="#e2e8f0")
        else:
            draw.text((100, 450), f"Recruiter: {org[:52]}", fill=accent_color)
            draw.text((100, 495), f"Vacancies: {vac}  |  Status: {status}", fill="#e2e8f0")

        # Footer with official website URL
        draw.rectangle([(0, height - 60), (width, height)], fill="#020617")
        if font_footer:
            draw.text((70, height - 44), "ROZGARONE.ONLINE  •  Bharat's Fastest Govt Jobs & Result Portal", font=font_footer, fill="#94a3b8")
        else:
            draw.text((70, height - 44), "ROZGARONE.ONLINE  •  Bharat's Fastest Govt Jobs & Result Portal", fill="#94a3b8")

        img.save(out_path, format="JPEG", quality=92)
        return True
    except Exception as e:
        print(f"[!] Pillow card generation fallback: {e}")
        return False


def get_category_fallback_photo(job):
    """
    Selects a distinct category-specific photo URL if custom card cannot be generated.
    """
    title_lower = (job.get("title") or "").lower()
    cat_lower = (job.get("category_id") or job.get("cat") or "").lower()
    status_lower = (job.get("status") or "").lower()

    if "railway" in title_lower or "rrb" in title_lower or "rrc" in title_lower:
        return f"{BASE_URL}/assets/logo-railway.png"
    elif "police" in title_lower or "constable" in title_lower:
        return f"{BASE_URL}/assets/logo-police.png"
    elif "ssc" in title_lower or "cgl" in title_lower or "chsl" in title_lower:
        return f"{BASE_URL}/assets/logo-ssc.png"
    elif "upsc" in title_lower or "ias" in title_lower or "nda" in title_lower:
        return f"{BASE_URL}/assets/logo-upsc.png"
    elif "bank" in title_lower or "ibps" in title_lower or "sbi" in title_lower:
        return f"{BASE_URL}/assets/logo-ibps.png"
    elif "result" in status_lower or "result" in cat_lower:
        return f"{BASE_URL}/assets/og-image.jpg"
    elif "admit" in status_lower or "admit" in cat_lower:
        return f"{BASE_URL}/assets/hero-illustration.png"
    else:
        return f"{BASE_URL}/assets/hero-banner-new.jpg"


def send_telegram_job(job):
    """
    Sends a formatted notification to Telegram with dynamic graphic card and inline buttons
    pointing directly to rozgarone.online.
    """
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("[!] Invalid Telegram Bot Token")
        return False

    job_id = job.get("slug") or job.get("id")
    if not job_id:
        return False

    title = clean_html(job.get("title") or "Government Recruitment 2026")
    org = clean_html(job.get("organization") or job.get("org") or "Government of India")
    vac = clean_html(job.get("total_vacancies") or job.get("vac") or "Check Notification")
    status = (job.get("status") or "Application Open").strip()
    post_date = clean_html(job.get("post_date") or job.get("date") or "2026")
    cat = (job.get("category_id") or job.get("cat") or "").lower()

    post_url = f"{BASE_URL}/posts/{job_id}.html"

    # Status & category-specific header badge & lines
    status_lower = status.lower()
    if 'result' in status_lower or 'result' in cat:
        badge = "🏆 <b>OFFICIAL RESULT DECLARED 2026</b>"
        detail_line = "📊 <b>Status:</b> Scorecard / Merit List Live"
        action_btn_text = "🏆 Check Result on RozgarOne ➔"
    elif 'admit' in status_lower or 'admit' in cat:
        badge = "🎫 <b>ADMIT CARD / HALL TICKET OUT</b>"
        detail_line = "📥 <b>Status:</b> Download Exam Hall Ticket"
        action_btn_text = "🎫 Download Admit Card on RozgarOne ➔"
    elif 'answer key' in status_lower or 'answer' in cat:
        badge = "🔑 <b>OFFICIAL ANSWER KEY RELEASED</b>"
        detail_line = "📝 <b>Status:</b> Answer Key & Objection Link Live"
        action_btn_text = "🔑 Check Answer Key on RozgarOne ➔"
    elif 'admission' in status_lower or 'admission' in cat:
        badge = "🎓 <b>ADMISSION NOTIFICATION 2026</b>"
        detail_line = f"👥 <b>Seats / Intake:</b> {vac}"
        action_btn_text = "🎓 View Admission Details on RozgarOne ➔"
    else:
        badge = "🚨 <b>NEW RECRUITMENT NOTIFICATION 2026</b>"
        detail_line = f"👥 <b>Total Vacancies:</b> {vac}\n⏰ <b>Notification Date:</b> {post_date}"
        action_btn_text = "📝 View Details & Apply Online ➔"

    # Message caption with direct RozgarOne website links
    caption = (
        f"{badge}\n\n"
        f"📌 <b>{title}</b>\n\n"
        f"🏢 <b>Board / Recruiter:</b> {org}\n"
        f"{detail_line}\n\n"
        f"👉 <b>Website Direct Link (RozgarOne):</b>\n"
        f"🔗 <a href=\"{post_url}\">{post_url}</a>\n\n"
        f"🌐 <b>Website Home (All Jobs & Results):</b>\n"
        f"🔗 <a href=\"{BASE_URL}\">{BASE_URL}</a>\n\n"
        f"⚡ <i>Sabse Tez & Verified Updates Sirf RozgarOne Par</i>\n"
        f"📢 Share with friends & Join @rozgarone"
    )

    inline_keyboard = {
        "inline_keyboard": [
            [
                {"text": action_btn_text, "url": post_url}
            ],
            [
                {"text": "⚡ Visit RozgarOne Website", "url": BASE_URL},
                {"text": "📢 Join Telegram Channel", "url": "https://t.me/rozgarone"}
            ]
        ]
    }

    # Generate unique card image
    card_path = os.path.join(BASE_DIR, f"temp_card_{job_id}.jpg")
    card_generated = generate_post_banner_card(job, card_path)

    # Attempt 1: Upload generated custom image card via requests
    if card_generated and os.path.exists(card_path):
        try:
            import requests
            with open(card_path, "rb") as f:
                files = {"photo": ("banner.jpg", f, "image/jpeg")}
                data = {
                    "chat_id": CHAT_ID,
                    "caption": caption,
                    "parse_mode": "HTML",
                    "reply_markup": json.dumps(inline_keyboard)
                }
                resp = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto", data=data, files=files, timeout=25)
                res = resp.json()
                if res.get("ok"):
                    msg_id = res.get("result", {}).get("message_id")
                    print(f"[OK] Broadcasted custom card to Telegram: {title[:45]}... (Msg #{msg_id})")
                    try:
                        os.remove(card_path)
                    except:
                        pass
                    return True
                else:
                    print(f"[!] Custom card sendPhoto returned error: {res}")
        except Exception as e:
            print(f"[!] Error uploading card file: {e}")
        finally:
            if os.path.exists(card_path):
                try:
                    os.remove(card_path)
                except:
                    pass

    # Attempt 2: Fallback to distinct category photo URL
    photo_url = get_category_fallback_photo(job)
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
                print(f"[OK] Broadcasted to Telegram with category photo: {title[:45]}... (Msg #{msg_id})")
                return True
    except Exception as e:
        print(f"[ERROR] Failed to send Telegram photo URL: {e}")

    # Attempt 3: Plain text message fallback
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
    CRITICAL: ONLY loads active live items from frontend/sarkari_order.js.
    Prioritizes the newest items at the top of:
    - Results
    - Admit Cards
    - Latest Jobs
    - Answer Keys
    STRICT: Does NOT pull from archived/historical lists, ensuring ONLY fresh active items
    are ever broadcasted.
    """
    master_map = {}
    master_index_path = os.path.join(BASE_DIR, "data", "master_index.json")
    if os.path.exists(master_index_path):
        try:
            with open(master_index_path, "r", encoding="utf-8") as f:
                for item in json.load(f):
                    sid = item.get("slug") or item.get("id")
                    if sid:
                        master_map[sid] = item
        except Exception as e:
            print(f"[-] Error loading master_index: {e}")

    # Fallback to frontend/data.js if master_index is missing
    if not master_map:
        data_js_path = os.path.join(BASE_DIR, "frontend", "data.js")
        if os.path.exists(data_js_path):
            try:
                with open(data_js_path, "r", encoding="utf-8") as f:
                    c = f.read()
                    start = c.find("[")
                    end = c.rfind("]") + 1
                    if start != -1 and end != -1:
                        for item in json.loads(c[start:end]):
                            sid = item.get("id") or item.get("slug")
                            if sid:
                                master_map[sid] = item
            except Exception as e:
                print(f"[-] Error loading data.js: {e}")

    # Read live column sequence from sarkari_order.js
    active_slugs_in_order = []
    order_js_path = os.path.join(BASE_DIR, "frontend", "sarkari_order.js")
    if os.path.exists(order_js_path):
        try:
            with open(order_js_path, "r", encoding="utf-8") as f:
                c = f.read()
                start = c.find("{")
                end = c.rfind("}") + 1
                if start != -1 and end != -1:
                    order_data = json.loads(c[start:end])
                    # Interleave top items from each category:
                    # 1st of Results, 1st of Admit Cards, 1st of Latest Jobs, 2nd, 3rd, etc.
                    max_depth = 15
                    for i in range(max_depth):
                        for cat in ["results", "admit_cards", "latest_jobs", "answer_keys"]:
                            cat_list = order_data.get(cat, [])
                            if i < len(cat_list):
                                s = cat_list[i]
                                if s and s not in active_slugs_in_order:
                                    active_slugs_in_order.append(s)
        except Exception as e:
            print(f"[-] Error loading sarkari_order.js: {e}")

    # Build ordered list of genuine live jobs
    valid_jobs = []
    for s in active_slugs_in_order:
        item = master_map.get(s)
        if not item:
            continue
        if item.get("is_expired") is True:
            continue
        valid_jobs.append(item)

    return valid_jobs


def post_next_batch(count=1):
    """
    Finds the next genuinely unposted live jobs and broadcasts them to Telegram.
    STRICT: If all live items are already posted, DOES NOT POST ANYTHING.
    """
    sync_git_pull()
    history = load_posted_history()
    live_jobs = load_candidate_jobs()

    if not live_jobs:
        print("[!] No live candidate jobs available right now.")
        return 0

    unposted = [j for j in live_jobs if (j.get("slug") or j.get("id")) not in history]
    print(f"[*] Found {len(unposted)} unposted live items out of {len(live_jobs)} top live notices.")

    # STRICT CHECK: If no new items, DO NOTHING!
    if not unposted:
        print("[OK] All current live notifications, admit cards, and results are already posted to Telegram.")
        print("[*] No random archive posting. Channel remains 100% clean. Skipping.")
        return 0

    posted_now = 0
    for job in unposted:
        jid = job.get("slug") or job.get("id")
        success = send_telegram_job(job)
        if success:
            history.add(jid)
            posted_now += 1
            time.sleep(3.0)
            if posted_now >= count:
                break

    if posted_now > 0:
        save_posted_history(history)
        print(f"[DONE] Successfully broadcasted {posted_now} new updates to Telegram. Total recorded in history: {len(history)}")

    return posted_now


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RozgarOne Telegram Auto-Poster")
    parser.add_argument("--batch", type=int, default=1, help="Number of new jobs to post (default: 1)")
    args = parser.parse_args()

    post_next_batch(count=args.batch)
