import os, re

with open('generate_all.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Format fee value
old_fee = '''    def format_fee_value(val):
        val_clean = str(val).strip()
        if not val_clean or val_clean.lower() in ['n/a', 'na', 'none', 'not available', '-']:
            return "₹0/- (Exempted / Free)"'''

new_fee = '''    def format_fee_value(val):
        val_clean = str(val).strip()
        if not val_clean or any(inv in val_clean.lower() for inv in ['n/a', 'na', 'none', 'not available', '-', 'refer to notification', 'check notification', 'refer notification']):
            return "₹0/- (Free / Exempted)"'''

code = code.replace(old_fee, new_fee)

# 2. Dates
code = re.sub(
    r"if clean_v\.lower\(\) in \['not available', 'n/a', 'na', 'none', '-'\]:",
    "if any(inv in clean_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):",
    code
)

# 3. Age
code = re.sub(
    r"if clean_age_v\.lower\(\) in \['not available', 'n/a', 'na', 'none', '-'\]:",
    "if any(inv in clean_age_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):",
    code
)

with open('generate_all.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Updated fee, dates, and age handlers in generate_all.py")
