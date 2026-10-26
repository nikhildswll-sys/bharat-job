import urllib.request
from bs4 import BeautifulSoup
import re

url = 'https://www.sarkariresult.com/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

req = urllib.request.Request(url, headers=headers)
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        soup = BeautifulSoup(html, 'html.parser')

        # Find the 3 columns or boxes
        # Usually #box, or table with results
        print("SarkariResult Home Page fetched.")

        # find all links in results column
        # In sarkariresult, there are div columns or table with id 'post'
        for a in soup.find_all('a'):
            href = a.get('href', '')
            text = a.get_text().strip()
            if 'result' in href.lower() or 'result' in text.lower():
                if len(text) > 10 and not any(k in text.lower() for k in ['sarkari result', 'home', 'contact']):
                    print(f"- {text} -> {href}")
except Exception as e:
    print("Error fetching SarkariResult:", e)
