files = [
    'D:/bharat-job/frontend/blog.html',
    'D:/bharat-job/frontend/state-jobs.html',
    'D:/bharat-job/frontend/news.html',
    'D:/bharat-job/frontend/market.html',
    'D:/bharat-job/frontend/prep.html'
]

for p in files:
    try:
        with open(p, 'r', encoding='utf-8') as f:
            content = f.read()
        cleaned = content.replace('<script src="assets/market-ticker.js" defer></script>\n', '')
        cleaned = cleaned.replace('<script src="assets/market-ticker.js" defer></script>', '')
        cleaned = cleaned.replace('<script src="assets/market-ticker.js"></script>\n', '')
        cleaned = cleaned.replace('<script src="assets/market-ticker.js"></script>', '')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(cleaned)
        print(f"Cleaned {p}")
    except Exception as e:
        print(f"Error {p}: {e}")
