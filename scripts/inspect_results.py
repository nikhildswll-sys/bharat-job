import json
import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Look for result containers
print("Look for result elements in index.html:")
for m in re.finditer(r'id=["\']([^"\']*result[^"\']*)["\']', text, re.IGNORECASE):
    print("Found id:", m.group(1))

# Look for tabs in explorer
print("\nLook for filter categories or tabs:")
for m in re.finditer(r'filterCategory\(["\']([^"\']*)["\']', text):
    print("Filter category:", m.group(1))
