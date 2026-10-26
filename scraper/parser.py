"""
Parser module for Bharat Job Portal (RozgarOne).
Extracts detailed recruitment information from SarkariResult (.com and .com.cm) HTML:
- Important Dates
- Application Fees (exact rupee amounts)
- Age Limits & Relaxations
- Total Vacancies & Subject/Post-wise breakdown
- Official Government Portals & Notification PDFs
- Strictly filters out any competitor/spam links
"""

import re
import os
from urllib.parse import urlparse
from bs4 import BeautifulSoup

COMPETITOR_DOMAINS = [
    'sarkariresult.com', 'sarkariresult.com.cm', 'sarkariresults.org.in',
    'sarkariexam.com', 'sarkari-result', 'sarkarinaukri', 'sarkariresults.com',
    'sarkariresultportal.com', 'sarkariresult.tools'
]

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r'[\r\n\t]+', ' ', str(text))
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'Sarkari\s*Result', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\|\s*Official Portal', '', text, flags=re.IGNORECASE)
    return text.strip(' -|:\t')

def extract_slug_from_url(url: str) -> str:
    if not url: return "job"
    parsed = urlparse(url)
    path = parsed.path.strip('/')
    slug = re.sub(r'\.html?$', '', path.split('/')[-1]).lower()
    return re.sub(r'[^a-zA-Z0-9_\-]+', '-', slug).strip('-')

def is_competitor_url(url: str) -> bool:
    if not url: return False
    u = url.lower()
    return any(c in u for c in COMPETITOR_DOMAINS)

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
        "vacancy_details": [],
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
            "official_website": [],
            "other_links": []
        },
        "all_links": [],
        "status": "Active"
    }

    # 1. Title
    h1 = soup.find('h1') or soup.find('h2')
    if h1:
        post["title"] = clean_text(h1.get_text())
        post["short_title"] = post["title"]

    # 2. Short Info
    for p in soup.find_all('p'):
        ptxt = p.get_text(strip=True)
        if len(ptxt) > 80 and any(w in ptxt.lower() for w in ['recruitment', 'notification', 'online form', 'has released', 'examination', 'result', 'admit card', 'qualified']):
            post["short_info"] = clean_text(ptxt)
            break

    # 3. Dates from Important Dates container
    h_dates = soup.find(lambda el: el.name in ['h2', 'h3', 'h4', 'h5'] and 'important date' in el.get_text().lower())
    if h_dates:
        cont = h_dates.find_next('ul')
        if cont:
            for li in cont.find_all('li'):
                txt = li.get_text()
                if ':' in txt:
                    k, v = txt.split(':', 1)
                    k = clean_text(k)
                    v = clean_text(v)
                    if k and v and len(k) < 50 and len(v) < 80:
                        post["important_dates"][k] = v

    # Fallback dates from <li> if h_dates not found
    if not post["important_dates"]:
        for li in soup.find_all('li'):
            t = clean_text(li.get_text(' ', strip=True))
            if ':' in t:
                parts = t.split(':', 1)
                k = clean_text(parts[0])
                v = clean_text(parts[1])
                lk = k.lower()
                if any(w in lk for w in ['application begin', 'last date', 'pay exam fee', 'fee last date', 'exam date', 'admit card', 'result date']):
                    post["important_dates"][k] = v

    # 4. Fees from Application Fee container
    h_fees = soup.find(lambda el: el.name in ['h2', 'h3', 'h4', 'h5'] and 'application fee' in el.get_text().lower())
    if h_fees:
        cont = h_fees.find_next('ul')
        if cont:
            for li in cont.find_all('li'):
                txt = li.get_text()
                if any(sub in txt.lower() for sub in ['debit card', 'credit card', 'payment mode', 'net banking', 'upi']):
                    continue
                if ':' in txt:
                    k, v = txt.split(':', 1)
                    k = clean_text(re.sub(r'^For\s*', '', k, flags=re.IGNORECASE))
                    v = clean_text(v)
                    if k and v and len(k) < 50 and len(v) < 80:
                        post["application_fee"][k] = v
                elif any(c in txt for c in ['₹', 'Rs', '/-']):
                    post["application_fee"][clean_text(txt)] = 'Applicable'
        mode_li = cont.find(lambda el: 'payment mode' in el.get_text().lower()) if cont else None
        if mode_li:
            post["application_fee"]['Payment Mode'] = 'Online (Net Banking / Debit / Credit / UPI)'

    # 5. Age Limits from Age Limits container
    h_age = soup.find(lambda el: el.name in ['h2', 'h3', 'h4', 'h5'] and 'age limit' in el.get_text().lower())
    if h_age:
        cont = h_age.find_next('ul')
        if cont:
            for li in cont.find_all('li'):
                txt = li.get_text()
                if ':' in txt:
                    k, v = txt.split(':', 1)
                    k = clean_text(k)
                    v = clean_text(v)
                    if k and v and len(k) < 50 and len(v) < 120:
                        post["age_limit"][k] = v
                elif any(w in txt.lower() for w in ['minimum', 'maximum', 'years', 'relaxation']):
                    post["age_limit"]['Age Rule'] = clean_text(txt)

    # 6. Total Vacancies
    h_post = soup.find(lambda el: el.name in ['h2', 'h3', 'h4', 'h5'] and any(w in el.get_text().lower() for w in ['total post', 'total vacancy', 'total vacancies']))
    if h_post:
        parent = h_post.find_parent('div')
        if parent:
            for sib in parent.find_all(['div', 'p', 'span']):
                txt = sib.get_text(strip=True)
                if txt and 'total post' not in txt.lower() and len(txt) < 50:
                    post["total_vacancies"] = clean_text(txt)
                    break
    if not post["total_vacancies"] and post["title"]:
        m_vac = re.search(r'\(([0-9,]+)\s*Posts?\)', post["title"], re.IGNORECASE)
        if m_vac:
            post["total_vacancies"] = f"{m_vac.group(1)} Posts"
    if not post["total_vacancies"]:
        post["total_vacancies"] = "Check Notification"

    # 7. Vacancy Details & Eligibility table
    for table in soup.find_all('table'):
        rows = table.find_all('tr')
        if len(rows) < 2: continue
        txt = table.get_text().lower()
        if not any(w in txt for w in ['post name', 'eligibility', 'total', 'qualification', 'posts']):
            continue
        headers = [clean_text(th.get_text()) for th in rows[0].find_all(['td', 'th'])]
        start_idx = 1
        if len(rows) > 1 and any(w in headers[0].lower() for w in ['recruitment', 'education qualification', 'vacancy details', 'details']):
            headers = [clean_text(th.get_text()) for th in rows[1].find_all(['td', 'th'])]
            start_idx = 2
        
        for tr in rows[start_idx:]:
            cols = [clean_text(td.get_text()) for td in tr.find_all(['td', 'th'])]
            if not cols or not cols[0]: continue
            if any(h in cols[0].lower() for h in ['how to', 'join our', 'click here', 'question:', 'disclaimer', 'related posts', 'latest posts']): continue
            if len(cols) == 1:
                post["vacancy_details"].append({'post_name': cols[0], 'total': post["total_vacancies"], 'eligibility': 'Refer to Notification'})
            elif len(cols) == 2:
                if any(w in cols[1].lower() for w in ['degree', 'diploma', 'pass', '10th', '12th', 'b.ed', 'graduate', 'marks', 'qualification', 'candidate']):
                    post["vacancy_details"].append({'post_name': cols[0], 'total': post["total_vacancies"], 'eligibility': cols[1]})
                else:
                    post["vacancy_details"].append({'post_name': cols[0], 'total': cols[1], 'eligibility': 'Refer to Notification'})
            elif len(cols) >= 3:
                post["vacancy_details"].append({'post_name': cols[0], 'total': cols[1], 'eligibility': cols[2]})
        if post["vacancy_details"]:
            break

    # 8. Important Links (Filter promotional & competitor links)
    promo_unwanted = ['play.google.com', 'itunes.apple.com', 'apps.apple.com', 't.me/', 'telegram.me', 'whatsapp.com', 'instagram.com', 'twitter.com', 'facebook.com', 'youtube.com', 'wp-admin', 'sarkariresult.com.cm/category', 'sarkariresult.com.cm/tag']
    
    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        link_text = clean_text(a.get_text())
        if not href or href == '#' or href.startswith('javascript:') or len(link_text) < 3:
            continue
        if any(bad in href.lower() for bad in promo_unwanted):
            continue
        if is_competitor_url(href):
            continue

        tr = a.find_parent('tr')
        label = ""
        if tr:
            cols = [clean_text(td.get_text()) for td in tr.find_all(['td', 'th'])]
            if len(cols) >= 2:
                label = cols[0]
        if not label:
            prev = a.find_previous(['h4', 'h5', 'strong', 'b', 'p'])
            if prev and len(clean_text(prev.get_text())) < 60:
                label = clean_text(prev.get_text())
        if not label:
            label = link_text

        lbl_lower = (label + " " + link_text).lower()
        is_pdf = href.lower().endswith('.pdf') or 'pdf' in href.lower()

        link_item = {
            "label": label,
            "text": "Download PDF" if is_pdf else "Click Here",
            "url": href,
            "is_pdf": is_pdf,
            "is_official_portal": any(gov in href.lower() for gov in ['.gov.in', '.nic.in', '.ac.in', '.edu.in', '.org.in', '.mil.in'])
        }

        if any(h in lbl_lower for h in ['latest posts', 'related posts', 'disclaimer', 'connect with us']):
            continue

        if 'apply' in lbl_lower or 'registration' in lbl_lower:
            post["important_links"]["apply_online"].append(link_item)
        elif 'admit' in lbl_lower or 'hall ticket' in lbl_lower:
            post["important_links"]["download_admit_card"].append(link_item)
        elif re.search(r'\b(result|marks|scorecard)\b', lbl_lower):
            post["important_links"]["download_result"].append(link_item)
        elif 'notification' in lbl_lower or 'bulletin' in lbl_lower or 'advt' in lbl_lower:
            post["important_links"]["download_notification"].append(link_item)
        elif 'official website' in lbl_lower:
            post["important_links"]["official_website"].append(link_item)
        elif any(w in lbl_lower for w in ['answer key', 'syllabus', 'notice', 'roster']):
            post["important_links"]["other_links"].append(link_item)

        post["all_links"].append(link_item)

    # 9. Organization
    t_lower = post["title"].lower()
    if "bpsc" in t_lower:
        post["organization"] = "Bihar Public Service Commission (BPSC)"
    elif "supreme court" in t_lower:
        post["organization"] = "Supreme Court of India (SCI)"
    elif "uppsc" in t_lower:
        post["organization"] = "Uttar Pradesh Public Service Commission (UPPSC)"
    elif "nta" in t_lower:
        post["organization"] = "National Testing Agency (NTA)"
    elif "rrb" in t_lower or "railway" in t_lower:
        post["organization"] = "Railway Recruitment Board (RRB)"
    elif "ssc" in t_lower:
        post["organization"] = "Staff Selection Commission (SSC)"
    elif "upsc" in t_lower:
        post["organization"] = "Union Public Service Commission (UPSC)"
    elif "isro" in t_lower:
        post["organization"] = "Indian Space Research Organisation (ISRO)"
    elif "bank of baroda" in t_lower or "bob" in t_lower:
        post["organization"] = "Bank of Baroda (BOB)"
    elif "ibps" in t_lower:
        post["organization"] = "Institute of Banking Personnel Selection (IBPS)"
    else:
        post["organization"] = post["title"].split('Recruitment')[0].split('Online Form')[0].strip() or "Government of India"

    # Category & Status Determination
    cat_id = (post.get("category_id") or "").lower()
    if cat_id == 'admit_cards' or any(w in t_lower for w in ['admit card', 'hall ticket', 'call letter', 'exam city']):
        post["category_id"] = "admit_cards"
        post["status"] = "Admit Card Out"
    elif cat_id == 'results' or any(w in t_lower for w in ['result', 'marks', 'score card', 'scorecard', 'merit list']):
        post["category_id"] = "results"
        post["status"] = "Result Declared"
    elif cat_id == 'answer_keys' or 'answer key' in t_lower:
        post["category_id"] = "answer_keys"
        post["status"] = "Answer Key Out"
    elif 'admission' in cat_id or 'admission' in t_lower:
        post["category_id"] = "admission"
        post["status"] = "Admission Open"
    elif not post.get("category_id") or post.get("category_id") == "general":
        post["category_id"] = "latest_jobs"
        post["status"] = "Application Open"
    else:
        post["status"] = "Application Open"

    return post
