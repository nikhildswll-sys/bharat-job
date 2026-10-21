import urllib.request, ssl, re
from bs4 import BeautifulSoup
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
url = 'https://www.cricbuzz.com/live-cricket-scores/147931/rsa-vs-aus-2nd-test-australia-tour-of-south-africa-2026'
req = urllib.request.Request(url, headers=headers)
with urllib.request.urlopen(req, context=ctx) as res:
    soup = BeautifulSoup(res.read().decode('utf-8', errors='ignore'), 'html.parser')
texts = list(soup.stripped_strings)
for i in range(160, min(240, len(texts))):
    print(f'{i}: {texts[i]}')
