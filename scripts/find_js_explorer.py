import os

for path in ['frontend/index.html', 'frontend/app.js']:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    if 'setExplorerCategory' in content:
        print(f"Found in {path}")
        lines = content.splitlines()
        for idx, l in enumerate(lines):
            if 'function setExplorerCategory' in l or 'setExplorerCategory =' in l:
                print(f"  Line {idx+1}: {l}")
                for sub in lines[idx:idx+40]:
                    print("    ", sub)
