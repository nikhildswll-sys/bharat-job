with open('scripts/sync_youtube_classes.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect where fallbacks or hardcoded IDs are used
import re
print("Hardcoded videoId in sync_youtube_classes.py:")
for m in re.finditer(r'["\']videoId["\']:\s*["\']([^"\']+)["\']', text):
    print("  hardcoded videoId:", m.group(1))

print("\nWhere search_youtube_videos is called:")
for m in re.finditer(r'search_youtube_videos\((.*?)\)', text):
    print("  search call:", m.group(1))
