with open('frontend/sarkari_order.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
# check results in sarkari_order
m = re.search(r'results\s*:\s*\[([\s\S]*?)\]', text)
if m:
    items = [x.strip().strip('"\'') for x in m.group(1).split(',') if x.strip()]
    print("SARKARI_SLUG_ORDER.results first 15 items:")
    for it in items[:15]:
        print(" ", it)
else:
    print("No results list in sarkari_order.js")
