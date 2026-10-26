import shutil
import os
import json

src = r"d:\bharat-job\frontend\assets\rozgarone_full_tour_3min_fast.mp4"
targets = [
    r"d:\bharat-job\frontend\assets\rozgarone_tour_v2.mp4",
    r"d:\bharat-job\frontend\assets\rozgarone_full_tour_3min.mp4",
    r"d:\bharat-job\frontend\assets\rozgarone_intro_promo.mp4"
]

for t in targets:
    shutil.copyfile(src, t)
    with open(t, "rb") as f:
        head = f.read(1024)
        print(f"Target {os.path.basename(t)}: size={os.path.getsize(t)} bytes | moov offset={head.find(b'moov')}")

# Update firebase.json to add mp4 headers
firebase_path = r"d:\bharat-job\firebase.json"
with open(firebase_path, "r", encoding="utf-8") as f:
    fb_data = json.load(f)

# Check if mp4 header already exists
has_mp4 = any(h.get("source") == "**/*.mp4" for h in fb_data["hosting"]["headers"])
if not has_mp4:
    fb_data["hosting"]["headers"].append({
        "source": "**/*.mp4",
        "headers": [
            { "key": "Content-Type", "value": "video/mp4" },
            { "key": "Accept-Ranges", "value": "bytes" },
            { "key": "Cache-Control", "value": "public, max-age=3600" }
        ]
    })
    with open(firebase_path, "w", encoding="utf-8") as f:
        json.dump(fb_data, f, indent=2)
    print("Updated firebase.json with MP4 Accept-Ranges headers!")

# Update index.html video source to rozgarone_tour_v2.mp4
index_path = r"d:\bharat-job\frontend\index.html"
with open(index_path, "r", encoding="utf-8") as f:
    html = f.read()

# Replace video sources
old_video_tag = """<source src="/assets/rozgarone_full_tour_3min.mp4" type="video/mp4">
                            <source src="/assets/rozgarone_intro_promo.mp4" type="video/mp4">"""

new_video_tag = """<source src="assets/rozgarone_tour_v2.mp4?v=2" type="video/mp4">
                            <source src="assets/rozgarone_full_tour_3min.mp4?v=2" type="video/mp4">
                            <source src="/assets/rozgarone_tour_v2.mp4" type="video/mp4">"""

if old_video_tag in html:
    html = html.replace(old_video_tag, new_video_tag)
    print("Updated video source in index.html to rozgarone_tour_v2.mp4?v=2")
elif "rozgarone_tour_v2.mp4" not in html:
    html = html.replace('/assets/rozgarone_full_tour_3min.mp4', 'assets/rozgarone_tour_v2.mp4?v=2')
    print("Updated fallback video source in index.html")

# Update playRozgarTourVideo function to handle unmuted/muted autoplay permissions cleanly
old_func = """function playRozgarTourVideo() {
                var v = document.getElementById('rozgarPromoVideoPlayer');
                var overlay = document.getElementById('rozgarVideoPlayOverlay');
                if (!v) return;
                if (overlay) overlay.style.display = 'none';
                v.controls = true;
                var p = v.play();
                if (p !== undefined) {
                    p.catch(function(err) {
                        console.log('Play triggered, unmuting if blocked:', err);
                        v.muted = false;
                        v.play();
                    });
                }
            }"""

new_func = """function playRozgarTourVideo() {
                var v = document.getElementById('rozgarPromoVideoPlayer');
                var overlay = document.getElementById('rozgarVideoPlayOverlay');
                if (!v) return;
                if (overlay) overlay.style.display = 'none';
                v.controls = true;
                // Try playing unmuted first, if browser blocks autoplay try muted
                var p = v.play();
                if (p !== undefined) {
                    p.catch(function(err) {
                        console.warn('Direct play error, falling back to muted play:', err);
                        v.muted = true;
                        v.play().catch(function(e) {
                            console.error('All play methods blocked:', e);
                        });
                    });
                }
            }"""

if old_func in html:
    html = html.replace(old_func, new_func)
    print("Updated playRozgarTourVideo function with robust permission handling")

with open(index_path, "w", encoding="utf-8") as f:
    f.write(html)

print("All faststart video deployment tasks completed!")
