import json
import glob
import re
import os

def clean_string(s):
    if not s:
        return ""
    # Remove "Download Mobile Apps for the Latest..."
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', s, flags=re.IGNORECASE)
    # Remove Sarkari Result branding from text
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'Recruitment Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', 'Official Portal', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t')

def is_promotional_or_third_party(link):
    url = link.get('url', '').lower()
    lbl = link.get('label', '').lower()
    txt = link.get('text', '').lower()
    combined = f"{url} {lbl} {txt}"
    
    # Check if it's an unwanted promotional link
    unwanted_patterns = [
        'sarkariresultportal.com',
        'sarkariresult.com/app',
        'sarkariresult.com/tools',
        't.me/',
        'telegram.me',
        'telegram',
        'whatsapp.com',
        'play.google.com',
        'apple.com',
        'apps.apple.com',
        'signature resizer',
        'pdf compress',
        'age calculator',
        'join telegram',
        'join whatsapp',
        'download mobile app',
        'sarkari result official',
        'sarkari result channel'
    ]
    
    for pat in unwanted_patterns:
        if pat in combined:
            return True
            
    # Also if URL is directly to the homepage of third party
    if url in ['https://www.sarkariresult.com/', 'https://sarkariresult.com/', 'http://www.sarkariresult.com/']:
        return True
        
    return False

def clean_link_object(link):
    lbl = link.get('label', '')
    txt = link.get('text', '')
    
    lbl = clean_string(lbl)
    txt = clean_string(txt)
    
    if not txt:
        txt = "Click Here"
    if not lbl:
        lbl = "Official Link"
        
    link['label'] = lbl
    link['text'] = txt
    return link

def clean_post(post):
    # Clean post title
    post['title'] = clean_string(post.get('title', ''))
    post['short_title'] = clean_string(post.get('short_title', ''))
    
    # Clean post_date (e.g. remove "Download Mobile Apps...")
    pdate = post.get('post_date', '')
    pdate = clean_string(pdate)
    # Extract just date if present
    m = re.search(r'(\d{1,2}\s+[A-Za-z]+\s+\d{4}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', pdate)
    if m:
        post['post_date'] = m.group(1)
    else:
        post['post_date'] = pdate if pdate else "Recent"
        
    # Clean short_info
    post['short_info'] = clean_string(post.get('short_info', ''))
    
    # Filter important_links
    imp_links = post.get('important_links', {})
    cleaned_imp = {}
    for cat_k, links_list in imp_links.items():
        kept = []
        for l in links_list:
            if is_promotional_or_third_party(l):
                continue
            kept.append(clean_link_object(l))
        cleaned_imp[cat_k] = kept
    post['important_links'] = cleaned_imp
    
    # Filter all_links
    all_l = post.get('all_links', [])
    kept_all = []
    for l in all_l:
        if is_promotional_or_third_party(l):
            continue
        kept_all.append(clean_link_object(l))
    post['all_links'] = kept_all
    
    return post

# Process all files
post_files = glob.glob('data/*/posts/*.json')
print(f"Found {len(post_files)} individual post files.")
for pf in post_files:
    try:
        with open(pf, 'r', encoding='utf-8') as f:
            data = json.load(f)
        data = clean_post(data)
        with open(pf, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error cleaning {pf}: {e}")

# Process master index
with open('data/master_index.json', 'r', encoding='utf-8') as f:
    master = json.load(f)

cleaned_master = [clean_post(p) for p in master]
with open('data/master_index.json', 'w', encoding='utf-8') as f:
    json.dump(cleaned_master, f, indent=2, ensure_ascii=False)

# Update data.js
with open('frontend/data.js', 'w', encoding='utf-8') as f:
    f.write('window.BHARAT_JOBS = ' + json.dumps(cleaned_master, ensure_ascii=False) + ';')

print("All JSON files, master_index.json and frontend/data.js successfully cleaned!")
