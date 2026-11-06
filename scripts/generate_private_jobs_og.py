import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
frontend_cards = os.path.join(BASE_DIR, "frontend", "assets", "cards")
public_cards = os.path.join(BASE_DIR, "public", "assets", "cards")
os.makedirs(frontend_cards, exist_ok=True)
os.makedirs(public_cards, exist_ok=True)

width, height = 1200, 630
img = Image.new("RGB", (width, height), color="#090d16")
draw = ImageDraw.Draw(img)

# Background subtle gradient effect
for y in range(height):
    ratio = y / height
    r = int(9 + 5 * ratio)
    g = int(13 + 35 * ratio)
    b = int(22 + 25 * ratio)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Accent header border
draw.rectangle([(0, 0), (width, 8)], fill="#10b981")

# Load fonts
try:
    font_bold_large = ImageFont.truetype("arialbd.ttf", 46)
    font_bold_medium = ImageFont.truetype("arialbd.ttf", 28)
    font_regular = ImageFont.truetype("arial.ttf", 22)
    font_small = ImageFont.truetype("arial.ttf", 18)
    font_pill = ImageFont.truetype("arialbd.ttf", 18)
except Exception:
    font_bold_large = ImageFont.load_default()
    font_bold_medium = ImageFont.load_default()
    font_regular = ImageFont.load_default()
    font_small = ImageFont.load_default()
    font_pill = ImageFont.load_default()

# Top Badge
draw.rounded_rectangle([(70, 55), (370, 95)], radius=8, fill="#064e3b", outline="#059669", width=1)
draw.text((85, 63), "VERIFIED PRIVATE DESK", fill="#34d399", font=font_pill)

draw.rounded_rectangle([(390, 55), (690, 95)], radius=8, fill="#1e293b", outline="#334155", width=1)
draw.text((405, 63), "100% FREE OFFICIAL APPLY", fill="#94a3b8", font=font_pill)

# Main Title
draw.text((70, 130), "Verified Private & MNC Jobs 2026", fill="#ffffff", font=font_bold_large)
draw.text((70, 195), "IT Leaders • Private Banks • Quick Commerce • WFH Roles", fill="#38bdf8", font=font_bold_medium)

# Description Box
draw.rounded_rectangle([(70, 260), (1130, 470)], radius=16, fill="#0f172a", outline="#1e293b", width=2)

# Inner highlights
draw.text((100, 290), "Top Hiring Partners Active This Week:", fill="#94a3b8", font=font_regular)

companies = [
    ("TCS", "#3b82f6"), ("Infosys", "#06b6d4"), ("Wipro", "#8b5cf6"),
    ("Accenture", "#ec4899"), ("Amazon", "#f59e0b"), ("HDFC Bank", "#ef4444"),
    ("Blinkit", "#eab308"), ("Zepto", "#a855f7"), ("Swiggy", "#f97316"),
    ("Reliance Jio", "#10b981"), ("Capgemini", "#3b82f6"), ("Cognizant", "#06b6d4")
]

x_offset = 100
y_offset = 335
for comp, color in companies:
    # Pill box
    text_width = len(comp) * 12 + 24
    if x_offset + text_width > 1100:
        x_offset = 100
        y_offset += 55
    draw.rounded_rectangle([(x_offset, y_offset), (x_offset + text_width, y_offset + 40)], radius=8, fill="#1e293b", outline=color, width=1)
    draw.text((x_offset + 12, y_offset + 9), comp, fill="#ffffff", font=font_pill)
    x_offset += text_width + 15

# Footer Bar
draw.line([(70, 520), (1130, 520)], fill="#1e293b", width=1)
draw.text((70, 545), "RozgarOne &bull; Zero Fees &bull; Direct Careers Portals &bull; rozgarone.online/private-jobs", fill="#10b981", font=font_bold_medium)
draw.text((880, 552), "Updated Daily &bull; 2026 Batches", fill="#64748b", font=font_small)

out_frontend = os.path.join(frontend_cards, "private-jobs-og.jpg")
out_public = os.path.join(public_cards, "private-jobs-og.jpg")

img.save(out_frontend, "JPEG", quality=92)
img.save(out_public, "JPEG", quality=92)
print("Created OG image:", out_frontend)
