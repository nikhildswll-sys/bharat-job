for path in ['frontend/data.js', 'frontend/home_data.js', 'frontend/index.html']:
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    print(f"File {path}:")
    print("  contains rrb-section-controller-03-2026:", 'rrb-section-controller-03-2026' in text)
    print("  contains isroassistant:", 'isroassistant' in text)
    print("  contains up-home-guard-2026:", 'up-home-guard-2026' in text)
