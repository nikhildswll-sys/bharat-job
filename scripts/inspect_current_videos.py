import json
import re

with open('frontend/video_classes_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'window\.ROZGAR_VIDEO_CLASSES\s*=\s*(\{[\s\S]*?\});', text)
if m:
    data = json.loads(m.group(1))
    print("Last updated in video_classes_data.js:", data.get('last_updated'))
    print("Categories count:", len(data.get('categories', [])))
    for cat in data.get('categories', []):
        cat_id = cat.get('id')
        print(f"\nCategory: {cat_id}")
        for v in cat.get('videos', []):
            safe_title = v.get('title', '')[:50].encode('ascii', errors='ignore').decode('ascii')
            safe_ch = v.get('channel', '')[:30].encode('ascii', errors='ignore').decode('ascii')
            print(f"  [{v.get('videoId')}] {safe_title} | {safe_ch}")
