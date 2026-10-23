"""
RozgarOne — Automated Telegram Channel Poster
Automatically broadcasts genuine NEW government job notifications, admit cards, and results
to the Telegram channel @rozgarone.

Key Principles:
1. ONLY POSTS LATEST: Only picks live front-page items from frontend/home_data.js.
2. NO ARCHIVE/RANDOM SPAM: If all live items are already posted, DOES NOT POST ANYTHING.
3. UNIQUE DYNAMIC CARDS: Generates a distinct branded card graphic for every single post.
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
        subprocess.run('git commit -m "Auto: Update Telegram posted history [skip ci]"', cwd=BASE_DIR, shell=True, timeout=20)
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
        status_lower = status.lower()

        # Category styling
        if 'result' in status_lower:
            badge_text = "🏆 EXAM RESULT DECLARED"
            badge_bg = "#9333ea"
            accent_color = "#fde047"
            bg_top = "#3b0764"
            bg_bot = "#0f172a"
        elif 'admit' in status_lower:
            badge_text = "🎫 ADMIT CARD / HALL TICKET OUT"
            badge_bg = "#059669"
            accent_color = "#6ee7b7"
            bg_top = "#064e3b"
            bg_bot = "#022c22"
        elif 'answer' in status_lower:
            badge_text = "🔑 ANSWER KEY & OBJECTIONS LIVE"
            badge_bg = "#0284c7"
            accent_color = "#7dd3fc"
            bg_top = "#083344"
            bg_bot = "#0f172a"
        elif 'admission' in status_lower:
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
            # Blend towards bg_bot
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

        # Footer
        draw.rectangle([(0, height - 60), (width, height)], fill="#020617")
        if font_footer:
            draw.text((70, height - 44), "ROZGARONE.WEB.APP  •  Bharat's Fastest Govt Jobs & Result Portal", font=font_footer, fill="#94a3b8")
        else:
            draw.text((70, height - 44), "ROZGARONE.WEB.APP  •  Bharat's Fastest Govt Jobs & Result Portal", fill="#94a3b8")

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
    org_lower = (job.get("org") or job.get("organization") or "").lower()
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
    elif "result" in status_lower:
        return f"{BASE_URL}/assets/og-image.jpg"
    elif "admit" in status_lower:
        return f"{BASE_URL}/assets/hero-illustration.png"
    else:
        return f"{BASE_URL}/assets/hero-banner-new.jpg"


def send_telegram_job(job):
    """
    Sends a formatted notification to Telegram with dynamic graphic card and inline buttons.
    """
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("[!] Invalid Telegram Bot Token")
        return False

    job_id = job.get("id") or job.get("slug")
    if not job_id:
        return False

    title = clean_html(job.get("title") or "Government Recruitment 2026")
    org = clean_html(job.get("org") or job.get("organization") or "Government of India")
    vac = clean_html(job.get("vac") or job.get("total_vacancies") or "Check Details")
    status = (job.get("status") or "Application Open").strip()
    post_date = clean_html(job.get("date") or job.get("post_date") or "2026")

    post_url = f"{BASE_URL}/posts/{job_id}.html"

    # Status-specific header badge & line
    status_lower = status.lower()
    if 'result' in status_lower:
        badge = "🏆 <b>EXAM RESULT DECLARED</b>"
        detail_line = "📊 <b>Status:</b> Scorecard / Merit List Declared"
    elif 'admit' in status_lower:
        badge = "🎫 <b>ADMIT CARD / HALL TICKET OUT</b>"
        detail_line = "📥 <b>Status:</b> Download Exam Hall Ticket"
    elif 'answer key' in status_lower:
        badge = "🔑 <b>OFFICIAL ANSWER KEY RELEASED</b>"
        detail_line = "📝 <b>Status:</b> Answer Key &amp; Objection Link Live"
    elif 'admission' in status_lower:
        badge = "🎓 <b>ADMISSION NOTIFICATION 2026</b>"
        detail_line = f"👥 <b>Seats / Intake:</b> {vac}"
    else:
        badge = "🚨 <b>NEW GOVT RECRUITMENT 2026</b>"
        detail_line = f"👥 <b>Total Vacancies:</b> {vac}\n⏰ <b>Date:</b> {post_date}"

    caption = (
        f"{badge}\n\n"
        f"📌 <b>{title}</b>\n\n"
        f"🏢 <b>Recruiter:</b> {org}\n"
        f"{detail_line}\n\n"
        f"👉 <b>Check Notification & Direct Apply Link:</b>\n"
        f"🔗 {post_url}\n\n"
        f"⚡ <i>Fastest verified updates by RozgarOne</i>\n"
        f"📢 Join @rozgarone for fastest alerts"
    )

    inline_keyboard = {
        "inline_keyboard": [
            [
                {"text": "🌐 Check Full Notification & Apply Online", "url": post_url}
            ],
            [
                {"text": "📢 Join Telegram Channel", "url": "https://t.me/rozgarone"},
                {"text": "⚡ View All Latest Jobs", "url": BASE_URL}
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
    CRITICAL: ONLY loads genuine live homepage items from frontend/home_data.js.
    Does NOT dig into the 1500+ archived jobs, preventing random outdated spam.
    """
    jobs = []
    home_data_path = os.path.join(BASE_DIR, "frontend", "home_data.js")

    if os.path.exists(home_data_path):
        try:
            with open(home_data_path, "r", encoding="utf-8") as f:
                content = f.read()
                start = content.find("[")
                end = content.rfind("]") + 1
                if start != -1 and end != -1:
                    raw = content[start:end]
                    jobs = json.loads(raw)
        except Exception as e:
            print(f"[-] Error loading home_data.js: {e}")

    # Fallback to master index top 20 ONLY if home_data is missing
    if not jobs:
        master_index_path = os.path.join(BASE_DIR, "data", "master_index.json")
        if os.path.exists(master_index_path):
            try:
                with open(master_index_path, "r", encoding="utf-8") as f:
                    all_m = json.load(f)
                    jobs = all_m[:25]
            except Exception as e:
                print(f"[-] Error loading master_index: {e}")

    # Filter out expired or invalid items
    valid_jobs = []
    for j in jobs:
        if j.get("is_expired") is True:
            continue
        if not j.get("title") or not (j.get("id") or j.get("slug")):
            continue
        valid_jobs.append(j)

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

    unposted = [j for j in live_jobs if (j.get("id") or j.get("slug")) not in history]
    print(f"[*] Found {len(unposted)} unposted live items out of {len(live_jobs)} live homepage notices.")

    # STRICT CHECK: If no new items, DO NOTHING!
    if not unposted:
        print("[OK] All current live notifications, admit cards, and results are already posted to Telegram.")
        print("[*] No random archive posting. Channel remains 100% clean. Skipping.")
        return 0

    posted_now = 0
    for job in unposted:
        jid = job.get("id") or job.get("slug")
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
