import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WIDTH = 1080
HEIGHT = 1920

FONT_HERO = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 76)
FONT_HEADING = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 56)
FONT_BADGE = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 40)
FONT_BODY = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 44)
FONT_SUB = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 38)

def draw_pill(draw, box, fill, outline=None, width=3, radius=30):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=fill, outline=outline, width=width)

def draw_centered_text(draw, y, text, font, fill=(255, 255, 255)):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    x = (WIDTH - tw) // 2
    draw.text((x, y), text, font=font, fill=fill)
    return y + (bbox[3] - bbox[1])

def create_scene_frame(bg_shot_path, scene_type):
    # 1. Load real website screenshot
    bg = Image.open(bg_shot_path).convert('RGBA')
    # Resize to width 1080 keeping aspect ratio
    aspect = bg.height / bg.width
    new_h = int(WIDTH * aspect)
    bg_resized = bg.resize((WIDTH, new_h), Image.Resampling.LANCZOS)

    # Canvas
    canvas = Image.new('RGBA', (WIDTH, HEIGHT), (10, 15, 30, 255))
    # Paste real website screenshot in middle/top
    canvas.paste(bg_resized, (0, 180))

    # 2. Add subtle dark glassmorphism vignette/gradient over background
    overlay = Image.new('RGBA', (WIDTH, HEIGHT), (0, 0, 0, 0))
    d_over = ImageDraw.Draw(overlay)

    # Top gradient
    for y in range(0, 480):
        alpha = int(240 * (1 - y / 480))
        d_over.rectangle([(0, y), (WIDTH, y + 1)], fill=(5, 10, 20, max(alpha, 160)))

    # Bottom gradient
    for y in range(HEIGHT - 650, HEIGHT):
        p = (y - (HEIGHT - 650)) / 650
        alpha = int(245 * p)
        d_over.rectangle([(0, y), (WIDTH, y + 1)], fill=(5, 10, 20, max(alpha, 180)))

    # Dim the middle slightly so real site is clearly visible yet text pops
    d_over.rectangle([(0, 480), (WIDTH, HEIGHT - 650)], fill=(5, 10, 20, 60))

    canvas = Image.alpha_composite(canvas, overlay)
    draw = ImageDraw.Draw(canvas)

    # Top Persistent RozgarOne Header Badge
    draw_pill(draw, (WIDTH // 2 - 270, 50, WIDTH // 2 + 270, 130), fill=(15, 23, 42, 230), outline=(59, 130, 246), width=3, radius=40)
    draw_centered_text(draw, 65, "RozgarOne.online 🇮🇳", FONT_BADGE, fill=(255, 255, 255))

    # Watermark tag
    draw_pill(draw, (WIDTH - 180, 55, WIDTH - 50, 115), fill=(220, 38, 38, 240), radius=20)
    draw.text((WIDTH - 165, 70), "AD • HD", font=FONT_BADGE, fill=(255, 255, 255))

    if scene_type == 1:
        # SCENE 1: The Problem (Real site in bg + Alert hook)
        draw_pill(draw, (WIDTH // 2 - 270, 170, WIDTH // 2 + 270, 250), fill=(239, 68, 68, 240), radius=25)
        draw_centered_text(draw, 185, "⚠️ SARKARI EXAM ALERT", FONT_BADGE, fill=(255, 255, 255))

        draw_centered_text(draw, 280, "SERVER CRASH? FALTU ADS? ❌", FONT_HERO, fill=(248, 113, 113))
        draw_centered_text(draw, 380, "Purani Sarkari Websites Se Pareshan?", FONT_BODY, fill=(255, 255, 255))

        # Bottom Card
        draw_pill(draw, (80, HEIGHT - 520, WIDTH - 80, HEIGHT - 180), fill=(15, 23, 42, 230), outline=(239, 68, 68), width=3, radius=35)
        draw_centered_text(draw, HEIGHT - 480, "❌ 504 Gateway Error Band!", FONT_HEADING, fill=(239, 68, 68))
        draw_centered_text(draw, HEIGHT - 390, "Ab Result & Admit Card aayega 1-Click me!", FONT_BODY, fill=(255, 255, 255))
        draw_centered_text(draw, HEIGHT - 310, "Bina kisi fake link ya popup ads ke 🚀", FONT_SUB, fill=(147, 197, 253))

    elif scene_type == 2:
        # SCENE 2: The Solution (Real site home & search bar)
        draw_pill(draw, (WIDTH // 2 - 270, 170, WIDTH // 2 + 270, 250), fill=(37, 99, 235, 240), radius=25)
        draw_centered_text(draw, 185, "🚀 NAYA REVOLUTION", FONT_BADGE, fill=(255, 255, 255))

        draw_centered_text(draw, 280, "ROZGARONE.ONLINE", FONT_HERO, fill=(96, 165, 250))
        draw_centered_text(draw, 380, "Bharat Ka Sabse Fast Sarkari Portal 🇮🇳", FONT_BODY, fill=(255, 255, 255))

        # Bottom Card highlighting features on real site
        draw_pill(draw, (80, HEIGHT - 520, WIDTH - 80, HEIGHT - 180), fill=(15, 30, 65, 230), outline=(59, 130, 246), width=3, radius=35)
        draw_centered_text(draw, HEIGHT - 480, "⚡ 100% Genuine Direct Links", FONT_HEADING, fill=(147, 197, 253))
        draw_centered_text(draw, HEIGHT - 390, "✅ Railway • SSC • UPSC • State Police", FONT_BODY, fill=(255, 255, 255))
        draw_centered_text(draw, HEIGHT - 310, "✅ Zero Server Lag • Ultra Fast Loading", FONT_SUB, fill=(52, 211, 153))

    elif scene_type == 3:
        # SCENE 3: Real Voice Search & Gemini AI Assistant
        draw_pill(draw, (WIDTH // 2 - 290, 170, WIDTH // 2 + 290, 250), fill=(16, 185, 129, 240), radius=25)
        draw_centered_text(draw, 185, "🎙️ 1ST TIME IN SARKARI PORTAL", FONT_BADGE, fill=(255, 255, 255))

        draw_centered_text(draw, 280, "BOL KAR SEARCH KARO! 🎙️", FONT_HERO, fill=(52, 211, 153))
        draw_centered_text(draw, 380, "Voice Search + RozgarOne AI Assistant", FONT_BODY, fill=(255, 255, 255))

        # Bottom Card highlighting AI Chat in background
        draw_pill(draw, (80, HEIGHT - 520, WIDTH - 80, HEIGHT - 180), fill=(10, 40, 45, 235), outline=(16, 185, 129), width=3, radius=35)
        draw_centered_text(draw, HEIGHT - 480, "🤖 RozgarOne Gemini AI", FONT_HEADING, fill=(110, 231, 183))
        draw_centered_text(draw, HEIGHT - 390, "Eligibility, Age Limit ya Syllabus Poocho!", FONT_BODY, fill=(255, 255, 255))
        draw_centered_text(draw, HEIGHT - 310, "🔊 Aawaz Sunein (Google Studio Natural Hindi Voice)", FONT_SUB, fill=(250, 204, 21))

    elif scene_type == 4:
        # SCENE 4: Real PrepZone Video Classes & Mock Tests
        draw_pill(draw, (WIDTH // 2 - 270, 170, WIDTH // 2 + 270, 250), fill=(168, 85, 247, 240), radius=25)
        draw_centered_text(draw, 185, "🎯 COMPLETE STUDY HUB", FONT_BADGE, fill=(255, 255, 255))

        draw_centered_text(draw, 280, "FREE CBT MOCK TESTS 🎯", FONT_HERO, fill=(192, 132, 252))
        draw_centered_text(draw, 380, "Daily YouTube Marathon Classes & Tools", FONT_BODY, fill=(255, 255, 255))

        # Bottom Card highlighting PrepZone in background
        draw_pill(draw, (80, HEIGHT - 520, WIDTH - 80, HEIGHT - 180), fill=(30, 20, 50, 235), outline=(168, 85, 247), width=3, radius=35)
        draw_centered_text(draw, HEIGHT - 480, "📚 RozgarOne PrepZone", FONT_HEADING, fill=(216, 180, 254))
        draw_centered_text(draw, HEIGHT - 390, "Top Teachers Ki Daily Classes • 100% Free", FONT_BODY, fill=(255, 255, 255))
        draw_centered_text(draw, HEIGHT - 310, "🛠️ 16 Free Student Tools (Photo/Sign Resizer)", FONT_SUB, fill=(52, 211, 153))

    elif scene_type == 5:
        # SCENE 5: Call To Action
        draw_pill(draw, (WIDTH // 2 - 250, 170, WIDTH // 2 + 250, 250), fill=(234, 88, 12, 240), radius=25)
        draw_centered_text(draw, 185, "🔥 ABHI VISIT KAREIN", FONT_BADGE, fill=(255, 255, 255))

        draw_centered_text(draw, 280, "AAPKI KAMIYABI KA PARTNER", FONT_HERO, fill=(251, 191, 36))
        draw_centered_text(draw, 380, "Sarkari Job Ki Har Update Sabse Pehle!", FONT_BODY, fill=(255, 255, 255))

        # Big Action Buttons
        draw_pill(draw, (80, HEIGHT - 540, WIDTH - 80, HEIGHT - 380), fill=(37, 99, 235), outline=(96, 165, 250), width=4, radius=35)
        draw_centered_text(draw, HEIGHT - 480, "🌐 rozgarone.online →", FONT_HERO, fill=(255, 255, 255))

        draw_pill(draw, (80, HEIGHT - 340, WIDTH - 80, HEIGHT - 200), fill=(0, 136, 204), radius=35)
        draw_centered_text(draw, HEIGHT - 295, "✈️ Join Telegram: @rozgarone", FONT_HEADING, fill=(255, 255, 255))

    # Bottom Persistent Footer
    draw_centered_text(draw, HEIGHT - 100, "Save & Share With Friends • rozgarone.online", FONT_SUB, fill=(200, 200, 200))

    return canvas.convert('RGB')

# Build the 5 composite frames with REAL website in background
os.makedirs('d:/bharat-job/real_frames_rendered', exist_ok=True)
shots = [
    ('d:/bharat-job/real_ad_shots/real_1_home.png', 1),
    ('d:/bharat-job/real_ad_shots/real_2_search.png', 2),
    ('d:/bharat-job/real_ad_shots/real_4_ai.png', 3),
    ('d:/bharat-job/real_ad_shots/real_5_prep.png', 4),
    ('d:/bharat-job/real_ad_shots/real_1_home.png', 5),
]

for idx, (path, s_type) in enumerate(shots):
    frame = create_scene_frame(path, s_type)
    out = f"d:/bharat-job/real_frames_rendered/real_frame_{s_type}.png"
    frame.save(out)
    print(f"Created real website frame {s_type} -> {out}")

print("All real website composite frames ready!")
