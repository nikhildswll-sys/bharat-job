"""
RozgarOne — Automated Telegram Channel Poster
Automatically broadcasts genuine NEW government job notifications, admit cards, and results,
as well as URGENT LAST DATE ALERTS (closing in 0-3 days) to the Telegram channel @rozgarone.

Key Principles:
1. ONLY POSTS LATEST & VERIFIED: Only picks live front-page items from frontend/sarkari_order.js.
2. NO ARCHIVE/OLD SPAM: Never digs into historical archives.
3. LAST DATE ALERT ENGINE: When a job has <= 3 days remaining, broadcasts an urgent closing alert.
4. SPACING POLICY: If multiple jobs are closing on the same day, spaces them out by 10 minutes (600s).
5. DIRECT WEBSITE & BOT LINKS: Every message provides 1-click links to rozgarone.online and @Rozgaronebot.
6. UNIQUE DYNAMIC CARDS: Generates a distinct branded card graphic for every single post.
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
BOT_USERNAME = "Rozgaronebot"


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
        subprocess.run("git pull --rebase origin main --quiet", cwd=BASE_DIR, shell=True, timeout=30)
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
    Creates an ultra-modern, executive-class 1200x675 graphic card tailored to the job's
    exact category or closing deadline status.
    Features frosted glassmorphism, official agency emblem badges,
    bento-grid key metrics, ambient lighting glows, and direct RozgarOne branding.
    """
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageFilter

        title = clean_html(job.get("title") or "Government Recruitment Notification 2026")
        org = clean_html(job.get("org") or job.get("organization") or "Government of India")
        vac = clean_html(job.get("vac") or job.get("total_vacancies") or "Official Notification")
        status = clean_html(job.get("status") or "Application Open")
        cat = (job.get("category_id") or job.get("cat") or "").lower()
        status_lower = status.lower()
        title_l = title.lower()

        is_closing = job.get("is_closing_alert", False)
        days_left = job.get("days_left", 0)
        last_date = clean_html(job.get("last_date", "Today"))

        assets_dir = os.path.join(BASE_DIR, "frontend", "assets")
        w, h = 1200, 675

        # 1. Base Background with cinematic blur
        bg_img_path = os.path.join(assets_dir, "parliament-hero.jpg")
        if not os.path.exists(bg_img_path):
            bg_img_path = os.path.join(assets_dir, "hero-banner.jpg")

        if os.path.exists(bg_img_path):
            bg = Image.open(bg_img_path).convert("RGBA").resize((w, h))
            bg = bg.filter(ImageFilter.GaussianBlur(radius=6))
        else:
            bg = Image.new("RGBA", (w, h), (15, 23, 42, 255))

        # 2. Dynamic Theme Styling based on Closing Alert or Category
        if is_closing:
            theme_glow = (225, 29, 72)
            if days_left == 0:
                badge_text = "LAST DATE TODAY !"
                badge_bg = (225, 29, 72)
                cta_text = "APPLY BEFORE MIDNIGHT >>"
            elif days_left == 1:
                badge_text = "LAST 24 HOURS LEFT !"
                badge_bg = (234, 88, 12)
                cta_text = "APPLY BEFORE CLOSING >>"
            else:
                badge_text = f"{days_left} DAYS LEFT TO APPLY !"
                badge_bg = (217, 119, 6)
                cta_text = "APPLY BEFORE LAST DATE >>"
            accent_color = (254, 202, 202)
        elif "result" in status_lower or "result" in cat or "result" in title_l:
            theme_glow = (168, 85, 247)
            badge_text = "EXAM RESULT DECLARED"
            badge_bg = (147, 51, 234)
            accent_color = (250, 204, 21)
            cta_text = "CHECK SCORECARD >>"
        elif "admit" in status_lower or "admit" in cat or "admit" in title_l:
            theme_glow = (16, 185, 129)
            badge_text = "ADMIT CARD / HALL TICKET"
            badge_bg = (5, 150, 105)
            accent_color = (52, 211, 153)
            cta_text = "DOWNLOAD ADMIT CARD >>"
        elif "answer" in status_lower or "answer" in cat or "answer" in title_l:
            theme_glow = (14, 165, 233)
            badge_text = "ANSWER KEY & OBJECTIONS"
            badge_bg = (2, 132, 199)
            accent_color = (125, 211, 252)
            cta_text = "VIEW ANSWER KEY >>"
        elif "admission" in status_lower or "admission" in cat:
            theme_glow = (245, 158, 11)
            badge_text = "ADMISSION NOTIFICATION 2026"
            badge_bg = (217, 119, 6)
            accent_color = (252, 211, 77)
            cta_text = "ADMISSION DETAILS >>"
        else:
            theme_glow = (239, 68, 68)
            badge_text = "NEW RECRUITMENT 2026"
            badge_bg = (225, 29, 72)
            accent_color = (253, 164, 175)
            cta_text = "CHECK & APPLY >>"

        # 3. Ambient Lighting & High-Contrast Scrim
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ov_draw = ImageDraw.Draw(overlay)
        ov_draw.ellipse([(w - 450, -100), (w + 200, 450)], fill=(theme_glow[0], theme_glow[1], theme_glow[2], 90))
        ov_draw.ellipse([(-100, -100), (450, 400)], fill=(37, 99, 235, 75))
        overlay = overlay.filter(ImageFilter.GaussianBlur(radius=70))
        bg = Image.alpha_composite(bg, overlay)

        scrim = Image.new("RGBA", (w, h), (11, 17, 32, 215))
        bg = Image.alpha_composite(bg, scrim)

        draw = ImageDraw.Draw(bg)

        # 4. Glassmorphic Outer Card Border
        draw.rounded_rectangle([(30, 25), (w - 30, h - 25)], radius=24, fill=(15, 23, 42, 140), outline=(255, 255, 255, 30), width=2)

        font_brand = get_font(22, bold=True)
        font_sub = get_font(12, bold=True)
        font_badge = get_font(15, bold=True)
        font_title = get_font(40, bold=True)
        font_label = get_font(13, bold=True)
        font_val = get_font(20, bold=True)
        font_btn = get_font(15, bold=True)
        font_cta = get_font(18, bold=False)

        # 5. Header Brand Logo + Verified Text
        logo_path = os.path.join(assets_dir, "logo-icon-512.png")
        if os.path.exists(logo_path):
            try:
                logo_img = Image.open(logo_path).convert("RGBA").resize((52, 52))
                bg.paste(logo_img, (60, 52), logo_img)
            except Exception:
                pass

        brand_text = "ROZGARONE"
        sub_text = "URGENT DEADLINE RECRUITMENT ALERT" if is_closing else "BHARAT GOVT JOBS & RESULTS PORTAL"
        sub_color = (248, 113, 113) if is_closing else (52, 211, 153)

        if font_brand:
            draw.text((124, 52), brand_text, font=font_brand, fill=(255, 255, 255))
        else:
            draw.text((124, 52), brand_text, fill=(255, 255, 255))

        if font_sub:
            draw.text((124, 82), sub_text, font=font_sub, fill=sub_color)
        else:
            draw.text((124, 82), sub_text, fill=sub_color)

        # 6. Category Pill Badge (Top Right)
        badge_w = len(badge_text) * 11 + 65
        badge_x = w - 60 - badge_w
        draw.rounded_rectangle([(badge_x, 52), (badge_x + badge_w, 98)], radius=12, fill=badge_bg)
        draw.ellipse([(badge_x + 18, 70), (badge_x + 28, 80)], fill=(255, 255, 255))
        if font_badge:
            draw.text((badge_x + 36, 65), badge_text, font=font_badge, fill=(255, 255, 255))
        else:
            draw.text((badge_x + 36, 65), badge_text, fill=(255, 255, 255))

        draw.line([(60, 120), (w - 60, 120)], fill=(255, 255, 255, 25), width=1)

        # 7. Official Department / Board Logo Emblem
        agency_logo = None
        if "railway" in title_l or "rrb" in title_l or "rrc" in title_l:
            agency_logo = "logo-railway.png"
        elif "ssc" in title_l or "cgl" in title_l or "chsl" in title_l or "cpo" in title_l:
            agency_logo = "logo-ssc.png"
        elif "police" in title_l or "constable" in title_l or "si" in title_l:
            agency_logo = "logo-police.png"
        elif "upsc" in title_l or "ias" in title_l or "nda" in title_l:
            agency_logo = "logo-upsc.png"
        elif "ibps" in title_l or "bank" in title_l or "sbi" in title_l:
            agency_logo = "logo-ibps.png"

        if agency_logo:
            al_path = os.path.join(assets_dir, agency_logo)
            if os.path.exists(al_path):
                try:
                    al_raw = Image.open(al_path).convert("RGBA")
                    plate_size = 140
                    plate = Image.new("RGBA", (plate_size, plate_size), (0, 0, 0, 0))
                    p_draw = ImageDraw.Draw(plate)
                    p_draw.ellipse([(0, 0), (plate_size, plate_size)], fill=(255, 255, 255, 250), outline=(255, 255, 255, 255), width=3)
                    logo_fit = 110
                    al_scaled = al_raw.resize((logo_fit, logo_fit))
                    offset = (plate_size - logo_fit) // 2
                    plate.paste(al_scaled, (offset, offset), al_scaled)
                    circle_mask = Image.new("L", (plate_size, plate_size), 0)
                    cm_draw = ImageDraw.Draw(circle_mask)
                    cm_draw.ellipse([(0, 0), (plate_size, plate_size)], fill=255)
                    plate.putalpha(circle_mask)

                    px, py = w - 210, 160
                    draw.ellipse([(px - 4, py - 2), (px + plate_size + 4, py + plate_size + 6)], fill=(0, 0, 0, 140))
                    bg.paste(plate, (px, py), plate)
                except Exception:
                    agency_logo = None

        # 8. Post Title
        wrap_w = 34 if agency_logo else 42
        wrapped = textwrap.wrap(title, width=wrap_w)
        ty = 155
        for line in wrapped[:3]:
            if font_title:
                draw.text((63, ty + 2), line, font=font_title, fill=(0, 0, 0, 200))
                draw.text((60, ty), line, font=font_title, fill=(255, 255, 255))
            else:
                draw.text((60, ty), line, fill=(255, 255, 255))
            ty += 54

        # 9. Bento Grid: 3 Metric Cards
        cards_y = 365
        gap = 18
        card_w = (w - 120 - (gap * 2)) // 3
        card_h = 135

        if is_closing:
            dl_text = "TODAY (Closing)" if days_left == 0 else (f"{last_date[:17]}")
            items = [
                ("ORGANIZATION", org[:45], (59, 130, 246)),
                ("TOTAL VACANCIES", vac[:35], (245, 158, 11)),
                ("DEADLINE / STATUS", dl_text, (225, 29, 72))
            ]
        else:
            items = [
                ("ORGANIZATION", org[:45], badge_bg),
                ("TOTAL VACANCIES", vac[:35], (245, 158, 11)),
                ("CURRENT STATUS", status[:35], (16, 185, 129))
            ]

        for i, (lbl, val, col) in enumerate(items):
            cx = 60 + i * (card_w + gap)
            draw.rounded_rectangle([(cx, cards_y), (cx + card_w, cards_y + card_h)], radius=16, fill=(19, 27, 46, 230), outline=(255, 255, 255, 25), width=1)
            draw.rounded_rectangle([(cx + 14, cards_y + 14), (cx + 50, cards_y + 18)], radius=2, fill=col)
            if font_label:
                draw.text((cx + 14, cards_y + 26), lbl, font=font_label, fill=(148, 163, 184))
            else:
                draw.text((cx + 14, cards_y + 26), lbl, fill=(148, 163, 184))

            v_lines = textwrap.wrap(str(val), width=19)
            vy = cards_y + 54
            for vl in v_lines[:2]:
                val_fill = (254, 202, 202) if (is_closing and ("TODAY" in vl or "Closing" in vl)) else (255, 255, 255)
                if font_val:
                    draw.text((cx + 14, vy), vl, font=font_val, fill=val_fill)
                else:
                    draw.text((cx + 14, vy), vl, fill=val_fill)
                vy += 28

        # 10. Bottom Action Strip
        bar_y = 525
        draw.rounded_rectangle([(60, bar_y), (w - 60, bar_y + 78)], radius=16, fill=(13, 20, 36, 245), outline=(255, 255, 255, 35), width=1)

        if font_cta:
            draw.text((85, bar_y + 26), "Direct Portal Link:", font=font_cta, fill=(148, 163, 184))
        else:
            draw.text((85, bar_y + 26), "Direct Portal Link:", fill=(148, 163, 184))

        font_link = get_font(20, bold=True)
        if font_link:
            draw.text((250, bar_y + 24), "https://rozgarone.online", font=font_link, fill=(96, 165, 250))
        else:
            draw.text((250, bar_y + 24), "https://rozgarone.online", fill=(96, 165, 250))

        btn_w = 280
        btn_h = 52
        bx = w - 60 - btn_w - 14
        by = bar_y + 13
        btn_bg = (225, 29, 72) if is_closing else (37, 99, 235)
        draw.rounded_rectangle([(bx, by), (bx + btn_w, by + btn_h)], radius=12, fill=btn_bg)
        if font_btn:
            draw.text((bx + 20, by + 16), cta_text, font=font_btn, fill=(255, 255, 255))
        else:
            draw.text((bx + 20, by + 16), cta_text, fill=(255, 255, 255))

        bg.convert("RGB").save(out_path, format="JPEG", quality=94)
        return True
    except Exception as e:
        print(f"[!] Pillow card generation fallback: {e}")
        return False


def get_category_fallback_photo(job):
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
    pointing directly to rozgarone.online and @Rozgaronebot.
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

    is_closing = job.get("is_closing_alert", False)
    days_left = job.get("days_left", 0)
    last_date = clean_html(job.get("last_date", "Today"))

    post_url = f"{BASE_URL}/posts/{job_id}.html"

    # Status & category-specific header badge & lines
    status_lower = status.lower()

    if is_closing:
        if days_left == 0:
            badge = "🚨 <b>LAST DATE TODAY &bull; CLOSING IN A FEW HOURS!</b> ⚠️"
            urgent_advisory = (
                "⚠️ <b>URGENT REMINDER:</b>\n"
                "Aaj online application form submit karne ki <b>aakhiri taarikh</b> hai! Server down, heavy rush aur payment failure se bachne ke liye form turant final submit karein."
            )
            action_btn_text = "🚨 Apply Before Midnight (RozgarOne) ➔"
        elif days_left == 1:
            badge = "⏳ <b>LAST 24 HOURS &bull; CLOSING TOMORROW!</b> ⚠️"
            urgent_advisory = (
                "⚠️ <b>FINAL REMINDER:</b>\n"
                "Kal application portal band ho jayega. Form aur fee payment complete karne ke liye sirf 1 din bacha hai."
            )
            action_btn_text = "⏳ Apply Now Before Deadline ➔"
        else:
            badge = f"⚠️ <b>LAST DATE ALERT &bull; ONLY {days_left} DAYS LEFT!</b> ⏳"
            urgent_advisory = (
                f"⚠️ <b>DEADLINE REMINDER:</b>\n"
                f"Online application window agle <b>{days_left} din</b> me band ho jayegi. Aakhiri taarikh se pehle form submit kar lein."
            )
            action_btn_text = f"📝 Apply Online ({days_left} Days Left) ➔"

        detail_line = (
            f"👥 <b>Total Vacancies:</b> {vac}\n"
            f"⏰ <b>Last Date to Apply:</b> <b><u>{last_date}</u></b>\n\n"
            f"{urgent_advisory}"
        )
    elif 'result' in status_lower or 'result' in cat:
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

    # Message caption with direct RozgarOne website & Telegram Bot links
    caption = (
        f"{badge}\n\n"
        f"📌 <b>{title}</b>\n\n"
        f"🏢 <b>Board / Recruiter:</b> {org}\n"
        f"{detail_line}\n\n"
        f"👉 <b>Direct Details & Apply Link:</b>\n"
        f"🔗 <a href=\"{post_url}\">{post_url}</a>\n\n"
        f"🤖 <b>Instant Job Search Bot:</b> @{BOT_USERNAME}\n"
        f"🌐 <b>Website Home:</b> <a href=\"{BASE_URL}\">{BASE_URL}</a>\n\n"
        f"⚡ <i>Sabse Tez & Verified Updates Sirf RozgarOne Par</i>\n"
        f"📢 Share with friends & Join @rozgarone"
    )

    inline_keyboard = {
        "inline_keyboard": [
            [
                {"text": action_btn_text, "url": post_url}
            ],
            [
                {"text": "🤖 Direct Search Bot", "url": f"https://t.me/{BOT_USERNAME}"},
                {"text": "⚡ Visit RozgarOne", "url": BASE_URL}
            ],
            [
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

    # Attempt 2: Fallback to category photo URL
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
            if res.get("ok"):
                return True
    except Exception as e:
        print(f"[ERROR] All Telegram broadcast attempts failed: {e}")

    return False


def load_candidate_jobs():
    """
    Loads all genuine, verified jobs currently featured on the live site.
    """
    master_map = {}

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

    # Read sequence from sarkari_order.js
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
                    # STRICT RULE: ONLY top 6 genuine fresh live notices of the 4 primary categories.
                    # NEVER dig deeper into old archives or backlogs!
                    MAX_FRESH_DEPTH = 6
                    ALLOWED_PRIMARY_CATS = ["results", "admit_cards", "latest_jobs", "answer_keys"]
                    for i in range(MAX_FRESH_DEPTH):
                        for cat in ALLOWED_PRIMARY_CATS:
                            cat_list = order_data.get(cat, [])
                            if i < len(cat_list):
                                s = cat_list[i]
                                if s and s not in active_slugs_in_order:
                                    active_slugs_in_order.append(s)
        except Exception as e:
            print(f"[-] Error loading sarkari_order.js: {e}")

    valid_jobs = []
    for s in active_slugs_in_order:
        item = master_map.get(s)
        if not item:
            item = {"id": s, "slug": s, "title": s.replace("-", " ").title(), "status": "Application Open"}
        if item.get("is_expired") is True:
            continue
        valid_jobs.append(item)

    return valid_jobs


def get_closing_soon_jobs(max_days=3):
    """
    Scans live candidate jobs and extracts their official Apply Online Last Date.
    Returns list of jobs closing within max_days (0 to 3 days), sorted by urgency (0 days first).
    """
    live_jobs = load_candidate_jobs()
    posts_dir = os.path.join(BASE_DIR, "frontend", "posts")
    today = datetime.now().date()
    months = {
        'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6,
        'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12,
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
    }

    closing_candidates = []

    for job in live_jobs:
        jid = job.get("slug") or job.get("id")
        if not jid:
            continue

        post_path = os.path.join(posts_dir, f"{jid}.html")
        raw_ld = ""
        if os.path.exists(post_path):
            with open(post_path, "r", encoding="utf-8", errors="ignore") as fp:
                html = fp.read()
            m = re.search(r'Apply Online Last Date</span>\s*<span[^>]*>([^<]+)</span>', html, re.I)
            if not m:
                m = re.search(r'Last Date[^<]*</span>\s*<span[^>]*>([^<]+)</span>', html, re.I)
            if m:
                raw_ld = m.group(1).strip()

        if not raw_ld:
            continue

        date_obj = None
        d_m = re.search(r'(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', raw_ld)
        if d_m:
            day = int(d_m.group(1))
            m_str = d_m.group(2).lower()
            year = int(d_m.group(3))
            if m_str in months:
                try:
                    date_obj = datetime(year, months[m_str], day).date()
                except:
                    pass
        else:
            d_m2 = re.search(r'(\d{1,2})[\/\.-](\d{1,2})[\/\.-](\d{4})', raw_ld)
            if d_m2:
                try:
                    date_obj = datetime(int(d_m2.group(3)), int(d_m2.group(2)), int(d_m2.group(1))).date()
                except:
                    pass

        if date_obj:
            diff = (date_obj - today).days
            if 0 <= diff <= max_days:
                job_copy = dict(job)
                job_copy["is_closing_alert"] = True
                job_copy["days_left"] = diff
                job_copy["last_date"] = raw_ld
                job_copy["closing_date_str"] = date_obj.strftime("%Y-%m-%d")
                closing_candidates.append(job_copy)

    closing_candidates.sort(key=lambda x: x["days_left"])
    return closing_candidates


def post_closing_alerts(max_items=5, gap_seconds=600):
    """
    Broadcasts closing alerts for jobs with <= 3 days remaining.
    If multiple jobs are closing, spaces them out by gap_seconds (default 10 minutes / 600s).
    Tracks history per day so the same alert isn't repeated on the same day.
    """
    sync_git_pull()
    history = load_posted_history()
    closing_jobs = get_closing_soon_jobs(max_days=3)

    if not closing_jobs:
        print("[*] No active jobs closing within the next 3 days.")
        return 0

    today_str = datetime.now().strftime("%Y-%m-%d")
    unposted_closing = []
    for cj in closing_jobs:
        jid = cj.get("slug") or cj.get("id")
        alert_key = f"closing_{jid}_{today_str}_{cj['days_left']}d"
        if alert_key not in history:
            unposted_closing.append((alert_key, cj))

    if not unposted_closing:
        print(f"[OK] All closing alerts for today ({today_str}) have already been broadcasted.")
        return 0

    print(f"[*] Found {len(unposted_closing)} closing alerts to send.")
    posted_count = 0

    for idx, (alert_key, cj) in enumerate(unposted_closing):
        if posted_count >= max_items:
            break

        jid = cj.get("slug") or cj.get("id")
        print(f"[*] [{posted_count + 1}/{min(len(unposted_closing), max_items)}] Broadcasting closing alert for: {cj.get('title')} ({cj['days_left']} days left)")

        success = send_telegram_job(cj)
        if success:
            history.add(alert_key)
            save_posted_history(history)
            posted_count += 1

            # If there are more jobs to post, sleep 10 minutes (600s) between posts as requested!
            if posted_count < min(len(unposted_closing), max_items) and (idx + 1) < len(unposted_closing):
                print(f"[*] Spacing policy active: Waiting {gap_seconds // 60} minutes ({gap_seconds}s) before sending next alert...")
                time.sleep(gap_seconds)

    print(f"[DONE] Successfully broadcasted {posted_count} closing alerts.")
    return posted_count


def post_next_batch(count=1, category=None):
    """
    Finds the next genuinely unposted live jobs and broadcasts them to Telegram.
    If category is specified, only picks unposted jobs from that category.
    """
    sync_git_pull()
    history = load_posted_history()
    live_jobs = load_candidate_jobs()

    if category:
        target_cat = category.lower().replace("-", "_")
        filtered = []
        for j in live_jobs:
            c = (j.get("cat") or j.get("category_id") or "").lower()
            t = (j.get("title") or "").lower()
            s = (j.get("status") or "").lower()
            if target_cat in c:
                filtered.append(j)
            elif target_cat in ("answer_keys", "answer_key") and ("answer key" in t or "answer key" in s):
                filtered.append(j)
            elif target_cat in ("results", "result") and ("result" in t or "result" in s):
                filtered.append(j)
            elif target_cat in ("admit_cards", "admit_card") and ("admit" in t or "admit" in s):
                filtered.append(j)
            elif target_cat in ("latest_jobs", "jobs") and ("recruitment" in t or "online form" in t or "open" in s):
                filtered.append(j)
        live_jobs = filtered

    if not live_jobs:
        print(f"[!] No live candidate jobs available for category: {category or 'all'}")
        return 0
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

    if not unposted:
        print("[OK] All current live notifications, admit cards, and results are already posted to Telegram.")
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
    parser.add_argument("--category", type=str, default=None, help="Filter by category (answer_keys, results, admit_cards, latest_jobs)")
    parser.add_argument("--closing-alert", action="store_true", help="Broadcast jobs closing within 3 days (spaced 10m apart)")
    parser.add_argument("--post-closing-now", action="store_true", help="Immediately post 1 job closing today/soon for verification")
    parser.add_argument("--gap-minutes", type=int, default=10, help="Minutes to wait between multiple closing alerts (default: 10)")
    parser.add_argument("--loop", type=int, default=0, help="Loop interval in minutes (0 = run once)")
    args = parser.parse_args()

    if args.post_closing_now:
        closing_jobs = get_closing_soon_jobs(max_days=3)
        if not closing_jobs:
            print("[!] No jobs found closing within 3 days.")
        else:
            top_closing = closing_jobs[0]
            print(f"[*] Force posting top closing job now: {top_closing.get('title')} (Days left: {top_closing['days_left']})")
            success = send_telegram_job(top_closing)
            if success:
                today_str = datetime.now().strftime("%Y-%m-%d")
                jid = top_closing.get("slug") or top_closing.get("id")
                history = load_posted_history()
                history.add(f"closing_{jid}_{today_str}_{top_closing['days_left']}d")
                save_posted_history(history)
                print("[OK] Immediate closing alert broadcasted successfully!")
        sys.exit(0)

    if args.closing_alert:
        post_closing_alerts(max_items=args.batch, gap_seconds=args.gap_minutes * 60)
        sys.exit(0)

    if args.loop > 0:
        print(f"[*] Starting Telegram auto-poster daemon (every {args.loop} minutes)...")
        while True:
            try:
                # 1. First check and send closing alerts (if any due today)
                post_closing_alerts(max_items=1, gap_seconds=args.gap_minutes * 60)
                # 2. Then check and send new live jobs
                post_next_batch(count=args.batch, category=args.category)
            except Exception as e:
                print(f"[!] Error in poster cycle: {e}")
            print(f"[*] Sleeping for {args.loop} minutes...")
            time.sleep(args.loop * 60)
    else:
        post_next_batch(count=args.batch, category=args.category)
