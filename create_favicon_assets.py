# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def create_brand_icon(size=512):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    
    # Base gradient image
    base = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw_base = ImageDraw.Draw(base)
    
    # Subtle diagonal gradient: Royal Blue #1d4ed8 to Midnight Blue #0f172a
    for y in range(size):
        ratio = y / size
        r = int(37 * (1 - ratio*0.7) + 15 * (ratio*0.7))
        g = int(99 * (1 - ratio*0.7) + 23 * (ratio*0.7))
        b = int(235 * (1 - ratio*0.6) + 50 * (ratio*0.6))
        draw_base.line([(0, y), (size, y)], fill=(r, g, b, 255))
        
    # Mask with rounded corners (squircle)
    radius = int(size * 0.22)
    mask = Image.new('L', (size, size), 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.rounded_rectangle([(0, 0), (size, size)], radius=radius, fill=255)
    
    squircle = Image.composite(base, Image.new('RGBA', (size, size), (0, 0, 0, 0)), mask)
    draw = ImageDraw.Draw(squircle)
    
    # Outer subtle border
    b_width = max(2, int(size * 0.015))
    draw.rounded_rectangle([(b_width, b_width), (size - b_width, size - b_width)], radius=radius, outline=(255, 255, 255, 70), width=b_width)
    
    # Font setup
    font_bold = 'C:/Windows/Fonts/segoeuib.ttf'
    if not os.path.exists(font_bold):
        font_bold = 'C:/Windows/Fonts/arialbd.ttf'
        
    # Draw 'R' and '1'
    # For size 512:
    scale = size / 512.0
    font_r = ImageFont.truetype(font_bold, int(290 * scale))
    font_1 = ImageFont.truetype(font_bold, int(250 * scale))
    
    # Shadow for depth
    sh_offset = max(2, int(6 * scale))
    draw.text((int(70 * scale) + sh_offset, int(75 * scale) + sh_offset), 'R', font=font_r, fill=(0, 0, 0, 90))
    draw.text((int(285 * scale) + sh_offset, int(115 * scale) + sh_offset), '1', font=font_1, fill=(0, 0, 0, 90))
    
    # Crisp white 'R'
    draw.text((int(70 * scale), int(75 * scale)), 'R', font=font_r, fill=(255, 255, 255, 255))
    
    # Vibrant Golden-Amber '1'
    draw.text((int(285 * scale), int(115 * scale)), '1', font=font_1, fill=(251, 191, 36, 255))
    
    # 4-point golden star on top right
    scx, scy = int(435 * scale), int(95 * scale)
    sr = int(35 * scale)
    star_pts = [
        (scx, scy - sr), (scx + int(sr*0.25), scy - int(sr*0.25)),
        (scx + sr, scy), (scx + int(sr*0.25), scy + int(sr*0.25)),
        (scx, scy + sr), (scx - int(sr*0.25), scy + int(sr*0.25)),
        (scx - sr, scy), (scx - int(sr*0.25), scy - int(sr*0.25))
    ]
    draw.polygon(star_pts, fill=(245, 158, 11, 255))
    # Star inner white core
    draw.circle((scx, scy), max(2, int(6 * scale)), fill=(255, 255, 255, 255))
    
    # Bottom text badge 'ROZGAR' (only for size >= 96)
    if size >= 96:
        font_sub = ImageFont.truetype(font_bold, int(42 * scale))
        draw.text((size // 2, int(430 * scale)), 'ROZGAR', font=font_sub, fill=(255, 255, 255, 220), anchor='mm')
        
    return squircle

# Generate 512x512 Master
master = create_brand_icon(512)
master.save('frontend/assets/logo-icon-512.png', 'PNG')

# Generate sizes
sizes = {
    'frontend/assets/favicon-16x16.png': 16,
    'frontend/assets/favicon-32x32.png': 32,
    'frontend/assets/favicon-48x48.png': 48, # Google Search preferred size!
    'frontend/assets/favicon-96x96.png': 96,
    'frontend/assets/favicon-192x192.png': 192,
    'frontend/assets/apple-touch-icon.png': 180,
}

for path, s in sizes.items():
    icon = master.resize((s, s), Image.Resampling.LANCZOS)
    icon.save(path, 'PNG', optimize=True)
    print(f"Saved {path} ({s}x{s})")

# Generate root favicon.ico containing 16, 32, 48
img16 = master.resize((16, 16), Image.Resampling.LANCZOS)
img32 = master.resize((32, 32), Image.Resampling.LANCZOS)
img48 = master.resize((48, 48), Image.Resampling.LANCZOS)
img32.save('frontend/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)], append_images=[img16, img48])
print("Saved frontend/favicon.ico")

# Generate 1200x630 OpenGraph share banner
og_w, og_h = 1200, 630
og = Image.new('RGB', (og_w, og_h), '#0f172a')
og_draw = ImageDraw.Draw(og)

# Background subtle grid / glow
for y in range(og_h):
    r = int(15 + (30 - 15) * (y / og_h))
    g = int(23 + (58 - 23) * (y / og_h))
    b = int(42 + (138 - 42) * (y / og_h))
    og_draw.line([(0, y), (og_w, y)], fill=(r, g, b))

# Paste Logo Icon (260x260)
logo_og = master.resize((260, 260), Image.Resampling.LANCZOS)
og.paste(logo_og, (80, 185), logo_og)

# Draw Title and Subtitles
font_bold = 'C:/Windows/Fonts/segoeuib.ttf'
font_og_title = ImageFont.truetype(font_bold, 72)
font_og_sub = ImageFont.truetype(font_bold, 36)
font_og_pill = ImageFont.truetype(font_bold, 24)

# Pill
og_draw.rounded_rectangle([(380, 185), (660, 230)], radius=22, fill=(37, 99, 235))
og_draw.text((520, 207), 'INDIA NO.1 PORTAL', font=font_og_pill, fill=(255, 255, 255), anchor='mm')

# Heading
og_draw.text((380, 250), 'RozgarOne', font=font_og_title, fill=(255, 255, 255))
og_draw.text((740, 250), '.web.app', font=font_og_title, fill=(251, 191, 36))

# Description
og_draw.text((380, 345), 'Latest Govt Jobs, Admit Cards & Results 2026', font=font_og_sub, fill=(226, 232, 240))
font_og_small = ImageFont.truetype(font_bold, 26)
og_draw.text((380, 400), '4,400+ Active Vacancies • Daily Newspaper • Zero Fake Ads', font=font_og_small, fill=(148, 163, 184))

og.save('frontend/assets/og-image.jpg', 'JPEG', quality=85, optimize=True)
print("Saved frontend/assets/og-image.jpg (1200x630)")
