import re

with open('firebase.json', 'r', encoding='utf-8') as f:
    content = f.read()

target = '"value": "public, max-age=3600"'
replacement = '"value": "public, max-age=31536000, no-transform"'

if target in content:
    content = content.replace(target, replacement)
    with open('firebase.json', 'w', encoding='utf-8') as f:
        f.write(content)
    print("firebase.json updated successfully")
else:
    print("Target not found in firebase.json")
