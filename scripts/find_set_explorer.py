with open('frontend/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'function setExplorerCategory[\s\S]*?^    }', text, re.MULTILINE)
if m:
    print(m.group(0)[:1500])
else:
    # search where setExplorerCategory is defined
    for line in text.splitlines():
        if 'setExplorerCategory' in line:
            print(line)
