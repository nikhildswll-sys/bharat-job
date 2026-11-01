import glob
import re

count = 0
for path in glob.glob('frontend/*.html'):
    if 'closing-soon.html' in path or 'trending.html' in path:
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = re.sub(r'href=(["\'])closing-soon\.html(?:\?[^"\']*)?\1', r'href=\1closing-soon.html?live=1\1', content)
    new_content = re.sub(r'href=(["\'])trending\.html(?:\?[^"\']*)?\1', r'href=\1trending.html?live=1\1', new_content)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        count += 1

print(f'Updated {count} HTML files with ?live=1 link cache-buster')
