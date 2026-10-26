with open('frontend/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'resultsContainer' in line or 'All (4,526)' in line or 'Results (' in line or 'filterTab' in line or 'category-pill' in line or 'Results' in line and '2,072' in line:
        print(f"Line {i+1}: {line.strip()[:100]}")
