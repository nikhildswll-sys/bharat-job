import os
from PIL import Image

ASSETS_DIR = "frontend/assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

img_path = 'C:/Users/NIKIL/.gemini/antigravity/brain/92b64fec-4027-4f2f-b814-0d15cb369eac/.user_uploaded/media_1792484006228_589ea64d.jpg'
img = Image.open(img_path)
w, h = img.size

# 1. Hero background banner
# The hero card spans approx x=18 to x=730, y=58 to y=268
# The right part has the gorgeous building & flag
hero_bg = img.crop((370, 58, 730, 268))
hero_bg.save(os.path.join(ASSETS_DIR, "hero-dome.jpg"), quality=95)

# Full hero right-aligned bg
hero_full = img.crop((20, 58, 730, 268))
hero_full.save(os.path.join(ASSETS_DIR, "hero-banner.jpg"), quality=95)

# 2. Newspaper thumbnails
# The newspaper widget is on the right side from x=745 to x=1005
# Item 1: Rashtrapati Bhavan
t1 = img.crop((748, 190, 832, 255))
t1.save(os.path.join(ASSETS_DIR, "news-1.jpg"), quality=95)

# Item 2: Parliament
t2 = img.crop((748, 285, 832, 350))
t2.save(os.path.join(ASSETS_DIR, "news-2.jpg"), quality=95)

# Item 3: Youth crowd
t3 = img.crop((748, 380, 832, 445))
t3.save(os.path.join(ASSETS_DIR, "news-3.jpg"), quality=95)

# Item 4: Indian Flag
t4 = img.crop((748, 475, 832, 540))
t4.save(os.path.join(ASSETS_DIR, "news-4.jpg"), quality=95)

# Item 5: Newspaper
t5 = img.crop((748, 570, 832, 635))
t5.save(os.path.join(ASSETS_DIR, "news-5.jpg"), quality=95)

# 3. Logos
ssc_logo = img.crop((26, 588, 62, 632))
ssc_logo.save(os.path.join(ASSETS_DIR, "logo-ssc.png"))

ibps_logo = img.crop((26, 658, 62, 705))
ibps_logo.save(os.path.join(ASSETS_DIR, "logo-ibps.png"))

rail_logo = img.crop((26, 732, 62, 778))
rail_logo.save(os.path.join(ASSETS_DIR, "logo-railway.png"))

upsc_logo = img.crop((26, 810, 62, 858))
upsc_logo.save(os.path.join(ASSETS_DIR, "logo-upsc.png"))

print(f"Extracted all image assets into '{ASSETS_DIR}'!")
