import os
import sys
import subprocess
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = r"d:\bharat-job\scratch\video_assets_3min"
OUTPUT_DIR = r"d:\bharat-job\frontend\assets"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\Nirmala.ttc"
if not os.path.exists(FONT_PATH):
    FONT_PATH = r"C:\Windows\Fonts\arialbd.ttf"

title_font = ImageFont.truetype(FONT_PATH, 36)
sub_font = ImageFont.truetype(FONT_PATH, 30)
badge_font = ImageFont.truetype(FONT_PATH, 24)
small_font = ImageFont.truetype(FONT_PATH, 20)
h1_font = ImageFont.truetype(FONT_PATH, 36)
h2_font = ImageFont.truetype(FONT_PATH, 26)
p_font = ImageFont.truetype(FONT_PATH, 22)

SCENES = [
    {
        "id": "scene1",
        "badge": "🚀 NEXT-GEN SARKARI REVOLUTION",
        "badge_color": (255, 180, 0),
        "feature_tag": "🌟 आधुनिक भारत का नया सरकारी जॉब पोर्टल 🌟",
        "subtitle": "सरकारी नौकरी ढूँढने के लिए क्या आप भी 15 साल पुरानी, विज्ञापनों और फेक लिंक्स से भरी वेबसाइट्स से तंग आ चुके हैं? पेश है RozgarOne — भारत का सबसे एडवांस्ड, सुपरफास्ट और 100% वेरिफाइड AI पॉवर्ड सरकारी जॉब पोर्टल!"
    },
    {
        "id": "scene2",
        "badge": "📊 LIVE MARKET & SMART TICKERS",
        "badge_color": (34, 197, 94),
        "feature_tag": "📈 सेंसेक्स, निफ्टी, शहर का AQI & डेली मोटिवेशन 📈",
        "subtitle": "यहाँ सिर्फ नौकरियां ही नहीं, बल्कि युवाओं के लिए देश-दुनिया का लाइव पल्स भी है — सेंसेक्स, निफ्टी, शहर का लाइव एयर क्वालिटी इंडेक्स और रोज़ाना का नया मोटिवेशनल मंत्र!"
    },
    {
        "id": "scene3",
        "badge": "⚡ 100% SARKARIRESULT ORDER MATCH",
        "badge_color": (59, 130, 246),
        "feature_tag": "⚡ 1-टू-1 सटीक क्रम में ताज़ा सरकारी भर्तियां ⚡",
        "subtitle": "सबसे बड़ी समस्या का स्थायी हल! RozgarOne की लिस्टिंग SarkariResult के 1-टू-1 सटीक क्रम से मैच करती है। हर 1 घंटे में हमारा बैकएंड ऑटो-सिंक होकर हमेशा बिल्कुल ताज़ा भर्तियाँ सामने रखता है।"
    },
    {
        "id": "scene4",
        "badge": "📋 1-CLICK VERIFIED JOB DETAILS",
        "badge_color": (168, 85, 247),
        "feature_tag": "🔍 सीट ब्रेकडाउन, एलिजिबिलिटी & डायरेक्ट अप्लाई 🔍",
        "subtitle": "किसी भी नौकरी पर क्लिक करते ही पूरी डिटेल तुरंत सामने — कुल पद, योग्यता, फीस और सीधे ऑफिशियल वेबसाइट का डायरेक्ट अप्लाई लिंक, वो भी बिना किसी फर्जी रीडायरेक्शन के!"
    },
    {
        "id": "scene5",
        "badge": "⏳ 7-DAY CLOSING SOON RADAR",
        "badge_color": (239, 68, 68),
        "feature_tag": "🚨 लास्ट डे टुडे & 1 डे लेफ्ट लाइव काउंटडाउन 🚨",
        "subtitle": "अब कोई भी फॉर्म छूटेगा नहीं! RozgarOne का 7-डे क्लोजिंग सून रडार उन सभी फॉर्म्स को अलग से दिखाता है जो अगले 7 दिनों में बंद होने वाले हैं, वो भी लाइव काउंटडाउन अलर्ट के साथ!"
    },
    {
        "id": "scene6",
        "badge": "🤖 DUAL AI CAREER ASSISTANT (LIVE DEMO)",
        "badge_color": (236, 72, 153),
        "feature_tag": "💬 छात्रों के हर सवाल का लाइव इंटेलिजेंट समाधान 💬",
        "subtitle": "और ये है RozgarOne का सबसे शक्तिशाली फीचर — हमारा इन-बिल्ट Dual AI असिस्टेंट! बस अपना सवाल पूछिए — जैसे 12वीं पास के लिए कौन सी सरकारी नौकरी खुली है?",
        "is_ai_demo": True,
        "ai_crop_source": "scene6_raw.png",
        "ai_bullets": [
            "• 24x7 Real-Time Career Guidance for Students",
            "• Natural Hindi & English Speech & Text Input",
            "• Instant Eligibility, Qualification & Age Check",
            "• Multi-Model Engine: Grok + Gemini AI Backup",
            "• Smart Suggestions: PrepZone, Schemes & Market"
        ]
    },
    {
        "id": "scene7",
        "badge": "🧠 INSTANT AI CAREER GUIDANCE (GROK + GEMINI)",
        "badge_color": (16, 185, 129),
        "feature_tag": "⚡ योग्यता, उम्र सीमा और सटीक तैयारी का ब्यौरा ⚡",
        "subtitle": "और देखिए, AI ने सेकंडों में आपकी योग्यता, उम्र सीमा और पोस्ट्स का पूरा ब्यौरा हिंदी में तैयार कर दिया। Grok और Gemini का यह कॉम्बिनेशन हर छात्र का 24 घंटे पर्सनल करियर कोच है!",
        "is_ai_demo": True,
        "ai_crop_source": "scene7_raw.png",
        "ai_bullets": [
            "• Deep Analysis: RRB NTPC, SSC CHSL & Police Jobs",
            "• Step-by-Step Selection Process & Exam Pattern",
            "• Category-wise Age Relaxation & Reservation Rules",
            "• Direct Link to Free Mock Tests & Model Papers",
            "• 100% Free: No Subscription, Zero Paywall"
        ]
    },
    {
        "id": "scene8",
        "badge": "📺 AUTO-ENRICHED VIDEO CLASSES & DESK",
        "badge_color": (59, 130, 246),
        "feature_tag": "📹 द हिन्दू एनालिसिस, करंट अफेयर्स & संसद टीवी 📹",
        "subtitle": "नोटिफिकेशन के साथ-साथ रोज़ सुबह की पढ़ाई भी यहीं! द हिन्दू एनालिसिस, करंट अफेयर्स और संसद टीवी बुलेटिन — सीधे YouTube से ऑटो-अपडेट होकर हर सुबह तैयार मिलते हैं।"
    },
    {
        "id": "scene9",
        "badge": "🎯 FREE CBT MOCK TEST ENGINE",
        "badge_color": (245, 158, 11),
        "feature_tag": "⏱️ असली एक्ज़ाम जैसा टाइमर & क्वेश्चन पैलेट ⏱️",
        "subtitle": "हज़ारों रुपये की कोचिंग टेस्ट सीरीज भूल जाइए! यहाँ आपको मिलते हैं 100% फ्री CBT मॉक टेस्ट, बिल्कुल असली परीक्षा जैसा टाइमर और ऑटो-इवैल्यूएशन सिस्टम।"
    },
    {
        "id": "scene10",
        "badge": "⚡ SPEED MATHS & EXAM HACKS",
        "badge_color": (34, 197, 94),
        "feature_tag": "🧮 वैदिक मैथ्स & 3x फास्टर कैलकुलेशन ट्रिक्स 🧮",
        "subtitle": "अपनी स्पीड को 3 गुना तेज करें! हमारे स्पीड मैथ्स ट्रिक्स इंजन से सीखिए वैदिक मैथ्स, कैलकुलेशन शॉर्टकट्स और चुटकियों में कठिन सवाल हल करने के तरीके।"
    },
    {
        "id": "scene11",
        "badge": "📰 DAILY E-PAPER READING HUB",
        "badge_color": (14, 165, 233),
        "feature_tag": "📖 दैनिक जागरण, अमर उजाला & द हिन्दू ई-पेपर्स 📖",
        "subtitle": "करेंट अफेयर्स की तैयारी के लिए राष्ट्रीय समाचार पत्रों का ई-पेपर हब — दैनिक जागरण, अमर उजाला और द हिन्दू के महत्वपूर्ण एडिटोरियल्स सीधे एक्सेस करें।"
    },
    {
        "id": "scene12",
        "badge": "🛠️ 16+ FREE STUDENT TOOLS",
        "badge_color": (217, 70, 239),
        "feature_tag": "📐 फोटो-सिग्नेचर रीसाइज़र & सरकारी आयु कैलकुलेटर 📐",
        "subtitle": "फॉर्म भरते समय फोटो और सिग्नेचर का साइज़ सेट करने में दिक्कत? हमारे 16 फ्री टूल्स की मदद से सेकंडों में फोटो रीसाइज़ करें और सरकारी आयु सीमा कैलकुलेट करें!"
    },
    {
        "id": "scene13",
        "badge": "🏛️ ALL GOVT SCHEMES & YOJANA HUB",
        "badge_color": (249, 115, 22),
        "feature_tag": "🌾 पीएम किसान, इंटर्नशिप & सरकारी छात्रवृत्ति 🌾",
        "subtitle": "सिर्फ नौकरी ही नहीं, केंद्र और राज्य सरकारों की सभी जन-कल्याणकारी योजनाएं — पीएम किसान, इंटर्नशिप योजना और छात्रवृत्तियों की पूरी जानकारी एक ही जगह।"
    },
    {
        "id": "scene14",
        "badge": "📱 SUPER-FAST ANDROID APP (ONLY 4 MB)",
        "badge_color": (16, 185, 129),
        "feature_tag": "🚀 0 Ads • ऑफलाइन मोड • तुरंत नोटिफिकेशन 🚀",
        "subtitle": "मात्र 4 MB का लाइटवेट ऐप! बिना किसी विज्ञापन के, सुपर-फास्ट स्पीड और ऑफलाइन एक्सेस के साथ सीधे अपने फोन पर आसानी से इंस्टॉल करें।"
    },
    {
        "id": "scene15",
        "badge": "🇮🇳 JOIN ROZGARONE.ONLINE TODAY",
        "badge_color": (255, 180, 0),
        "feature_tag": "🌟 एक कदम आपके उज्ज्वल भविष्य की ओर 🌟",
        "subtitle": "तो इंतज़ार कैसा? आज ही अपने ब्राउज़र में खोलें rozgarone.online और अपनी सरकारी नौकरी का सफर शुरू करें। RozgarOne — एक कदम आपके भविष्य की ओर!"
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

def compose_scene(sc, index, total):
    raw_path = os.path.join(ASSETS_DIR, f"{sc['id']}_raw.png")
    out_img = os.path.join(ASSETS_DIR, f"{sc['id']}_composed.png")
    
    if sc.get("is_ai_demo"):
        # Create Keynote Split Screen
        bg = Image.open(raw_path).convert("RGBA")
        dark_layer = Image.new("RGBA", bg.size, (10, 15, 30, 215))
        bg = Image.alpha_composite(bg, dark_layer)
        
        # Crop AI Box
        crop_src = os.path.join(ASSETS_DIR, sc["ai_crop_source"])
        crop_img = Image.open(crop_src).crop((1450, 440, 1900, 1060)).convert("RGBA")
        scale = 1.32
        cw, ch = int(crop_img.width * scale), int(crop_img.height * scale)
        crop_scaled = crop_img.resize((cw, ch), Image.Resampling.LANCZOS)
        
        # Border around AI box
        ai_box_card = Image.new("RGBA", (cw + 12, ch + 12), (0, 0, 0, 0))
        c_draw = ImageDraw.Draw(ai_box_card)
        c_draw.rounded_rectangle([0, 0, cw + 10, ch + 10], radius=16, fill=(15, 23, 42), outline=sc["badge_color"], width=4)
        ai_box_card.paste(crop_scaled, (5, 5), crop_scaled)
        
        ai_x = 1920 - cw - 70
        ai_y = 100
        bg.paste(ai_box_card, (ai_x, ai_y), ai_box_card)
        
        # Left Info Card
        card_w = ai_x - 120
        draw = ImageDraw.Draw(bg)
        draw.rounded_rectangle([70, 100, 70 + card_w, 880], radius=16, fill=(15, 23, 42, 235), outline=(56, 189, 248), width=3)
        
        draw.text((110, 145), "ROZGARONE DUAL AI ASSISTANT", fill=(56, 189, 248), font=h1_font)
        draw.text((110, 205), "Grok Ultra-Fast + Google Gemini Fallback Engine", fill=(250, 204, 21), font=h2_font)
        draw.line([(110, 255), (70 + card_w - 40, 255)], fill=(71, 85, 105), width=2)
        
        y = 285
        for b in sc["ai_bullets"]:
            draw.text((110, y), b, fill=(241, 245, 249), font=p_font)
            y += 75
            
        img = bg
    else:
        img = Image.open(raw_path).convert("RGBA")
        
    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ov_draw = ImageDraw.Draw(overlay)
    
    # 1. Top Ribbon Glassmorphic Bar
    ov_draw.rectangle([0, 0, w, 75], fill=(15, 23, 42, 245))
    ov_draw.line([(0, 75), (w, 75)], fill=(59, 130, 246, 255), width=3)
    
    # 2. Bottom Glassmorphic Subtitle Card
    card_h = 175
    ov_draw.rectangle([0, h - card_h, w, h], fill=(11, 19, 43, 248))
    ov_draw.line([(0, h - card_h), (w, h - card_h)], fill=(255, 191, 0, 255), width=4)
    
    # 3. Overall Progress Bar at very bottom
    prog_pct = (index + 1) / total
    ov_draw.rectangle([0, h - 8, int(w * prog_pct), h], fill=(255, 180, 0, 255))
    
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)
    
    # Top Left: Brand Logo text
    draw.text((45, 18), "ROZGARONE.ONLINE", fill=(255, 255, 255), font=title_font)
    
    # Top Right: Scene Badge with rounded aesthetic
    badge_text = sc["badge"]
    b_bbox = draw.textbbox((0, 0), badge_text, font=badge_font)
    bw = b_bbox[2] - b_bbox[0]
    bx = w - bw - 55
    draw.rounded_rectangle([bx - 14, 14, bx + bw + 14, 62], radius=8, fill=(30, 41, 59), outline=sc["badge_color"], width=2)
    draw.text((bx, 22), badge_text, fill=sc["badge_color"], font=badge_font)
    
    # Bottom: Feature Tag Centered
    ft_text = sc["feature_tag"]
    ft_bbox = draw.textbbox((0, 0), ft_text, font=small_font)
    ft_w = ft_bbox[2] - ft_bbox[0]
    draw.text(((w - ft_w) // 2, h - card_h + 15), ft_text, fill=(255, 215, 0), font=small_font)
    
    # Bottom: Hindi Subtitle Lines Centered
    sub_lines = wrap_text(sc["subtitle"], sub_font, 1720, draw)
    start_y = h - card_h + 48
    line_h = 42
    for i, line in enumerate(sub_lines):
        line_bbox = draw.textbbox((0, 0), line, font=sub_font)
        lw = line_bbox[2] - line_bbox[0]
        lx = (w - lw) // 2
        ly = start_y + (i * line_h)
        draw.text((lx + 2, ly + 2), line, fill=(0, 0, 0), font=sub_font)
        draw.text((lx, ly), line, fill=(255, 255, 255), font=sub_font)
        
    img.convert("RGB").save(out_img, quality=95)
    print(f"Composed {out_img}")
    return out_img

def main():
    total = len(SCENES)
    clip_files = []
    
    for idx, sc in enumerate(SCENES):
        print(f"\n--- Encoding Scene {idx+1}/{total}: {sc['id']} ---")
        composed_img = compose_scene(sc, idx, total)
        audio_file = os.path.join(ASSETS_DIR, f"{sc['id']}.mp3")
        clip_file = os.path.join(ASSETS_DIR, f"{sc['id']}_clip.mp4")
        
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
        print(f"Rendered {clip_file}")
        
    concat_txt = os.path.join(ASSETS_DIR, "concat_list_3min.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for c in clip_files:
            clean_path = c.replace("\\", "/")
            f.write(f"file '{clean_path}'\n")
            
    final_output = os.path.join(OUTPUT_DIR, "rozgarone_full_tour_3min.mp4")
    print(f"\nMerging all 15 clips into {final_output}...")
    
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
        
    # Also update the primary promo mp4
    promo_primary = os.path.join(OUTPUT_DIR, "rozgarone_intro_promo.mp4")
    subprocess.run(["cmd", "/c", "copy", "/y", final_output, promo_primary], capture_output=True)
    
    size_mb = os.path.getsize(final_output) / (1024 * 1024)
    probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", final_output]
    dur_res = subprocess.run(probe_cmd, capture_output=True, text=True)
    duration = float(dur_res.stdout.strip())
    
    print("\n=======================================================")
    print(f"SUCCESS! 3-Minute Master Walkthrough Video Created!")
    print(f"Path: {final_output}")
    print(f"Duration: {duration:.2f} seconds ({duration/60:.2f} minutes)")
    print(f"File Size: {size_mb:.2f} MB")
    print("=======================================================")

if __name__ == "__main__":
    main()
