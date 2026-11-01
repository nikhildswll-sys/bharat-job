import os

# 1. Trending
with open('frontend/trending.html', 'r', encoding='utf-8') as f:
    t = f.read()
print('trending.html size:', len(t), 'trending-card count:', t.count('trending-card'))

# 2. Closing soon
with open('frontend/closing-soon.html', 'r', encoding='utf-8') as f:
    c = f.read()
print('closing-soon.html size:', len(c), 'closing-card count:', c.count('closing-card'))
print('statEnding48h:', 'statEnding48h">3 Posts' in c)
print('statEndingWeek:', 'statEndingWeek">14 Posts' in c)
print('statTotalClosing:', 'statTotalClosing">55 Posts' in c)

# 3. Index links
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    idx = f.read()
for link in ['href="documents.html"', 'href="admission.html"', 'href="10th-pass-jobs.html"', 'href="outsourcing-jobs.html"', 'href="syllabus.html"']:
    print(link, 'in index.html:', link in idx)

# 4. 5 category pages
for p in ['documents.html', 'admission.html', '10th-pass-jobs.html', 'outsourcing-jobs.html', 'syllabus.html']:
    path = os.path.join('frontend', p)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    print(f'{p}: size {len(content)}, category-card count: {content.count("category-card")}')
