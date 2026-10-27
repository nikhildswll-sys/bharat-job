import re, json, os

BASE_DIR = r"d:\bharat-job"
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# 1. OPTIMIZE FIREBASE.JSON CACHING HEADERS
firebase_path = os.path.join(BASE_DIR, "firebase.json")
with open(firebase_path, "r", encoding="utf-8") as f:
    fb = json.load(f)

for h in fb.get("hosting", {}).get("headers", []):
    src = h.get("source", "")
    if ".js" in src or "@(app|data" in src:
        h["headers"] = [
            {"key": "Cache-Control", "value": "public, max-age=3600, stale-while-revalidate=86400"}
        ]
    elif src == "**/*.html":
        h["headers"] = [
            {"key": "Cache-Control", "value": "public, max-age=0, must-revalidate"}
        ]
    elif "assets/epaper" in src:
        h["headers"] = [
            {"key": "Cache-Control", "value": "public, max-age=86400"}
        ]

with open(firebase_path, "w", encoding="utf-8") as f:
    json.dump(fb, f, indent=2)
print("[OK] firebase.json headers updated for lightning speed caching")

# 2. OPTIMIZE FRONTEND/INDEX.HTML
index_path = os.path.join(FRONTEND_DIR, "index.html")
with open(index_path, "r", encoding="utf-8") as f:
    idx = f.read()

# Remove no-cache meta tags and aggressive cache wiper
meta_cache_pat = re.compile(
    r'\s*<!-- Cache Busting & Service Worker Auto-Purge -->\s*<meta http-equiv="Cache-Control"[^>]*>\s*<meta http-equiv="Pragma"[^>]*>\s*<meta http-equiv="Expires"[^>]*>\s*<script>.*?</script>',
    re.DOTALL
)
if meta_cache_pat.search(idx):
    idx = meta_cache_pat.sub('', idx)
    print("[OK] Removed cache-killing meta tags and script from index.html")

# Remove synchronous data.js script tag (app.js loads it asynchronously in background)
idx = re.sub(r'\s*<script src="data\.js[^"]*"></script>', '', idx)

# Bump version to 20261027_1500
idx = re.sub(r'home_data\.js\?v=[^"]+', 'home_data.js?v=20261027_1500', idx)
idx = re.sub(r'app\.js\?v=[^"]+', 'app.js?v=20261027_1500', idx)
idx = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261027_1500', idx)
idx = re.sub(r'news_data\.js\?v=[^"]+', 'news_data.js?v=20261027_1500', idx)
idx = re.sub(r'answer_keys_data\.js\?v=[^"]+', 'answer_keys_data.js?v=20261027_1500', idx)
idx = re.sub(r'syllabus_data\.js\?v=[^"]+', 'syllabus_data.js?v=20261027_1500', idx)

with open(index_path, "w", encoding="utf-8") as f:
    f.write(idx)
print("[OK] index.html optimized and stripped of blocking data.js")

# 3. OPTIMIZE FRONTEND/NEWS.HTML
news_path = os.path.join(FRONTEND_DIR, "news.html")
with open(news_path, "r", encoding="utf-8") as f:
    news = f.read()

if meta_cache_pat.search(news):
    news = meta_cache_pat.sub('', news)
    print("[OK] Removed cache-killing meta tags and script from news.html")

news = re.sub(r'epaper_data\.js\?v=[^"]+', 'epaper_data.js?v=20261027_1500', news)
news = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261027_1500', news)
news = re.sub(r'news_data\.js\?v=[^"]+', 'news_data.js?v=20261027_1500', news)

with open(news_path, "w", encoding="utf-8") as f:
    f.write(news)
print("[OK] news.html optimized")

# 4. OPTIMIZE FRONTEND/PREP.HTML
prep_path = os.path.join(FRONTEND_DIR, "prep.html")
with open(prep_path, "r", encoding="utf-8") as f:
    prep = f.read()

prep = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261027_1500', prep)
prep = re.sub(r'prep_data\.js\?v=[^"]+', 'prep_data.js?v=20261027_1500', prep)
prep = re.sub(r'syllabus_data\.js\?v=[^"]+', 'syllabus_data.js?v=20261027_1500', prep)

with open(prep_path, "w", encoding="utf-8") as f:
    f.write(prep)
print("[OK] prep.html optimized")

# 5. UPDATE APP.JS loadFullDataset VERSION
app_path = os.path.join(FRONTEND_DIR, "app.js")
with open(app_path, "r", encoding="utf-8") as f:
    app = f.read()

app = re.sub(r"script\.src\s*=\s*'data\.js\?v=[^']+'", "script.src = 'data.js?v=20261027_1500'", app)
with open(app_path, "w", encoding="utf-8") as f:
    f.write(app)
print("[OK] app.js loadFullDataset background loader version bumped")
