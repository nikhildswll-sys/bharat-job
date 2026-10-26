import os
import sys
import subprocess
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = r"d:\bharat-job\scratch\video_assets"
OUTPUT_DIR = r"d:\bharat-job\frontend\assets"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\Nirmala.ttc"
# If Nirmala not found, fallback to Arial
if not os.path.exists(FONT_PATH):
    FONT_PATH = r"C:\Windows\Fonts\arialbd.ttf"

title_font = ImageFont.truetype(FONT_PATH, 36)
sub_font = ImageFont.truetype(FONT_PATH, 32)
badge_font = ImageFont.truetype(FONT_PATH, 26)
small_font = ImageFont.truetype(FONT_PATH, 20)

SCENES = [
    {
        "id": "scene1",
        "badge": "🚀 NEXT-GEN SARKARI PORTAL",
        "badge_color": (255, 180, 0),
        "subtitle": "सरकारी नौकरी ढूँढने के पुराने तरीके छोड़िए! पेश है RozgarOne — भारत का सबसे आधुनिक और AI पॉवर्ड सरकारी जॉब पोर्टल!",
        "feature_tag": "🌟 आधुनिक भारत का नया सरकारी जॉब पोर्टल 🌟"
    },
    {
        "id": "scene2",
        "badge": "⚡ 100% SARKARIRESULT ORDER MATCH",
        "badge_color": (34, 197, 94),
        "subtitle": "यहाँ आपको मिलती हैं SarkariResult से 100% मैच करती हुई ताज़ा नौकरियाँ, वो भी हर घंटे ऑटो-सिंक होकर हमेशा अप-टू-डेट!",
        "feature_tag": "⚡ रीयल-टाइम 1-टू-1 लाइव सीक्वेंस ऑटो-सिंक ⚡"
    },
    {
        "id": "scene3",
        "badge": "⏳ 7-DAY CLOSING SOON RADAR",
        "badge_color": (239, 68, 68),
        "subtitle": "कोई भी फॉर्म अब नहीं छूटेगा! RozgarOne का 7-डे रडार 'लास्ट डे टुडे' और '1 डे लेफ्ट' के लाइव काउंटडाउन के साथ अलर्ट करता है।",
        "feature_tag": "🚨 सटीक डेडलाइन अलर्ट्स & काउंटडाउन बैज 🚨"
    },
    {
        "id": "scene4",
        "badge": "🤖 DUAL AI CAREER ASSISTANT (GROK + GEMINI)",
        "badge_color": (168, 85, 247),
        "subtitle": "और सबसे खास — हमारा डुअल AI असिस्टेंट! Grok और Gemini AI से पूछिए अपनी योग्यता और उम्र सीमा, और पाइए तुरंत सटीक जवाब!",
        "feature_tag": "🧠 24x7 इंटेलिजेंट करियर गाइडेंस सिस्टम 🧠"
    },
    {
        "id": "scene5",
        "badge": "📺 DAILY AUTO-UPDATING VIDEO DESK",
        "badge_color": (59, 130, 246),
        "subtitle": "साथ ही रोज़ाना सुबह के करंट अफेयर्स, द हिन्दू एनालिसिस और संसद टीवी बुलेटिन — सीधे YouTube से ऑटो-अपडेट होकर!",
        "feature_tag": "📹 रोज़ाना ताज़ा क्लास और करंट अफेयर्स 📹"
    },
    {
        "id": "scene6",
        "badge": "🎯 FREE CBT MOCK TESTS & SPEED MATHS",
        "badge_color": (245, 158, 11),
        "subtitle": "फ्री सीबीटी मॉक टेस्ट, स्पीड मैथ्स ट्रिक्स और मॉडल पेपर्स — तैयारी से सेलेक्शन तक सब कुछ एक ही जगह!",
        "feature_tag": "📚 100% मुफ़्त एक्ज़ाम प्रेप & प्रैक्टिस ज़ोन 📚"
    },
    {
        "id": "scene7",
        "badge": "🇮🇳 JOIN ROZGARONE TODAY",
        "badge_color": (16, 185, 129),
        "subtitle": "आज ही विज़िट करें rozgarone.online और अपनी सरकारी नौकरी पक्की करें। RozgarOne — आपका स्मार्ट करियर साथी!",
        "feature_tag": "🚀 VISIT NOW: WWW.ROZGARONE.ONLINE 🚀"
    }
]

def wrap_text(text, font, max_w, draw):
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        test = cur + (" " if cur else "") + w
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = test
    if cur:
        lines.append(cur)
    return lines

def compose_scene_image(scene_info, index, total_scenes):
    raw_path = os.path.join(ASSETS_DIR, f"{scene_info['id']}_raw.png")
    out_img_path = os.path.join(ASSETS_DIR, f"{scene_info['id']}_composed.png")
    
    img = Image.open(raw_path).convert("RGBA")
    w, h = img.size
    
    # Overlay for graphics & text
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ov_draw = ImageDraw.Draw(overlay)
    
    # 1. Top Ribbon Glassmorphic Bar
    ov_draw.rectangle([0, 0, w, 80], fill=(15, 23, 42, 245))
    ov_draw.line([(0, 80), (w, 80)], fill=(59, 130, 246, 255), width=3)
    
    # 2. Bottom Glassmorphic Subtitle Card
    card_h = 175
    ov_draw.rectangle([0, h - card_h, w, h], fill=(11, 19, 43, 248))
    ov_draw.line([(0, h - card_h), (w, h - card_h)], fill=(255, 191, 0, 255), width=4)
    
    # 3. Overall Progress Bar at very bottom
    prog_pct = (index + 1) / total_scenes
    ov_draw.rectangle([0, h - 8, int(w * prog_pct), h], fill=(255, 180, 0, 255))
    
    # Composite the rectangles
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)
    
    # Top Left: Brand Logo text
    draw.text((45, 20), "ROZGARONE.ONLINE", fill=(255, 255, 255), font=title_font)
    
    # Top Right: Scene Badge with rounded aesthetic
    badge_text = scene_info["badge"]
    b_bbox = draw.textbbox((0, 0), badge_text, font=badge_font)
    bw = b_bbox[2] - b_bbox[0]
    bx = w - bw - 55
    # Badge background
    draw.rounded_rectangle([bx - 16, 14, bx + bw + 16, 66], radius=8, fill=(30, 41, 59), outline=scene_info["badge_color"], width=2)
    draw.text((bx, 24), badge_text, fill=scene_info["badge_color"], font=badge_font)
    
    # Bottom: Feature Tag Centered
    ft_text = scene_info["feature_tag"]
    ft_bbox = draw.textbbox((0, 0), ft_text, font=small_font)
    ft_w = ft_bbox[2] - ft_bbox[0]
    draw.text(((w - ft_w) // 2, h - card_h + 15), ft_text, fill=(255, 215, 0), font=small_font)
    
    # Bottom: Hindi Subtitle Lines Centered
    sub_lines = wrap_text(scene_info["subtitle"], sub_font, 1700, draw)
    start_y = h - card_h + 48
    line_h = 44
    for i, line in enumerate(sub_lines):
        line_bbox = draw.textbbox((0, 0), line, font=sub_font)
        lw = line_bbox[2] - line_bbox[0]
        lx = (w - lw) // 2
        ly = start_y + (i * line_h)
        # Drop shadow for extra clarity
        draw.text((lx + 2, ly + 2), line, fill=(0, 0, 0), font=sub_font)
        draw.text((lx, ly), line, fill=(255, 255, 255), font=sub_font)
        
    img.convert("RGB").save(out_img_path, quality=95)
    print(f"Composed {out_img_path}")
    return out_img_path

def build_video():
    total_scenes = len(SCENES)
    clip_files = []
    
    for idx, sc in enumerate(SCENES):
        print(f"\nProcessing {sc['id']} ({idx+1}/{total_scenes})...")
        composed_img = compose_scene_image(sc, idx, total_scenes)
        audio_file = os.path.join(ASSETS_DIR, f"{sc['id']}.mp3")
        clip_file = os.path.join(ASSETS_DIR, f"{sc['id']}_clip.mp4")
        
        # Encode scene to mp4
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1",
            "-i", composed_img,
            "-i", audio_file,
            "-c:v", "libx264",
            "-tune", "stillimage",
            "-c:a", "aac",
            "-ar", "44100",
            "-b:a", "128k",
            "-strict", "experimental",
            "-pix_fmt", "yuv420p",
            "-shortest",
            clip_file
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"Error encoding {sc['id']}: {res.stderr}")
            sys.exit(1)
        clip_files.append(clip_file)
        print(f"Successfully rendered {clip_file}")
        
    # Write concat list
    concat_txt = os.path.join(ASSETS_DIR, "concat_list.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for c in clip_files:
            # ffmpeg concat accepts forward slashes or escaped backslashes
            clean_path = c.replace("\\", "/")
            f.write(f"file '{clean_path}'\n")
            
    final_output = os.path.join(OUTPUT_DIR, "rozgarone_intro_promo.mp4")
    print(f"\nMerging all clips into {final_output}...")
    
    concat_cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_txt,
        "-c", "copy",
        final_output
    ]
    res = subprocess.run(concat_cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error concatenating: {res.stderr}")
        sys.exit(1)
        
    print(f"\nSUCCESS! Final promo video created at: {final_output}")
    
    # Get final duration and file size
    size_mb = os.path.getsize(final_output) / (1024 * 1024)
    probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", final_output]
    dur_res = subprocess.run(probe_cmd, capture_output=True, text=True)
    duration = float(dur_res.stdout.strip())
    print(f"Final Video Stats: Duration = {duration:.2f} seconds | File Size = {size_mb:.2f} MB")

if __name__ == "__main__":
    build_video()
