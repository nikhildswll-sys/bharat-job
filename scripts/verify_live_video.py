import urllib.request

url = 'https://rozgarone.online/assets/rozgarone_tour_v2.mp4'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Range': 'bytes=0-1024'
}

req = urllib.request.Request(url, headers=headers)
try:
    with urllib.request.urlopen(req) as resp:
        print('Status:', resp.status)
        print('Content-Type:', resp.headers.get('content-type'))
        print('Content-Range:', resp.headers.get('content-range'))
        print('Accept-Ranges:', resp.headers.get('accept-ranges'))
        print('Cache-Control:', resp.headers.get('cache-control'))
        data = resp.read()
        print('Read length:', len(data))
        print('moov in first 1KB?:', b'moov' in data)
except Exception as e:
    print('Error:', e)
