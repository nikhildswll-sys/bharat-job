import json

with open('firebase.json', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
    '"value": "public, max-age=604800, stale-while-revalidate=86400"',
    '"value": "no-cache, must-revalidate, max-age=0"'
)

with open('firebase.json', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(text)

print('Updated firebase.json cache-control')
