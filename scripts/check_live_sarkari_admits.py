import requests
from bs4 import BeautifulSoup
from scrape_live_homepage import extract_columns_from_soup

res = requests.get('https://www.sarkariresult.com', headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}, timeout=15)
soup = BeautifulSoup(res.text, 'html.parser')
cols = extract_columns_from_soup(soup)

print('--- LIVE ADMIT CARDS ON SARKARIRESULT.COM ---')
for i, item in enumerate(cols['admit_cards'][:10]):
    print(f"{i+1}. {item['title']} -> {item['slug']} ({item['href']})")
