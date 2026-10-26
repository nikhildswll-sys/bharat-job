import urllib.request
import json

API_KEY = 'AIzaSyBvAOX1eI-LvOpbENDDos-SaoOeevCDvp0'
video_ids = ['w5PyFC99KsM', 'Oyp7AoqxvhU', '7CrM1iFnbDg', 'qD6GkaU2lD0', 'sugTqEFYulU', 'xJY72569gwQ']
ids_str = ",".join(video_ids)
url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet&id={ids_str}&key={API_KEY}'

try:
    with urllib.request.urlopen(url) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        for item in data.get('items', []):
            safe_title = item['snippet']['title'].encode('ascii', errors='ignore').decode('ascii')
            print(f"{item['id']} | publishedAt: {item['snippet']['publishedAt']} | {safe_title}")
except Exception as e:
    print('Error:', e)
