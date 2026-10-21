"""
Bharat Job Portal - Deep HTML Parser
Extracts Title, Dates, Fees, Age Limits, Vacancy details, Eligibility, Category-wise breakdown, and PDF/Official Links.
"""

import re
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_slug_from_url(url: str) -> str:
    path = urlparse(url).path.strip('/')
    parts = path.split('/')
    if parts:
        return parts[-1] or (parts[-2] if len(parts) > 1 else 'post')
    return 'post'

def parse_post_details(html_content: str, source_url: str, category_id: str = "general") -> dict:
    soup = BeautifulSoup(html_content, 'html.parser')
    
    slug = extract_slug_from_url(source_url)
    
    post = {
        "id": slug,
        "slug": slug,
        "source_url": source_url,
        "category_id": category_id,
        "title": "",
        "short_title": "",
        "organization": "",
        "post_date": "",
        "update_date": "",
        "short_info": "",
        "total_vacancies": "",
        "important_dates": {},
        "application_fee": {},
        "age_limit": {},
        "vacancies": [],
        "category_wise_vacancies": [],
        "eligibility_summary": [],
        "how_to_apply": [],
        "important_links": {
            "apply_online": [],
            "download_notification": [],
            "download_admit_card": [],
            "download_answer_key": [],
            "download_result": [],
            "download_syllabus": [],
            "official_website": []
        },
        "all_links": [],
        "status": "Active"
    }

    # 1. Title Extraction
    h1 = soup.find('h1') or soup.find('h2')
    if h1:
        post["title"] = clean_text(h1.get_text())
    
    # 2. Top metadata table (Name of post, Post date, Short info)
    for tr in soup.find_all('tr'):
        tds = tr.find_all(['td', 'th'])
        txt = ' '.join(td.get_text(' ', strip=True) for td in tds)
        
        if 'Name Of Post' in txt or 'Name of Post' in txt:
            if len(tds) >= 2:
                name_val = clean_text(tds[1].get_text())
                if not post["title"]:
                    post["title"] = name_val
                post["short_title"] = name_val
        
        if 'Post Date' in txt or 'Update' in txt:
            match = re.search(r'(\d{1,2}\s+[A-Za-z]+\s+\d{4}(?:\s*\|\s*\d{1,2}:\d{2}\s*(?:AM|PM))?)', txt)
            if match:
                post["post_date"] = match.group(1).strip()
            else:
                post["post_date"] = clean_text(txt.replace('Post Date / Update :', '').replace('Post Date :', ''))
                
        if 'Short Information' in txt and len(tds) >= 2:
            post["short_info"] = clean_text(tds[1].get_text())

    # Infer Organization
    t_lower = (post["title"] + " " + post.get("short_info", "")).lower()
    if "upsc" in t_lower or "union public service" in t_lower:
        post["organization"] = "Union Public Service Commission (UPSC)"
    elif "ssc" in t_lower or "staff selection" in t_lower:
        post["organization"] = "Staff Selection Commission (SSC)"
    elif "indian army" in t_lower or "join indian army" in t_lower:
        post["organization"] = "Indian Army"
    elif "indian navy" in t_lower:
        post["organization"] = "Indian Navy"
    elif "indian air force" in t_lower or "iaf" in t_lower or "afcat" in t_lower:
        post["organization"] = "Indian Air Force (IAF)"
    elif "ibps" in t_lower or "sbi" in t_lower or "rbi" in t_lower or ("rrb" in t_lower and "bank" in t_lower):
        post["organization"] = "Banking Sector (IBPS / Regional Rural Banks)"
    elif "railway" in t_lower or ("rrb" in t_lower and "ibps" not in t_lower) or "rrc" in t_lower:
        post["organization"] = "Indian Railways (RRB/RRC)"
    elif "police" in t_lower:
        post["organization"] = "State Police Recruitment Board"
    elif "bpsc" in t_lower:
        post["organization"] = "Bihar Public Service Commission (BPSC)"
    elif "upsssc" in t_lower:
        post["organization"] = "Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)"
    else:
        post["organization"] = post["title"].split('Recruitment')[0].split('Vacancy')[0].strip() or "Govt of India / State Govt"

    # 3. Dates, Fee, Age limit from List items
    for li in soup.find_all('li'):
        t = clean_text(li.get_text(' ', strip=True))
        if ':' in t:
            parts = t.split(':', 1)
            k = clean_text(parts[0])
            v = clean_text(parts[1])
            lk = k.lower()
            
            # Dates
            if any(w in lk for w in ['application begin', 'last date', 'pay exam fee', 'fee last date', 'exam date', 'admit card', 'result', 'answer key', 'correction']):
                post["important_dates"][k] = v
            # Fees
            elif any(w in lk for w in ['general', 'obc', 'sc', 'st', 'female', 'ews', 'ph', 'divyang', 'all candidates', 'payment mode']):
                post["application_fee"][k] = v
            # Age
            elif any(w in lk for w in ['minimum age', 'maximum age', 'age limit', 'age relaxation']):
                post["age_limit"][k] = v

    # Look for Total Vacancies in text/headers
    all_text = soup.get_text(' ', strip=True)
    vac_match = re.search(r'Vacancy Details\s*Total\s*:\s*([\d,]+(?:\s*Post)?)', all_text, re.IGNORECASE)
    if vac_match:
        post["total_vacancies"] = vac_match.group(1).strip()

    # 4. Extract Vacancy Tables & Category Distribution
    for tr in soup.find_all('tr'):
        tds = tr.find_all(['td', 'th'])
        txts = [clean_text(td.get_text(' ', strip=True)) for td in tds]
        
        # Check eligibility
        if any('eligibility' in t.lower() for t in txts):
            post["eligibility_summary"].extend(txts)
            
        # Post name with total count
        if len(txts) >= 2:
            row_str = ' | '.join(txts)
            # Table headers skip
            if any(h in row_str.lower() for h in ['post name', 'advertisement', 'how to fill', 'click here']):
                continue
            
            # If row has numbers and looks like a vacancy row
            if re.search(r'\d+', row_str):
                post["vacancies"].append(txts)

    # 5. Extract Important Action Links & Official PDFs
    for tr in soup.find_all('tr'):
        tds = tr.find_all(['td', 'th'])
        if len(tds) >= 2:
            label = clean_text(tds[0].get_text(' ', strip=True))
            for a in tr.find_all('a'):
                href = a.get('href', '').strip()
                link_text = clean_text(a.get_text(' ', strip=True))
                
                # Filter out advertising / promotional / third-party app links
                unwanted_domains = [
                    'play.google.com', 'itunes.apple.com', 'apps.apple.com',
                    'sarkariresultportal.com', 'sarkariresult.com/app', 'sarkariresult.tools',
                    't.me/', 'telegram.me', 'whatsapp.com',
                    'instagram.com', 'twitter.com', 'facebook.com', 'youtube.com'
                ]
                if not href or any(bad in href.lower() for bad in unwanted_domains):
                    continue
                
                # Filter out utility tools or social channel links
                lbl_lower_raw = (label + " " + link_text).lower()
                if any(bad in lbl_lower_raw for bad in ['signature resizer', 'pdf compress', 'age calculator', 'join channel', 'join telegram', 'join whatsapp', 'download mobile app']):
                    continue
                if href.strip('/') in ['https://www.sarkariresult.com', 'http://www.sarkariresult.com']:
                    continue

                clean_lbl = re.sub(r'Sarkari\s*Result', 'Official', label, flags=re.IGNORECASE).strip()
                clean_txt = re.sub(r'Sarkari\s*Result', 'Official', link_text, flags=re.IGNORECASE).strip()

                link_item = {
                    "label": clean_lbl or "Official Link",
                    "text": clean_txt or "Click Here",
                    "url": href,
                    "is_pdf": href.lower().endswith('.pdf') or 'pdf' in href.lower(),
                    "is_official_portal": any(gov in href.lower() for gov in ['.gov.in', '.nic.in', '.ac.in', '.edu.in', '.org.in', '.mil.in'])
                }
                
                post["all_links"].append(link_item)
                
                # Categorize links into specific buckets
                lbl_lower = (label + " " + link_text).lower()
                href_lower = href.lower()
                # Parse URL path only (to avoid matching domain names like sarkariresult.com)
                parsed_href_path = urlparse(href_lower).path
                
                if 'apply online' in lbl_lower or 'apply' in lbl_lower or 'registration' in lbl_lower:
                    post["important_links"]["apply_online"].append(link_item)
                elif re.search(r'\b(result|marks|scorecard|score card|merit list|cut off)\b', lbl_lower) or re.search(r'/(result|marks|scorecard)/', parsed_href_path):
                    post["important_links"]["download_result"].append(link_item)
                elif re.search(r'\b(answer key|ans key|response sheet|objection)\b', lbl_lower) or 'anskey' in parsed_href_path:
                    post["important_links"]["download_answer_key"].append(link_item)
                elif re.search(r'\b(admit card|hall ticket|call letter|exam city)\b', lbl_lower) or 'admit' in parsed_href_path:
                    post["important_links"]["download_admit_card"].append(link_item)
                elif re.search(r'\b(notification|advt|advertisement)\b', lbl_lower) or 'notif' in parsed_href_path:
                    post["important_links"]["download_notification"].append(link_item)
                elif re.search(r'\b(syllabus|exam pattern)\b', lbl_lower) or 'syllabus' in parsed_href_path:
                    post["important_links"]["download_syllabus"].append(link_item)
                elif 'official website' in lbl_lower or '.gov.in' in href_lower or '.nic.in' in href_lower:
                    post["important_links"]["official_website"].append(link_item)

    # 6. Status Determination
    cat_id = (post.get("category_id") or "").lower()
    title_lower = (post.get("title") or "").lower()
    
    if cat_id == 'results' or re.search(r'\b(result|marks|scorecard|merit list)\b', title_lower):
        post["status"] = "Result Declared"
    elif cat_id == 'admit_cards' or re.search(r'\b(admit card|hall ticket|call letter)\b', title_lower):
        post["status"] = "Admit Card Out"
    elif cat_id == 'answer_keys' or re.search(r'\b(answer key|response sheet)\b', title_lower):
        post["status"] = "Answer Key Out"
    elif cat_id in ['admission', 'admissions'] or 'admission' in title_lower or 'entrance' in title_lower:
        post["status"] = "Admission Open"
    elif post["important_links"]["download_result"]:
        post["status"] = "Result Declared"
    elif post["important_links"]["download_admit_card"]:
        post["status"] = "Admit Card Out"
    elif post["important_links"]["download_answer_key"]:
        post["status"] = "Answer Key Out"
    elif post["important_links"]["apply_online"]:
        post["status"] = "Application Open"
    else:
        post["status"] = "Application Open"

    return post
