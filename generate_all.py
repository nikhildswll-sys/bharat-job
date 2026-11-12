import sys; sys.path.insert(0, r'D:\bharat-job')
from scripts.date_utils import extract_deadline
from scraper.parser import derive_smart_eligibility, is_invalid_vacancy, resolve_org_and_meta
from scripts.job_profile_engine import render_job_profile_html
from urllib.parse import urlparse
"""
Complete UI Redesign & Data Fixer
- Vector SVG Emblems (SSC, IBPS, Railways, UPSC, Defence, Police, Court)
- Vector SVG Newspaper Thumbnails (crisp, zero blur)
- Perfect Notification PDF Extractor (finds PDF links across all buckets)
- Clean Vacancy & Zone Tables (eliminates ugly raw text blobs)
- Home Page: Screenshot Layout at top + Full 4,453 Jobs Explorer with 24-item pagination below!
"""

import os
import json
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
STORIES_DIR = os.path.join(FRONTEND_DIR, "stories")

os.makedirs(POSTS_DIR, exist_ok=True)
os.makedirs(STORIES_DIR, exist_ok=True)

try:
    with open(os.path.join(DATA_DIR, "master_index.json"), "r", encoding="utf-8") as f:
        master = json.load(f)
    print(f"Loaded {len(master)} posts from master_index.")
except Exception:
    master = []

master_by_domain = {}
try:
    from scripts.inject_related_posts import detect_domain, render_related_section
    for j in master:
        d_k, _, _, _ = detect_domain(j)
        if d_k not in master_by_domain:
            master_by_domain[d_k] = []
        master_by_domain[d_k].append(j)
except Exception:
    detect_domain = None
    render_related_section = None

def clean_text(s):
    if not s: return ""
    s = re.sub(r'Download Mobile Apps for the Latest\s*Updates?', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result\s*Tools?', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult\.Com', 'Official Portal', s, flags=re.IGNORECASE)
    s = re.sub(r'SarkariResult', 'Official Portal', s, flags=re.IGNORECASE)
    return s.strip(' -|:\n\r\t').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def get_svg_logo(cat_id, title=""):
    c = (cat_id or "").lower()
    t = (title or "").lower()
    full = f"{c} {t}"

    # 1. Railways FIRST
    if any(w in full for w in ["railway", "rrb", "rrc", "ntpc", "alp", "loco pilot", "station master"]):
        return "assets/logo-railway.png"
    # 2. Police & Paramilitary
    if any(w in full for w in ["police", "constable", "sub inspector", "daroga", "cisf", "crpf", "bsf", "itbp", "ssb", "home guard"]):
        return "assets/logo-police.png"
    # 3. Defence & Armed Forces (including Assam Rifles)
    if any(w in full for w in ["defence", "army", "navy", "airforce", "air force", "agniveer", "nda", "cds", "afcat", "coast guard", "assam rifles", "paramilitary"]):
        return "assets/logo-defence.svg"
    # 4. Teaching & Education (UPESSC, TGT, PGT, PRT, TET, CTET, Teacher)
    if any(w in full for w in ["teaching", "teacher", "tgt", "pgt", "prt", "upessc", "tet", "ctet", "uptet", "stet", "professor", "lecturer", "b.ed", "kvs", "nvs", "school", "faculty"]):
        return "assets/logo-teaching.svg"
    # 5. India Post / Postal Dept (GDS, Dak Sevak)
    if any(w in full for w in ["post office", "india post", "dak sevak", "gds", "postal"]):
        return "assets/logo-post.svg"
    # 6. SSC (Staff Selection Commission)
    if c == "ssc" or re.search(r"\b(ssc|cgl|chsl|mts|stenographer)\b", full):
        return "assets/logo-ssc.png"
    # 7. UPSC & State Public Service Commissions (BPSC, UPPSC, MPPSC, RPSC)
    if c == "upsc" or re.search(r"\b(upsc|civil service|civil services|ias|ips|ifs|bpsc|uppsc|mppsc|rpsc|jpsc|ukpsc|psc)\b", full):
        return "assets/logo-upsc.png"
    # 8. Banking & Insurance
    if "bank" in c or re.search(r"\b(bank|banking|ibps|sbi|pnb|rbi|nabard|sebi|bob|canara|uco|lic|niacl)\b", full) or re.search(r"\bpo\b", t) or re.search(r"\bclerk\b", t):
        if "sbi" in full: return "assets/logo-sbi.svg"
        return "assets/logo-ibps.png"
    # 9. Court & Judiciary
    if any(w in full for w in ["court", "judiciary", "sci", "high court", "district court", "civil judge", "judge"]):
        return "assets/logo-court.svg"
    # 10. Default: Authentic National Emblem of India (Ashoka Stambh)
    return "assets/logo-default.svg"

def get_logo_path(job):
    if isinstance(job, dict):
        cat = job.get('category_id') or job.get('cat') or ''
        title = job.get('title') or ''
        org = job.get('organization') or job.get('org') or ''
        return get_svg_logo(cat, f"{title} {org}")
    return get_svg_logo(job)

def get_selection_procedure(job):
    scraped = job.get('selection_procedure') or job.get('mode_of_selection')
    if scraped and isinstance(scraped, list) and len(scraped) > 0:
        return [f"Stage {i+1}: {clean_text(s)}" for i, s in enumerate(scraped)]
    if scraped and isinstance(scraped, str) and len(scraped.strip()) > 10:
        parts = [p.strip() for p in re.split(r'[\r\n•·|;]+', scraped) if p.strip()]
        if len(parts) >= 2:
            return [f"Stage {i+1}: {clean_text(p)}" for i, p in enumerate(parts)]

    title = (job.get('title') or '').lower()
    cat = (job.get('category_id') or job.get('cat') or '').lower()
    org = (job.get('organization') or job.get('org') or '').lower()
    full = f"{title} {cat} {org}"

    if any(k in full for k in ['jee', 'neet', 'cuet', 'clat', 'cat', 'gate', 'admission', 'entrance']):
        if 'jee' in full:
            return [
                "Stage 1: Computer Based Test (CBT - Paper 1 for B.E./B.Tech, Paper 2A for B.Arch, Paper 2B for B.Planning)",
                "Stage 2: NTA All India Rank (AIR) & Percentile Scorecard Declaration (Cutoff for JEE Advanced)",
                "Stage 3: Centralized Online Counselling & Seat Allocation (JoSAA / CSAB Counselling)",
                "Stage 4: Document Verification & Reporting at Allotted Institute (NITs, IIITs, GFTIs)"
            ]
        elif 'neet' in full:
            return [
                "Stage 1: National Eligibility cum Entrance Test (NEET UG Pen & Paper OMR Exam)",
                "Stage 2: All India Rank (AIR) & Category Cutoff Percentile Declaration",
                "Stage 3: Online Centralized & State Quota Medical Counselling (MCC & State DGME)",
                "Stage 4: Document Verification & Medical College Admission Reporting"
            ]
        else:
            return [
                "Stage 1: National / State Level Entrance Examination (CBT / Written Test)",
                "Stage 2: Scorecard & Merit List Declaration as per Category Norms",
                "Stage 3: Centralized Online Seat Allotment / Counselling Rounds",
                "Stage 4: Document Verification & University / College Admission Confirmation"
            ]

    if 'apprentice' in full or 'trade apprentice' in full:
        return [
            "Stage 1: Shortlisting based on Merit (Class 10th & ITI Trade Marks Percentage)",
            "Stage 2: Document Verification (Original Marksheets & Certificates)",
            "Stage 3: Medical Fitness Test as per Apprenticeship Rules (No Written Exam)"
        ]

    if any(k in full for k in ['station master', 'traffic assistant']):
        return [
            "Stage 1: 1st Stage Computer Based Test (CBT-1 Screening)",
            "Stage 2: 2nd Stage Computer Based Test (CBT-2 Core Exam)",
            "Stage 3: Computer Based Aptitude Test (CBAT / Psycho Test)",
            "Stage 4: Document Verification (DV) & Medical Fitness Examination (A-2 Medical Standard)"
        ]

    if any(k in full for k in ['rrb', 'railway', 'ntpc', 'technician', 'junior engineer', 'rrc']):
        if 'technician' in full or 'alp' in full:
            return [
                "Stage 1: 1st Stage Computer Based Test (CBT-1)",
                "Stage 2: 2nd Stage Computer Based Test (CBT-2 Part A & Part B Technical Trade)",
                "Stage 3: Computer Based Aptitude Test (CBAT - for ALP only)",
                "Stage 4: Document Verification & Medical Examination (Strict Vision Standard)"
            ]
        elif 'clerk' in full or 'typist' in full:
            return [
                "Stage 1: 1st Stage Computer Based Test (CBT-1)",
                "Stage 2: 2nd Stage Computer Based Test (CBT-2)",
                "Stage 3: Computer Typing Skill Test (Hindi / English)",
                "Stage 4: Document Verification (DV) & Medical Fitness Test"
            ]
        else:
            return [
                "Stage 1: 1st Stage Computer Based Test (CBT-1)",
                "Stage 2: 2nd Stage Computer Based Test (CBT-2)",
                "Stage 3: Document Verification (DV)",
                "Stage 4: Comprehensive Medical Examination"
            ]

    if any(k in full for k in ['police', 'constable', 'daroga', 'sub inspector', 'cisf', 'crpf', 'bsf', 'itbp', 'ssb', 'assam rifles', 'home guard']):
        return [
            "Stage 1: Computer Based Test (CBT) / Written Examination",
            "Stage 2: Physical Standard Test (PST - Height & Chest Measurement)",
            "Stage 3: Physical Efficiency Test (PET - Race & Physical Endurance)",
            "Stage 4: Document Verification (DV) & Detailed Medical Examination (DME / RME)"
        ]

    if any(k in full for k in ['agniveer', 'army', 'navy', 'air force', 'airforce', 'nda', 'cds', 'afcat']):
        return [
            "Stage 1: Online Common Entrance Exam (CEE / CBT)",
            "Stage 2: Physical Fitness Test (1.6 Km Run, Push-ups, Beam)",
            "Stage 3: Adaptability Test / SSB Interview (for Officer Cadre)",
            "Stage 4: Document Verification & Detailed Military Medical Examination"
        ]

    if any(k in full for k in ['tgt', 'pgt', 'prt', 'teacher', 'teaching', 'upessc', 'professor', 'lecturer', 'kvs', 'nvs', 'tet']):
        if 'professor' in full or 'lecturer' in full:
            return [
                "Stage 1: Academic Screening & UGC NET / Ph.D Score Shortlisting",
                "Stage 2: Domain Knowledge Written Test (if applicable)",
                "Stage 3: Personal Interview & Teaching Demonstration",
                "Stage 4: Document Verification & Selection List"
            ]
        else:
            return [
                "Stage 1: Written Examination / State Teacher Recruitment Test",
                "Stage 2: Evaluation of State TET / CTET Scores & Academic Weightage",
                "Stage 3: Document Verification (Educational & B.Ed / D.El.Ed Certificates)",
                "Stage 4: Final Merit List & School Allotment"
            ]

    if any(k in full for k in ['stenographer', 'steno']):
        return [
            "Stage 1: Preliminary Written Examination (General Awareness, Reasoning & Language)",
            "Stage 2: Stenography Skill / Dictation Test (80 WPM / 100 WPM Speed)",
            "Stage 3: Computer Typing Test on Keyboards (Hindi / English)",
            "Stage 4: Document Verification (DV) & Final Merit List"
        ]

    if any(k in full for k in ['upsc', 'civil service', 'ias', 'ips', 'bpsc', 'uppsc', 'civil judge', 'judicial', 'rpsc', 'mppsc']):
        return [
            "Stage 1: Preliminary Examination (Objective Type Screening Test)",
            "Stage 2: Main Written Examination (Descriptive / Subjective Papers)",
            "Stage 3: Personality Test & Viva-Voce Interview",
            "Stage 4: Document Verification & Medical Examination"
        ]

    if any(k in full for k in ['bank', 'ibps', 'sbi', 'pnb', 'rbi', 'nabard', 'lic', 'niacl']):
        if 'po' in full or 'officer' in full:
            return [
                "Stage 1: Preliminary Online Examination (Speed & Accuracy Test)",
                "Stage 2: Main Online Examination + Descriptive English Test",
                "Stage 3: Psychometric Test & Group Discussion / Interview",
                "Stage 4: Document Verification & Provisional Allotment"
            ]
        else:
            return [
                "Stage 1: Preliminary Online Examination",
                "Stage 2: Main Online Examination",
                "Stage 3: Local Language Proficiency Test (LPT - State Specific)",
                "Stage 4: Document Verification & Biometric Verification"
            ]

    if any(k in full for k in ['safai karmchari', 'driver', 'peon', 'group d', 'tradesman', 'attendant']):
        if 'driver' in full:
            return [
                "Stage 1: Written Test / Traffic Rules & Vehicle Maintenance Exam",
                "Stage 2: Practical Driving Skill Test on Light/Heavy Commercial Vehicles",
                "Stage 3: Document Verification & Medical Fitness Test"
            ]
        else:
            return [
                "Stage 1: Screening of Applications / Merit List based on Basic Qualifications",
                "Stage 2: Practical Trade Test / Work Assessment (Sanitation / Trade Knowledge)",
                "Stage 3: Document Verification & Character Certificate Verification",
                "Stage 4: Final Selection List & Medical Fitness Test"
            ]

    return [
        "Stage 1: Computer Based Test (CBT) / Written Examination",
        "Stage 2: Skill Test / Typing Test / Practical Assessment (if prescribed for post)",
        "Stage 3: Document Verification (Original Educational & Category Certificates)",
        "Stage 4: Pre-Employment Medical Examination as per Department Rules"
    ]

def get_how_to_apply(job):
    title = (job.get('title') or '').lower()
    org = (job.get('organization') or job.get('org') or '').lower()
    full = f"{title} {org}"

    # 0. Entrance & Admissions (NTA JEE, NEET, CUET)
    if any(k in full for k in ['jee', 'neet', 'cuet', 'nta', 'entrance', 'admission']):
        return [
            "Visit the official testing authority portal (e.g. jeemain.nta.nic.in / nta.ac.in).",
            "Click on 'New Candidate Registration' and authenticate via DigiLocker or Aadhaar Number.",
            "Fill in candidate profile, academic details, and select desired Paper(s) & Exam City choices.",
            "Upload recent passport photograph (with 80% face visible) and signature in specified formats.",
            "Pay the examination fee online via Debit Card, Credit Card, Net Banking, or UPI.",
            "Review the final application preview and click Submit.",
            "Download and safely print the Confirmation Page for JoSAA/CSAB counselling."
        ]

    # 1. UPSSSC & UPPSC (Uttar Pradesh) - Check before generic SSC!
    if 'upsssc' in full or 'uppsc' in full:
        return [
            "Visit the official portal (upsssc.gov.in or uppsc.up.nic.in).",
            "Authenticate using your UPSSSC PET Registration Number via OTP or Personal Details (for UPSSSC posts).",
            "Verify pre-populated demographic data and enter additional post-specific qualifications.",
            "Upload recent passport-size photograph, signature, and domicile/caste certificates if claiming reservation.",
            "Pay the online processing fee / application fee through SBI e-Pay or debit/credit card/UPI.",
            "Check all entered details in preview mode and click final Submit.",
            "Download and print the completed application acknowledgment receipt."
        ]

    # 2. Railways (RRB)
    if 'rrb' in full or 'railway' in full or 'ntpc' in full:
        return [
            "Visit the centralized Railway Recruitment Board portal (rrbapply.gov.in).",
            "Create an account or login using your registered Mobile Number and Email ID with Aadhaar Authentication.",
            "Fill in personal, educational, and community reservation details carefully.",
            "Choose your designated Railway Recruitment Board (RRB zone) — note that RRB choice cannot be altered later.",
            "Upload recent color photograph with white background and clear signature.",
            "Pay the examination fee (₹500 for UR/OBC with ₹400 refund on appearing in CBT-1; ₹250 for reserved categories with full refund).",
            "Submit the form and preserve your Registration Number and printout securely."
        ]

    # 3. SSC (Staff Selection Commission)
    if 'ssc' in full:
        return [
            "Visit the official Staff Selection Commission portal (ssc.gov.in).",
            "Complete One-Time Registration (OTR) with personal details and Aadhaar number.",
            "Capture Live Photograph using the official 'mySSC' mobile application or desktop webcam.",
            "Upload scanned signature in specified format (10 to 20 KB in JPEG format).",
            "Select examination center preferences within your chosen SSC region.",
            "Pay the online application fee of ₹100 (Exempted for Women, SC, ST, and PwD candidates).",
            "Submit the application and download the final application preview PDF for future reference."
        ]

    if 'bpsc' in full or 'bihar' in full:
        return [
            "Access the official Bihar commission portal (onlinebpsc.bihar.gov.in).",
            "Complete OTR registration and generate candidate login credentials.",
            "Login to the candidate dashboard and select the active advertisement link.",
            "Enter educational qualifications, marks percentages, and Bihar domicile reservation details.",
            "Upload scanned documents, photo, and Hindi + English signatures as per official pixel dimensions.",
            "Pay the requisite application fee via Net Banking or UPI.",
            "Review the summary sheet, submit finally, and print out two copies of the application form."
        ]

    if any(k in full for k in ['ibps', 'sbi', 'bank', 'pnb', 'rbi']):
        return [
            "Open the official recruitment link on ibps.in or sbi.co.in/careers.",
            "Click on 'Click here for New Registration' and enter your basic contact info.",
            "Upload passport photograph (20-50 KB) and signature (10-20 KB) in clear resolution.",
            "Upload Left Thumb Impression (LTI) and Hand-Written Declaration as per official notification wording.",
            "Fill in educational qualifications, work experience, and state/circle bank preferences.",
            "Preview entire application carefully as no changes are permitted after final submission.",
            "Pay the application fee online through integrated payment gateway and save the fee e-receipt."
        ]

    if any(k in full for k in ['police', 'cisf', 'crpf', 'bsf', 'itbp', 'army', 'navy', 'air force', 'agniveer', 'assam rifles']):
        return [
            "Visit the official recruitment portal of the department.",
            "Register with your mobile number, email, and 10th certificate roll number.",
            "Fill in physical measurements (Height, Chest), category, and domicile state accurately.",
            "Upload required documents: 10th/12th marksheet, category certificate, and clear photograph.",
            "Select nearest physical test (PST/PET) center preference if applicable.",
            "Pay the prescribed examination fee online.",
            "Submit the application and print the admit card/registration confirmation slip."
        ]

    org_name = job.get('organization') or job.get('org') or 'official recruiting body'
    return [
        f"Visit the official portal link of {clean_text(org_name)} provided in the links table below.",
        "Read the official advertisement notification thoroughly to ensure eligibility criteria.",
        "Register as a new user with valid Mobile Number and Email ID to obtain Application Number.",
        "Fill in personal details, educational qualifications, communication address, and category details.",
        "Upload scanned copy of recent photograph, signature, and relevant academic/caste certificates.",
        "Pay the applicable examination fee through Net Banking, Debit/Credit Card, or UPI gateway.",
        "Verify all entered details in the Application Preview before final submission.",
        "Take a printout of the submitted application form and fee payment receipt for future selection stages."
    ]

# Extract Best PDF & Action Links
def extract_action_links(job):
    imp = job.get('important_links', {})
    all_l = job.get('all_links', [])
    raw_links = job.get('links', {})
    
    apply_url = job.get('apply_url')
    notif_pdf = None
    result_url = None
    admit_url = None
    answer_url = None
    portal_url = None
    all_valid_links = []

    # Flatten all candidate links from all possible formats
    all_candidates = []
    if isinstance(imp, dict):
        for k, items in imp.items():
            if isinstance(items, list):
                for it in items:
                    all_candidates.append((k, it))
            elif isinstance(items, str):
                all_candidates.append((k, {'label': k, 'url': items, 'text': 'Click Here'}))
    if isinstance(all_l, list):
        for it in all_l:
            if isinstance(it, dict):
                all_candidates.append(('all', it))
    if isinstance(raw_links, dict):
        for k, v in raw_links.items():
            if isinstance(v, str):
                all_candidates.append(('links', {'label': k, 'url': v, 'text': 'Click Here'}))
            elif isinstance(v, dict):
                all_candidates.append(('links', v))
    elif isinstance(raw_links, list):
        for it in raw_links:
            if isinstance(it, dict):
                all_candidates.append(('links', it))

    # Also check direct job['apply_url']
    if apply_url and not any(it.get('url') == apply_url for _, it in all_candidates if isinstance(it, dict)):
        all_candidates.append(('apply', {'label': 'Apply Online', 'url': apply_url, 'text': 'Apply Online Portal'}))

    # Promotional / competitor spam link keywords
    promo_unwanted = ['telegram', 'whatsapp', 'play.google', 'apple.com', 'resizer', 'compress', 'age calculator', 'typing-test', 'youtube', 'facebook', 'twitter', 'instagram', 'sarkariresult', 'sarkariresults', 'sarkariexam', 'sarkari-result', 'sarkarinaukri']

    if apply_url and any(c in apply_url.lower() for c in ['sarkariresult', 'sarkariresults', 'sarkariexam', 'sarkari-result', 'sarkarinaukri']):
        apply_url = None

    for bucket, it in all_candidates:
        if not isinstance(it, dict): continue
        u = it.get('url', '').strip()
        if not u: continue
        lbl = it.get('label') or it.get('name') or bucket.replace('_', ' ').title()
        is_pdf = it.get('is_pdf') or 'pdf' in u.lower() or u.lower().endswith('.pdf')
        txt = it.get('text') or ('Download PDF' if is_pdf else 'Click Here')
        u_lower = u.lower()
        lbl_txt = f"{lbl} {txt}".lower()
        parsed_path = urlparse(u_lower).path

        # Filter promotional spam & competitor links (keep genuine document PDFs)
        if any(w in (lbl_txt + ' ' + u_lower) for w in promo_unwanted):
            if not is_pdf:
                continue

        # Strictly skip ANY competitor portal domain (unless it's a notification PDF document)
        if any(c in u_lower for c in ['sarkariresult', 'sarkariresults', 'sarkariexam', 'sarkari-result', 'sarkarinaukri']):
            if not is_pdf:
                continue

        clean_lbl = clean_text(lbl or bucket.replace('_', ' ').title())
        clean_txt = clean_text(txt or ('Download PDF' if is_pdf else 'Click Here'))

        link_obj = {
            'label': clean_lbl,
            'text': clean_txt,
            'url': u,
            'is_pdf': is_pdf
        }
        if not any(x['url'] == u for x in all_valid_links):
            all_valid_links.append(link_obj)

        # Detect specific buttons strictly from labels/paths (NEVER the domain name)
        if not apply_url and ('apply' in lbl_txt or 'registration' in lbl_txt or 'otr' in lbl_txt or 'apply' in parsed_path):
            if not is_pdf:
                apply_url = u

        if not notif_pdf:
            if (is_pdf and (re.search(r'\b(notification|advt|advertisement|notice|vacancy|date|corrigendum)\b', lbl_txt) or any(w in parsed_path for w in ['notif', 'notice', 'advt']))) or ('notification' in lbl_txt or 'notice' in lbl_txt or 'advt' in lbl_txt):
                notif_pdf = u

        if not admit_url and (re.search(r'\b(admit card|hall ticket|call letter|exam city)\b', lbl_txt) or 'admit' in parsed_path):
            admit_url = u

        if not result_url and (re.search(r'\b(result|marks|scorecard|score card|merit list|cut off)\b', lbl_txt) or re.search(r'/(result|marks|scorecard)/', parsed_path)):
            result_url = u

        if not answer_url and (re.search(r'\b(answer key|ans key|response sheet|objection)\b', lbl_txt) or 'anskey' in parsed_path):
            answer_url = u

        if not portal_url and ('official website' in lbl_txt or 'portal' in lbl_txt or '.gov.in' in u_lower or '.nic.in' in u_lower):
            if not is_pdf:
                portal_url = u

    # Dedicated Link Buckets for Category-Specific Buttons
    result_links = []
    admit_links = []
    answer_links = []

    # Priority 1: Direct from job['important_links']
    imp_links = job.get('important_links') or {}
    for r in imp_links.get('download_result', []):
        if isinstance(r, dict) and r.get('url'):
            u = r.get('url').strip()
            if u and not any(x['url'] == u for x in result_links) and not any(c in u.lower() for c in ['sarkariresult', 'sarkariexam']):
                result_links.append({'label': clean_text(r.get('label') or 'Download Result'), 'url': u})

    for a in imp_links.get('download_admit_card', []):
        if isinstance(a, dict) and a.get('url'):
            u = a.get('url').strip()
            if u and not any(x['url'] == u for x in admit_links) and not any(c in u.lower() for c in ['sarkariresult', 'sarkariexam']):
                admit_links.append({'label': clean_text(a.get('label') or 'Download Admit Card'), 'url': u})

    for ans in imp_links.get('download_answer_key', []):
        if isinstance(ans, dict) and ans.get('url'):
            u = ans.get('url').strip()
            if u and not any(x['url'] == u for x in answer_links) and not any(c in u.lower() for c in ['sarkariresult', 'sarkariexam']):
                answer_links.append({'label': clean_text(ans.get('label') or 'Download Answer Key'), 'url': u})

    # Priority 2: From all_valid_links matching keywords
    for it in all_valid_links:
        u = it['url']
        lbl = it['label'].lower()
        if any(w in lbl for w in ['result', 'marks', 'score card', 'scorecard', 'merit list', 'cut off', 'cutoff']):
            if not any(x['url'] == u for x in result_links):
                result_links.append({'label': it['label'], 'url': u})
        elif any(w in lbl for w in ['admit card', 'hall ticket', 'call letter', 'exam city']):
            if not any(x['url'] == u for x in admit_links):
                admit_links.append({'label': it['label'], 'url': u})
        elif any(w in lbl for w in ['answer key', 'ans key', 'response sheet', 'objection']):
            if not any(x['url'] == u for x in answer_links):
                answer_links.append({'label': it['label'], 'url': u})

    if result_links and not result_url:
        result_url = result_links[0]['url']
    if admit_links and not admit_url:
        admit_url = admit_links[0]['url']
    if answer_links and not answer_url:
        answer_url = answer_links[0]['url']

    # Fallback for notif_pdf: first PDF found or first link with notice
    if not notif_pdf:
        for it in all_valid_links:
            # Make sure notif_pdf does not steal the result link
            if result_url and it['url'] == result_url:
                continue
            if it['is_pdf'] or 'notice' in it['label'].lower() or 'notification' in it['label'].lower():
                notif_pdf = it['url']
                break

    # Fallback for portal_url: first .gov.in link or official website
    if not portal_url:
        for it in all_valid_links:
            if '.gov.in' in it['url'] or '.nic.in' in it['url'] or 'official' in it['label'].lower():
                portal_url = it['url']
                break

    return apply_url, notif_pdf, result_url, admit_url, answer_url, portal_url, all_valid_links, result_links, admit_links, answer_links


# Build Clean Vacancy Tables
def build_vacancy_tables(job):
    vacancies_raw = job.get('vacancies', [])
    vac_details = job.get('vacancy_details', [])
    vac_count = clean_text(job.get('total_vacancies') or job.get('vac') or 'Multiple Posts')

    post_rows = []
    zone_rows = []

    skip_words = ['name of post', 'post date', 'important dates', 'short information', 'how to fill', 'click here']

    # 0. Check custom structured subject_vacancies / vacancy_overview
    if job.get('subject_vacancies') and job.get('vacancy_overview'):
        overview = job['vacancy_overview']
        subjects = job['subject_vacancies']
        
        overview_rows = ""
        for o in overview:
            overview_rows += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-3.5 px-4 text-xs font-bold text-neutral-900 align-top">{o['post_name']}</td>
                <td class="py-3.5 px-4 text-xs font-black text-blue-700 whitespace-nowrap align-top text-center font-mono">{o['total']:,}</td>
                <td class="py-3.5 px-4 text-xs text-neutral-600 leading-relaxed align-top">{o.get('eligibility', 'Check Notification')}</td>
            </tr>
            """
            
        subj_rows = ""
        for s in subjects:
            wing_color = "text-rose-700" if s.get('wing') == 'Balika' else "text-blue-700"
            subj_rows += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-2.5 px-3 sm:px-4 text-xs font-bold text-neutral-900">{s.get('subject')}</td>
                <td class="py-2 px-3 text-xs font-semibold {wing_color}">{s.get('wing')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('ur', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('ews', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('obc', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('sc', '-')}</td>
                <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono">{s.get('st', '-')}</td>
                <td class="py-2 px-3 text-xs font-bold text-center font-mono {wing_color} bg-neutral-50/50">{s.get('total', 0):,}</td>
            </tr>
            """

        return f"""
        <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6">
            <table class="w-full text-left border-collapse min-w-[600px]">
                <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                    <tr>
                        <th class="py-3 px-4">Post Name</th>
                        <th class="py-3 px-4 text-center">Total Vacancies</th>
                        <th class="py-3 px-4">Eligibility &amp; Qualification Criteria</th>
                    </tr>
                </thead>
                <tbody>{overview_rows}</tbody>
            </table>
        </div>
        <div class="mt-6 mb-6">
            <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-neutral-900 mb-2">Subject-Wise &amp; Category-Wise Vacancy Breakdown</h3>
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs">
                <table class="w-full text-left border-collapse min-w-[680px]">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-2.5 px-3 sm:px-4">Subject Name</th>
                            <th class="py-2.5 px-3">Wing</th>
                            <th class="py-2.5 px-2.5 text-center">UR</th>
                            <th class="py-2.5 px-2.5 text-center">EWS</th>
                            <th class="py-2.5 px-2.5 text-center">OBC</th>
                            <th class="py-2.5 px-2.5 text-center">SC</th>
                            <th class="py-2.5 px-2.5 text-center">ST</th>
                            <th class="py-2.5 px-3 text-center font-black text-neutral-900">Total</th>
                        </tr>
                    </thead>
                    <tbody>{subj_rows}</tbody>
                </table>
            </div>
        </div>
        """

    # 1. Check vacancy_details (list of dicts)
    if isinstance(vac_details, list):
        for item in vac_details:
            if isinstance(item, dict):
                post = item.get('post_name') or item.get('post') or item.get('name') or clean_text(job.get('title'))
                seats = str(item.get('total') or item.get('seats') or item.get('vacancies') or vac_count)
                elig = item.get('eligibility') or item.get('qualification') or job.get('eligibility') or 'Refer to Notification'
                if not is_invalid_vacancy(post, seats, elig):
                    post_rows.append({
                        'post': clean_text(post),
                        'seats': clean_text(seats),
                        'elig': clean_text(elig)
                    })

    # 2. Check vacancies (list of lists) if not already populated from vacancy_details
    if not post_rows and isinstance(vacancies_raw, list):
        for r in vacancies_raw:
            if not isinstance(r, list) or len(r) == 0:
                continue
            first_col = str(r[0]).strip().lower()
            if any(w in first_col for w in skip_words):
                continue
            
            # Skip raw merged text blob row (len > 10 or very long string)
            if len(r) > 10 or len(str(r[0])) > 100:
                continue

            if len(r) == 7: # RRB Zone wise row: [RRB Name, UR, OBC, EWS, SC, ST, Total]
                zone_rows.append([clean_text(x) for x in r])
            elif len(r) >= 3:
                if not is_invalid_vacancy(r[0], r[1], r[2]):
                    post_rows.append({
                        'post': clean_text(r[0]),
                        'seats': clean_text(r[1]),
                        'elig': clean_text(r[2])
                    })
            elif len(r) == 2:
                r1_lower = str(r[1]).lower()
                if any(w in r1_lower for w in ['degree', 'diploma', 'pass', '10th', '12th', 'b.ed', 'graduate', 'marks', 'eligibility', 'master', 'qualification']):
                    if not is_invalid_vacancy(r[0], vac_count, r[1]):
                        post_rows.append({
                            'post': clean_text(r[0]),
                            'seats': clean_text(vac_count),
                            'elig': clean_text(r[1])
                        })
                else:
                    if not is_invalid_vacancy(r[0], r[1], ''):
                        post_rows.append({
                            'post': clean_text(r[0]),
                            'seats': clean_text(r[1]),
                            'elig': 'Refer to Notification'
                        })
            elif len(r) == 1:
                r0_str = clean_text(r[0])
                r0_lower = r0_str.lower()
                if any(w in r0_lower for w in ['passed', 'appearing', '10th', '12th', 'class 12', 'degree', 'diploma', 'graduate', 'marks', 'qualification', 'eligibility', 'b.tech', 'be', 'b.arch', 'intermediate']):
                    post_rows.append({
                        'post': clean_text(job.get('short_title') or job.get('title') or 'Course / Eligibility Criteria'),
                        'seats': clean_text(vac_count),
                        'elig': r0_str
                    })

    # 3. Fallback: If no post_rows yet, generate clean fallback entry
    if not post_rows:
        fallback_name = clean_text(job.get('short_title') or job.get('title') or 'Recruitment Notification')
        fallback_elig = clean_text(job.get('eligibility') or '')
        if not fallback_elig or any(generic in fallback_elig.lower() for generic in ['refer to notification', 'check notification', 'read official notification']):
            fallback_elig = derive_smart_eligibility(job.get('title', ''), fallback_name, job.get('short_info', ''), job.get('qualification', ''))
        post_rows.append({
            'post': fallback_name,
            'seats': clean_text(vac_count),
            'elig': fallback_elig
        })

    output_html = ""

    # 1. Post-wise Table
    if post_rows:
        cat_id_check = clean_text((job.get('category_id') or job.get('cat') or '')).lower()
        title_check = clean_text(job.get('title') or '').lower()

        is_docs = (cat_id_check == 'documents') or any(k in title_check for k in ['certificate', 'scholarship', 'aadhar', 'pan card', 'voter', 'dakhil', 'mutation', 'otr'])
        is_adm = ('admission' in cat_id_check) or any(k in title_check for k in ['entrance', 'admission', 'counseling', 'jee', 'net', 'clat', 'deled', 'polytechnic'])
        is_syl = (cat_id_check == 'syllabus') or ('syllabus' in title_check)

        if is_docs:
            th_col1 = "Service / Document Name"
            th_col2 = "Service Status"
            th_col3 = "Required Documents & Eligibility Criteria"
        elif is_adm:
            th_col1 = "Course / Entrance Exam"
            th_col2 = "Intake / Seats"
            th_col3 = "Eligibility & Educational Qualification"
        elif is_syl:
            th_col1 = "Exam / Subject Name"
            th_col2 = "Scheme / Pattern"
            th_col3 = "Syllabus Details & Question Structure"
        else:
            th_col1 = "Post Name"
            th_col2 = "Total Vacancies"
            th_col3 = "Eligibility &amp; Qualification"

        rows_str = ""
        for p in post_rows:
            seats_val = clean_text(p['seats'])
            if not seats_val or any(inv in seats_val.lower() for inv in ['not available', 'n/a', 'na', 'check notification', 'refer to notification', 'none']):
                if is_docs:
                    seats_val = "Active Online Service"
                elif is_adm:
                    seats_val = "Entrance Exam / Intake"
                elif is_syl:
                    seats_val = "Official Exam Pattern PDF"
                elif any(k in title_check for k in ['ecce', 'outsourc', 'samvida']):
                    seats_val = "Contractual Samvida Posts"
                else:
                    m_p = re.search(r'\(?\s*([\d,]+)\s*(?:posts?|vacancies|seats|positions?)\s*\)?', title_check, re.I)
                    seats_val = f"{m_p.group(1)} Posts" if m_p else "Multiple Posts"
            nowrap_class = "whitespace-nowrap" if len(seats_val) < 25 else "leading-relaxed"
            raw_elig = str(p.get('elig', '')).strip()
            is_empty_e = not raw_elig or set(raw_elig).issubset({'-', '—', '–', '.', ' ', ',', '_'}) or raw_elig.lower() in ['n/a', 'na', 'none', 'null']
            elig_val = clean_text(raw_elig)
            if is_empty_e or any(generic in elig_val.lower() for generic in ['refer to notification', 'check notification', 'read official notification', 'refer notification', 'bachelor degree / relevant qualification in related stream']):
                elig_val = derive_smart_eligibility(job.get('title', ''), p['post'], job.get('short_info', ''), job.get('qualification', ''))
            
            # Format line breaks cleanly for physical and educational criteria
            formatted_elig = elig_val.replace('\n', '<br>')
            rows_str += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-3 px-4 text-xs font-bold text-neutral-900 align-top">{p['post']}</td>
                <td class="py-3 px-4 text-xs font-bold text-blue-700 {nowrap_class} align-top">{seats_val}</td>
                <td class="py-3 px-4 text-xs text-neutral-600 leading-relaxed align-top">{formatted_elig}</td>
            </tr>
            """
        output_html += f"""
        <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6">
            <table class="w-full text-left border-collapse">
                <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                    <tr>
                        <th class="py-3 px-4">{th_col1}</th>
                        <th class="py-3 px-4">{th_col2}</th>
                        <th class="py-3 px-4">{th_col3}</th>
                    </tr>
                </thead>
                <tbody>{rows_str}</tbody>
            </table>
        </div>
        """

    # 1.5 Category-Wise Breakdown Tables from category_wise_vacancies
    cat_vacancies = job.get('category_wise_vacancies', [])
    if cat_vacancies and isinstance(cat_vacancies, list):
        current_header = []
        current_rows = []
        batch_tables = []
        for row in cat_vacancies:
            if not isinstance(row, list) or len(row) < 3:
                continue
            row_lower = [str(c).lower().strip() for c in row]
            if any(k in row_lower for k in ['post name', 'name of post', 'category', 'cadre', 'trade']) and any(k in row_lower for k in ['total', 'ur', 'sc', 'st', 'obc']):
                if current_header and current_rows:
                    batch_tables.append((current_header, current_rows))
                current_header = row
                current_rows = []
            else:
                if not current_header:
                    current_header = ['Post Name', 'UR', 'EWS', 'OBC', 'SC', 'ST', 'Total']
                current_rows.append(row)
        if current_header and current_rows:
            batch_tables.append((current_header, current_rows))

        for b_idx, (b_hdr, b_rows) in enumerate(batch_tables):
            hdr_cells = "".join([f'<th class="py-2.5 px-3 text-center first:text-left last:font-black last:text-neutral-900">{clean_text(h)}</th>' for h in b_hdr])
            rows_html = ""
            for r in b_rows:
                cells_html = "".join([f'<td class="py-2 px-3 text-xs text-center first:text-left first:font-bold first:text-neutral-900 last:font-bold last:text-blue-700">{clean_text(c)}</td>' for c in r])
                rows_html += f'<tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">{cells_html}</tr>\n'

            batch_title = f"Category-Wise Post Details (Batch {b_idx + 1})" if len(batch_tables) > 1 else "Category-Wise Vacancy Breakdown"
            output_html += f"""
            <div class="mt-6 mb-6">
                <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-neutral-900 mb-2 flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                    {batch_title}
                </h3>
                <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs">
                    <table class="w-full text-left border-collapse min-w-[620px]">
                        <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                            <tr>{hdr_cells}</tr>
                        </thead>
                        <tbody>{rows_html}</tbody>
                    </table>
                </div>
            </div>
            """

    # 2. Zone/Category-wise Table (e.g. for RRB NTPC, SSC GD)
    if zone_rows:
        rows_str = ""
        for z in zone_rows:
            rows_str += f"""
            <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                <td class="py-2.5 px-3 text-xs font-bold text-neutral-900">{z[0]}</td>
                <td class="py-2.5 px-3 text-xs text-neutral-700 text-center">{z[1]}</td>
                <td class="py-2.5 px-3 text-xs text-neutral-700 text-center">{z[2]}</td>
                <td class="py-2.5 px-3 text-xs text-neutral-700 text-center">{z[3]}</td>
                <td class="py-2.5 px-3 text-xs text-neutral-700 text-center">{z[4]}</td>
                <td class="py-2.5 px-3 text-xs text-neutral-700 text-center">{z[5]}</td>
                <td class="py-2.5 px-3 text-xs font-bold text-blue-700 text-center">{z[6]}</td>
            </tr>
            """
        output_html += f"""
        <div class="mt-4">
            <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-600 mb-2">Zone &amp; Category Wise Seat Distribution</h3>
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-2.5 px-3">Board / Zone</th>
                            <th class="py-2.5 px-3 text-center">UR</th>
                            <th class="py-2.5 px-3 text-center">OBC</th>
                            <th class="py-2.5 px-3 text-center">EWS</th>
                            <th class="py-2.5 px-3 text-center">SC</th>
                            <th class="py-2.5 px-3 text-center">ST</th>
                            <th class="py-2.5 px-3 text-center font-black text-neutral-900">Total</th>
                        </tr>
                    </thead>
                    <tbody>{rows_str}</tbody>
                </table>
            </div>
        </div>
        """

    if not output_html:
        output_html = f"""
        <div class="p-6 bg-white border border-neutral-200 rounded-2xl text-center shadow-xs">
            <p class="text-sm font-bold text-neutral-800">Total Announced Vacancies: {vac_count}</p>
            <p class="text-neutral-400 text-xs mt-1">Please refer to the official notification document below for detailed sub-category breakdown.</p>
        </div>
        """

    return output_html

# Render Post Dedicated Page
def render_post_page(job):
    slug = job.get('slug') or job.get('id')
    d_date, d_str, is_expired = extract_deadline(job)
    if is_expired is None:
        is_expired = job.get('is_expired', False)
    title = clean_text(job.get('title') or job.get('short_title') or 'Recruitment Notification')
    org = clean_text(job.get('organization') or job.get('org') or 'Government of India')
    cat = clean_text((job.get('category_id') or job.get('cat') or 'GOVT').upper())
    post_date = clean_text(job.get('post_date') or 'Recent')
    vac = clean_text(job.get('total_vacancies') or 'Multiple Posts')
    status = clean_text(job.get('status') or 'Active')

    # Resolve generic organization or vacancies
    if not org or org in ['Official Conducting Body', 'Government of India', 'EMPTY', 'N/A', 'Not Available', 'None'] or org.endswith('Recruitment 2026') or org.endswith('Online Form 2026'):
        res_org, res_vac, _ = resolve_org_and_meta(slug, title, cat, org, vac, '')
        if res_org:
            org = res_org
        if res_vac and (not vac or any(inv in vac.lower() for inv in ['not available', 'n/a', 'na', 'check notification', 'refer to notification', 'none', 'multiple posts'])):
            vac = res_vac

    cat_id_l = (job.get('category_id') or job.get('cat') or '').lower()
    title_l = title.lower()
    if cat_id_l == 'documents' or any(k in title_l for k in ['certificate', 'scholarship', 'aadhar', 'pan card', 'voter', 'dakhil', 'mutation', 'otr']):
        vac_badge_html = '<span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Citizen Service: Active Online</span>'
    elif 'admission' in cat_id_l or any(k in title_l for k in ['entrance', 'admission', 'counseling', 'jee', 'net', 'clat', 'deled', 'polytechnic']):
        adm_val = vac if vac and 'post' not in vac.lower() and 'available' not in vac.lower() else '2026-27 Intake'
        vac_badge_html = f'<span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Admissions: {adm_val}</span>'
    elif cat_id_l == 'syllabus' or 'syllabus' in title_l:
        vac_badge_html = '<span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Exam Scheme: Official Syllabus PDF</span>'
    elif any(k in title_l for k in ['ecce', 'outsourc', 'samvida']):
        vac_badge_html = f'<span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Contractual Posts: {vac}</span>'
    else:
        vac_badge_html = f'<span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Total Posts: {vac}</span>' 
    short_info = clean_text(job.get('short_info') or '')
    logo_svg = get_svg_logo(job.get('category_id') or job.get('cat'), job.get('title'))

    apply_url, notif_pdf, result_url, admit_url, answer_url, portal_url, all_valid_links, result_links, admit_links, answer_links = extract_action_links(job)

    # Category-Specific Smart Action Buttons Hierarchy
    cat_id = clean_text(job.get('category_id') or job.get('cat') or '').lower()
    title_lower = clean_text(job.get('title') or '').lower()

    is_result_post = (cat_id == 'results') or ('result' in title_lower and 'admit' not in title_lower) or any(w in title_lower for w in ['final result', 'result declared', 'exam result', 'score card', 'merit list', 'marks'])
    is_admit_post = (cat_id == 'admit_cards') or ('admit' in title_lower) or ('hall ticket' in title_lower) or ('call letter' in title_lower) or ('exam city' in title_lower)
    is_answer_post = (cat_id == 'answer_keys') or ('answer key' in title_lower) or any(w in title_lower for w in ['response sheet', 'objection link'])
    is_syllabus_post = (cat_id == 'syllabus') or ('syllabus' in title_lower)

    # Accurate Status and Badge Styling
    if is_result_post:
        status = 'Result Declared'
        status_badge_class = 'bg-blue-50 text-blue-700 border-blue-200'
    elif is_admit_post:
        status = 'Admit Card Released'
        status_badge_class = 'bg-indigo-50 text-indigo-700 border-indigo-200'
    elif is_answer_post:
        status = 'Answer Key Released'
        status_badge_class = 'bg-cyan-50 text-cyan-700 border-cyan-200'
    elif is_expired:
        status = 'Application Closed'
        status_badge_class = 'bg-amber-50 text-amber-800 border-amber-200'
    else:
        if status.lower() in ['application closed', 'closed', 'expired']:
            status = 'Application Closed'
            status_badge_class = 'bg-amber-50 text-amber-800 border-amber-200'
        else:
            status = 'Application Open'
            status_badge_class = 'bg-emerald-50 text-emerald-700 border-emerald-200'

    # Category-Appropriate Advisory Banner
    if is_result_post:
        banner_html = '''
        <div class="p-4 bg-blue-50 border border-blue-200 rounded-2xl text-xs sm:text-sm text-blue-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">🎉</span>
            <div>
                <strong class="font-bold">Examination Result Declared:</strong> 
                The official recruitment board has announced the exam result / scorecard. Candidates can check their scores, download merit list, and view cutoff marks using the direct links below.
            </div>
        </div>
        '''
    elif is_admit_post:
        banner_html = '''
        <div class="p-4 bg-indigo-50 border border-indigo-200 rounded-2xl text-xs sm:text-sm text-indigo-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">🎫</span>
            <div>
                <strong class="font-bold">Admit Card / Hall Ticket Released:</strong> 
                The official examination hall ticket is now active for download. Candidates must print their admit card and verify their exam date, shift timings, and exam center details.
            </div>
        </div>
        '''
    elif is_answer_post:
        banner_html = '''
        <div class="p-4 bg-cyan-50 border border-cyan-200 rounded-2xl text-xs sm:text-sm text-cyan-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">📝</span>
            <div>
                <strong class="font-bold">Answer Key &amp; Objection Window Live:</strong> 
                The official question paper, answer key, and candidate response sheet have been released. Candidates can verify answers and submit online objections if applicable.
            </div>
        </div>
        '''
    elif is_syllabus_post:
        banner_html = '''
        <div class="p-4 bg-purple-50 border border-purple-200 rounded-2xl text-xs sm:text-sm text-purple-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">📚</span>
            <div>
                <strong class="font-bold">Official Syllabus &amp; Exam Pattern:</strong> 
                The complete scheme of examination, subject-wise topics, and marks distribution are provided below for candidate preparation.
            </div>
        </div>
        '''
    elif is_expired:
        banner_html = '''
        <div class="p-4 bg-amber-50 border border-amber-200 rounded-2xl text-xs sm:text-sm text-amber-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">⚠️</span>
            <div>
                <strong class="font-bold">Application Window Closed / Expired:</strong> 
                The online application deadline for this notification has passed. This record is preserved for candidate reference, exam dates, admit cards, and result verification.
            </div>
        </div>
        '''
    else:
        banner_html = '''
        <div class="p-4 bg-emerald-50 border border-emerald-200 rounded-2xl text-xs sm:text-sm text-emerald-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">✅</span>
            <div>
                <strong class="font-bold">Application Window Active:</strong> 
                Online applications are currently being accepted. Candidates are advised to submit forms well before the closing date.
            </div>
        </div>
        '''

    action_btns_html = ""

    if is_result_post:
        # RESULTS POST: Show prominent Result Download Button(s) First! Never show expired apply/admit buttons.
        target_results = result_links if result_links else ([{'label': 'Download Result', 'url': result_url}] if result_url else [])
        for r_link in target_results[:3]:
            r_url = r_link.get('url') if isinstance(r_link, dict) else r_link
            r_lbl = r_link.get('label') if isinstance(r_link, dict) else 'Check / Download Result'
            action_btns_html += f"""
            <a href="{r_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-6 py-3 rounded-xl font-black text-xs sm:text-sm text-white bg-emerald-600 hover:bg-emerald-700 shadow-md hover:shadow-lg transition-all hover:scale-[1.02]">
                <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                {r_lbl}
            </a>
            """
        if notif_pdf and notif_pdf != result_url:
            action_btns_html += f"""
            <a href="{notif_pdf}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-700 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                Result Notice / Cutoff
            </a>
            """
        if portal_url:
            action_btns_html += f"""
            <a href="{portal_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"/></svg>
                Official Website
            </a>
            """

    elif is_admit_post:
        # ADMIT CARD POST: Show prominent Admit Card Download Button(s) First!
        target_admits = admit_links if admit_links else ([{'label': 'Download Admit Card', 'url': admit_url}] if admit_url else [])
        for a_link in target_admits[:3]:
            a_url = a_link.get('url') if isinstance(a_link, dict) else a_link
            a_lbl = a_link.get('label') if isinstance(a_link, dict) else 'Download Admit Card'
            action_btns_html += f"""
            <a href="{a_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-6 py-3 rounded-xl font-black text-xs sm:text-sm text-white bg-indigo-600 hover:bg-indigo-700 shadow-md hover:shadow-lg transition-all hover:scale-[1.02]">
                <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 5v2m0 4v2m0 4v2M5 5a2 2 0 00-2 2v3a2 2 0 110 4v3a2 2 0 002 2h14a2 2 0 002-2v-3a2 2 0 110-4V7a2 2 0 00-2-2H5z"/></svg>
                {a_lbl}
            </a>
            """
        if notif_pdf and notif_pdf != admit_url:
            action_btns_html += f"""
            <a href="{notif_pdf}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-700 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                Exam City / Date Notice
            </a>
            """
        if portal_url:
            action_btns_html += f"""
            <a href="{portal_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                Official Website
            </a>
            """

    elif is_answer_post:
        # ANSWER KEY POST: Show Answer Key Button(s) First!
        target_answers = answer_links if answer_links else ([{'label': 'Download Answer Key', 'url': answer_url}] if answer_url else [])
        for ans_link in target_answers[:3]:
            ans_url = ans_link.get('url') if isinstance(ans_link, dict) else ans_link
            ans_lbl = ans_link.get('label') if isinstance(ans_link, dict) else 'Download Answer Key'
            action_btns_html += f"""
            <a href="{ans_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-6 py-3 rounded-xl font-black text-xs sm:text-sm text-white bg-amber-600 hover:bg-amber-700 shadow-md hover:shadow-lg transition-all hover:scale-[1.02]">
                <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 7a2 2 0 012 2m4 0a6 6 0 01-7.743 5.743L11 17H9v2H7v2H4a1 1 0 01-1-1v-2.586a1 1 0 01.293-.707l5.964-5.964A6 6 0 1121 9z"/></svg>
                {ans_lbl}
            </a>
            """
        if portal_url:
            action_btns_html += f"""
            <a href="{portal_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                Official Website
            </a>
            """

    else:
        # LATEST JOBS & ADMISSIONS: Prominent Notification PDF + Apply Online
        if notif_pdf:
            action_btns_html += f"""
            <a href="{notif_pdf}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-rose-600 hover:bg-rose-700 shadow-sm transition-all hover:scale-[1.02]">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                Download Notification PDF
            </a>
            """
        if apply_url and not is_expired:
            action_btns_html += f"""
            <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-emerald-600 hover:bg-emerald-700 shadow-sm transition-all hover:scale-[1.02]">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                Apply Online Portal
            </a>
            """
        if portal_url:
            action_btns_html += f"""
            <a href="{portal_url}" target="_blank" rel="noopener noreferrer" 
               class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-neutral-100 hover:bg-neutral-200 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"/></svg>
                Official Website
            </a>
            """


    action_btns_html += f"""
    <button onclick="if(window.openAIChatWithJob){{window.openAIChatWithJob('{slug}', '', event);}}else if(window.openAIChat){{window.openAIChat();}}"
            class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-violet-600 hover:bg-violet-700 shadow-sm transition-all hover:scale-[1.02] cursor-pointer"
            title="Share with RozgarOne AI for complete analysis">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
        🤖 Share to AI Analysis
    </button>
    """

    pass

    # Dates
    dates = job.get('important_dates') or job.get('dates') or {}
    dates_html = ""
    if dates and isinstance(dates, dict):
        for k, v in dates.items():
            clean_v = clean_text(v)
            if any(inv in clean_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):
                clean_v = "Ongoing / Active Online"
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
            </div>
            """
    elif dates and isinstance(dates, list):
        for item in dates:
            if isinstance(item, dict):
                for k, v in item.items():
                    clean_v = clean_text(v)
                    if any(inv in clean_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):
                        clean_v = "Ongoing / Active Online"
                    dates_html += f"""
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                        <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
                    </div>
                    """
            else:
                dates_html += f'<div class="py-1 text-xs text-neutral-800 font-medium">{clean_text(item)}</div>'
    elif dates and isinstance(dates, str):
        lines = [ln.strip() for ln in dates.replace('<br>', '\n').split('\n') if ln.strip()]
        for ln in lines:
            if ':' in ln:
                k, v = ln.split(':', 1)
                clean_v = clean_text(v)
                if any(inv in clean_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):
                    clean_v = "Ongoing / Active Online"
                dates_html += f"""
                <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                    <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                    <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
                </div>
                """
            else:
                dates_html += f'<div class="py-1 text-xs text-neutral-800 font-medium">{clean_text(ln)}</div>'
    if not dates_html:
        dates_html = '<p class="text-neutral-400 text-xs py-2 italic">Refer to notification PDF</p>'

    # Fees & Smart Separation of Misplaced Dates
    def is_date_entry(k, v):
        k_l = str(k).lower()
        v_l = str(v).lower()
        if any(w in k_l for w in ['date', 'available', 'released', 'score card', 'result', 'admit', 'exam', 'answer key', 'omr', 'city']):
            return True
        if re.search(r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}', v_l):
            return True
        if any(m in v_l for m in ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december']):
            return True
        return False

    def format_fee_value(val):
        val_clean = str(val).strip()
        if not val_clean or any(inv in val_clean.lower() for inv in ['n/a', 'na', 'none', 'not available', '-', 'refer to notification', 'check notification', 'refer notification']):
            return "₹0/- (Free / Exempted)"
        if re.search(r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}', val_clean) or any(m in val_clean.lower() for m in ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']):
            return val_clean
        if val_clean.isdigit():
            return f"₹{val_clean}/-"
        if val_clean.startswith('₹') or val_clean.lower().startswith('rs'):
            return val_clean
        if re.match(r'^\d+\s*/-$', val_clean):
            return f"₹{val_clean}"
        if val_clean.lower() in ['0', 'nil', 'no fee', 'free', 'exempted', 'zero']:
            return "₹0/- (Exempted)"
        m_num = re.match(r'^(\d+)(?:\s*(?:Rs|INR))?$', val_clean, re.I)
        if m_num:
            return f"₹{m_num.group(1)}/-"
        return val_clean

    fees = job.get('application_fee') or job.get('fees') or {}
    real_fees = {}
    misplaced_dates = {}

    if fees and isinstance(fees, dict):
        for k, v in fees.items():
            if is_date_entry(k, v):
                misplaced_dates[k] = v
            else:
                real_fees[k] = v
    elif fees and isinstance(fees, list):
        for item in fees:
            if isinstance(item, dict):
                for k, v in item.items():
                    if is_date_entry(k, v):
                        misplaced_dates[k] = v
                    else:
                        real_fees[k] = v

    # Append misplaced dates to dates_html so they show properly in IMPORTANT DATES
    for k, v in misplaced_dates.items():
        if clean_text(k) not in dates_html:
            clean_v = clean_text(v)
            if any(inv in clean_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):
                clean_v = "Ongoing / Active Online"
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
            </div>
            """

    fees_html = ""
    if real_fees:
        for k, v in real_fees.items():
            fees_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(format_fee_value(v))}</span>
            </div>
            """
    else:
        if is_result_post:
            fees_html = """
            <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                <span class="text-neutral-500 text-xs font-medium">Result / Scorecard</span>
                <span class="text-emerald-700 text-xs font-bold text-right">Available Online</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">Download Fee</span>
                <span class="text-neutral-900 text-xs font-bold text-right">₹0/- (Free of Cost)</span>
            </div>
            """
        elif is_admit_post:
            fees_html = """
            <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                <span class="text-neutral-500 text-xs font-medium">Admit Card / Hall Ticket</span>
                <span class="text-indigo-700 text-xs font-bold text-right">Downloadable Online</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">Download Fee</span>
                <span class="text-neutral-900 text-xs font-bold text-right">₹0/- (Free of Cost)</span>
            </div>
            """
        elif is_answer_post:
            fees_html = """
            <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                <span class="text-neutral-500 text-xs font-medium">Official Answer Key</span>
                <span class="text-cyan-700 text-xs font-bold text-right">Free PDF Download</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">Objection Fee</span>
                <span class="text-neutral-900 text-xs font-bold text-right">As per board rules</span>
            </div>
            """
        else:
            fees_html = '<p class="text-neutral-400 text-xs py-2 italic">As per recruitment rules</p>'

    # SarkariResult Authentic Payment Method
    pay_mode = "Pay the Examination Fee Through Online Debit Card, Credit Card, Net Banking, UPI or E-Challan Offline Fee Mode Only."
    for row in job.get('vacancies', []):
        for cell in row:
            if isinstance(cell, str):
                pm = re.search(r'(Pay\s+the\s+(?:Exam(?:ination)?|Application)?\s*Fee[^\.\n\<\>]+(?:Only|Mode|Offline|Challan)?)', cell, re.I)
                if pm:
                    pay_mode = re.sub(r'\s+', ' ', pm.group(1).strip())
                    break
        if pay_mode != "Pay the Examination Fee Through Online Debit Card, Credit Card, Net Banking, UPI or E-Challan Offline Fee Mode Only.":
            break

    # Fix typo 'Through Cast' to 'Through Cash'
    pay_mode = pay_mode.replace('Through Cast at', 'Through Cash at').replace('Through Cast', 'Through Cash')

    # Only show Payment Mode card on active application forms with real fees
    if real_fees and not is_result_post and not is_admit_post and not is_answer_post:
        fees_html += f'''
        <div class="mt-3.5 pt-3 border-t border-neutral-200">
            <div class="p-2.5 rounded-xl bg-blue-50/70 border border-blue-200/80 flex items-start gap-2.5">
                <span class="text-base leading-none shrink-0 mt-0.5">💳</span>
                <div class="text-xs leading-relaxed text-blue-950 font-medium">
                    <strong class="font-bold text-blue-900">Payment Mode:</strong> {clean_text(pay_mode)}
                </div>
            </div>
        </div>
        '''

    # Age limit
    age = job.get('age_limit') or job.get('age') or {}
    age_html = ""
    if age and isinstance(age, dict):
        for k, v in age.items():
            clean_age_v = clean_text(v)
            if any(inv in clean_age_v.lower() for inv in ['not available', 'n/a', 'na', 'none', '-', 'refer to notification', 'check notification']):
                clean_age_v = "No Upper Age Limit (As per Rules)" if 'max' in str(k).lower() else "As per Portal Norms"
            age_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_age_v}</span>
            </div>
            """
    elif age and isinstance(age, list):
        for item in age:
            if isinstance(item, dict):
                for k, v in item.items():
                    age_html += f"""
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                        <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
                    </div>
                    """
            else:
                age_html += f'<div class="py-1 text-xs text-neutral-800 font-medium">{clean_text(item)}</div>'
    elif age and isinstance(age, str):
        parts = [p.strip() for p in age.replace('<br>', '\n').split('\n') if p.strip()]
        if len(parts) == 1 and '.' in parts[0]:
            subparts = [sp.strip() for sp in parts[0].split('.') if sp.strip()]
            for sp in subparts:
                age_html += f"""
                <div class="py-2 border-b border-neutral-100 last:border-b-0">
                    <span class="text-neutral-900 text-xs font-bold">{clean_text(sp)}</span>
                </div>
                """
        else:
            for ln in parts:
                if ':' in ln:
                    k, v = ln.split(':', 1)
                    age_html += f"""
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                        <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
                    </div>
                    """
                else:
                    age_html += f'<div class="py-1 text-xs text-neutral-800 font-medium">{clean_text(ln)}</div>'
    if not age_html:
        age_html = '<p class="text-neutral-400 text-xs py-2 italic">As per department rules</p>'

    # Clean Table
    vac_table_html = build_vacancy_tables(job)

    # Dynamic Post-Specific Selection Procedure & How to Apply
    sel_list = get_selection_procedure(job)
    sel_steps_html = "".join([f'<li class="flex items-start gap-2"><span class="w-1.5 h-1.5 rounded-full bg-blue-500 mt-1.5 shrink-0"></span><span>{s}</span></li>' for s in sel_list])

    apply_list = get_how_to_apply(job)
    apply_steps_html = "".join([f'<li class="leading-relaxed pl-1">{step}</li>' for step in apply_list])

    # Links table
    links_rows_str = ""
    for l in all_valid_links:
        badge = '<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-rose-50 text-rose-700 font-bold border border-rose-200">PDF Document</span>' if l['is_pdf'] else '<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-emerald-50 text-emerald-700 font-bold border border-emerald-200">Official Portal</span>'
        btn_cls = "bg-rose-50 text-rose-700 hover:bg-rose-100 border border-rose-200" if l['is_pdf'] else "bg-blue-50 text-blue-700 hover:bg-blue-100 border border-blue-200"
        links_rows_str += f"""
        <tr class="border-b border-neutral-100 hover:bg-neutral-50/50">
            <td class="py-3 px-4 text-xs font-bold text-neutral-800">{l['label']}</td>
            <td class="py-3 px-4 text-xs">{badge}</td>
            <td class="py-3 px-4 text-xs text-right">
                <a href="{l['url']}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg {btn_cls} transition-colors">
                    <span>{l['text']}</span>
                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                </a>
            </td>
        </tr>
        """

    job_profile_html = render_job_profile_html(job)
    related_section_html = render_related_section(job, master_by_domain, master, max_items=6) if render_related_section else ""
    post_canonical = f"https://rozgarone.online/posts/{slug}"
    card_file = os.path.join(FRONTEND_DIR, "assets", "cards", f"{slug}.jpg")
    if os.path.exists(card_file):
        post_og_image = f"https://rozgarone.online/assets/cards/{slug}.jpg"
    else:
        post_og_image = "https://rozgarone.online/assets/og-image.jpg"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-FEZYB4TQDB"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-FEZYB4TQDB');
    </script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} &mdash; RozgarOne</title>
    <meta name="description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    
    <!-- SEO Master Canonical & Social Tags -->
    <link rel="canonical" href="{post_canonical}">
    <meta name="keywords" content="{title}, sarkari result, sarkari naukri 2026, {org} recruitment, online form, admit card, exam date, eligibility, rozgarone">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    
    <!-- Open Graph / WhatsApp Preview -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title} &mdash; RozgarOne">
    <meta property="og:description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    <meta property="og:url" content="{post_canonical}">
    <meta property="og:image" content="{post_og_image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:site_name" content="RozgarOne">
    <meta property="og:locale" content="en_IN">
    
    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    <meta name="twitter:image" content="{post_og_image}">

    <!-- Schema.org JobPosting & Breadcrumbs -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "JobPosting",
          "@id": "{post_canonical}#job",
          "title": "{title.replace('"', '')}",
          "description": "{title.replace('"', '')} - Official Recruitment Notification. Check eligibility, vacancies, and apply online.",
          "image": "{post_og_image}",
          "datePosted": "2026-10-22",
          "validThrough": "2026-12-31",
          "employmentType": "FULL_TIME",
          "hiringOrganization": {{
            "@type": "Organization",
            "name": "{org.replace('"', '')}",
            "sameAs": "https://rozgarone.online"
          }},
          "jobLocation": {{
            "@type": "Place",
            "address": {{
              "@type": "PostalAddress",
              "addressCountry": "IN"
            }}
          }}
        }},
        {{
          "@type": "BreadcrumbList",
          "@id": "{post_canonical}#breadcrumb",
          "itemListElement": [
            {{
              "@type": "ListItem",
              "position": 1,
              "name": "Home",
              "item": "https://rozgarone.online/"
            }},
            {{
              "@type": "ListItem",
              "position": 2,
              "name": "{cat}",
              "item": "https://rozgarone.online/trending.html"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{title.replace('"', '')}",
              "item": "{post_canonical}"
            }}
          ]
        }}
      ]
    }}
    </script>

    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            darkMode: 'class'
        }};
    </script>
    <link rel="stylesheet" href="../assets/dark-mode.css?v=20261112_DARK">
    <script>
        (function() {{
            var t = localStorage.getItem('rozgar_theme');
            if (t === 'dark') {{
                document.documentElement.classList.add('dark');
            }} else {{
                document.documentElement.classList.remove('dark');
            }}
        }})();
    </script>
    <script defer src="../assets/theme.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}</style>
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1086281363527230" crossorigin="anonymous"></script>
    <meta name="google-adsense-account" content="ca-pub-1086281363527230">
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Header -->
    <header class="border-b border-neutral-200 bg-white sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="../index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs">
                    <span class="text-base sm:text-lg font-black tracking-tight text-slate-900 leading-none">Rozgar<span class="text-blue-600">One</span></span>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs font-semibold">
                    <a href="../index.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Jobs</a>
                    <a href="../news.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                    <a href="../trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Trending</a>
                    <a href="../closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Closing Soon</a>
                </nav>
            </div>
            
            <div class="flex items-center gap-3">
                <button id="themeToggleBtn" onclick="toggleTheme()" data-theme-toggle class="w-8 h-8 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 flex items-center justify-center transition-colors shrink-0 shadow-2xs cursor-pointer" aria-label="Toggle Dark Mode" title="Toggle Dark/Light Mode">
                    <svg class="theme-icon-sun w-4 h-4 hidden text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" /></svg>
                    <svg class="theme-icon-moon w-4 h-4 inline-block text-slate-700 dark:text-neutral-300" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" /></svg>
                </button>
                <a href="../index.html" class="text-xs font-bold text-neutral-700 bg-neutral-100 hover:bg-neutral-200 px-3.5 py-2 rounded-xl transition-colors flex items-center gap-1.5">
                    &larr; Back to Portal
                </a>
                <button onclick="window.print()" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-xl border border-neutral-200 bg-white hover:bg-neutral-50 transition-colors">
                    Print
                </button>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="flex-1 max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full">
        
        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-2 text-xs text-neutral-400 mb-5 font-medium">
            <a href="../index.html" class="hover:text-neutral-900 transition-colors">Home</a>
            <span>/</span>
            <span class="text-blue-600 font-bold">{cat}</span>
            <span>/</span>
            <span class="text-neutral-600 truncate max-w-md">{title}</span>
        </nav>

        <!-- Expiry Status & Candidate Advisory Banners -->
        {banner_html}

        <div class="p-3.5 bg-slate-50 border border-slate-200 rounded-2xl text-xs text-slate-600 leading-relaxed mb-6 flex items-start gap-2.5">
            <span class="text-sm shrink-0">📢</span>
            <div>
                <strong class="font-bold text-slate-800">Official Candidate Advisory:</strong>
                Candidates must verify all eligibility conditions, age criteria, and instructions from the official recruitment notification PDF before submitting applications or paying exam fees.
            </div>
        </div>

        <!-- Post Hero Banner Card -->
        <div class="bg-white border border-neutral-200 rounded-3xl p-6 sm:p-8 mb-6 shadow-xs">
            <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-6 pb-6 border-b border-neutral-100">
                <div class="flex items-start gap-4">
                    <img src="../{logo_svg}" alt="Logo" class="w-14 h-14 object-contain rounded-2xl p-1 bg-neutral-50 border border-neutral-200 shrink-0">
                    <div>
                        <div class="flex flex-wrap items-center gap-2 mb-2">
                            <span class="text-[11px] font-black uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white">{cat}</span>
                            <span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg {status_badge_class} border">{status}</span>
                            <span class="text-xs text-neutral-400 font-medium ml-2">{post_date}</span>
                        </div>
                        <h1 class="text-xl sm:text-2xl font-black text-neutral-900 tracking-tight leading-snug">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1 flex items-center gap-2">
                            <span>{org}</span>
                            <span class="text-neutral-300">&bull;</span>
                            {vac_badge_html}
                        </p>
                    </div>
                </div>
            </div>

            <!-- Big Direct Action Buttons Bar -->
            <div class="flex flex-wrap items-center gap-3 pt-6">
                {action_btns_html if action_btns_html else '<p class="text-xs text-neutral-400 italic">Direct links available below</p>'}
            </div>
        </div>

        {f'''<!-- Short Info Alert -->
        <div class="p-4 bg-blue-50/60 border border-blue-200 rounded-2xl text-xs sm:text-sm text-neutral-800 leading-relaxed mb-6">
            <strong class="font-bold text-blue-900">Brief Overview:</strong> {short_info}
        </div>''' if short_info else ''}

        <!-- 3 Info Boxes Grid (Dates, Fees, Age) -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 mb-8">
            <!-- Important Dates -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Important Dates</h3>
                </div>
                <div>{dates_html}</div>
            </div>

            <!-- Application Fees -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Application Fees</h3>
                </div>
                <div>{fees_html}</div>
            </div>

            <!-- Age Limits -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Age Limits</h3>
                </div>
                <div>{age_html}</div>
            </div>
        </div>

        <!-- Vacancy Breakdown Section -->
        <section class="mb-8">
            <div class="flex items-center justify-between mb-3.5">
                <h2 class="text-sm font-black uppercase tracking-wide text-neutral-900 flex items-center gap-2">
                    <span class="w-2 h-4 rounded bg-blue-600"></span>
                    Vacancy Breakdown &amp; Educational Qualification
                </h2>
                <span class="text-xs font-bold text-neutral-600 bg-neutral-100 px-3 py-1 rounded-lg">{vac}</span>
            </div>
            {vac_table_html}
        </section>

        {job_profile_html}

        <!-- Selection Process & How to Apply Instructions -->
        <section class="mb-8 grid grid-cols-1 md:grid-cols-2 gap-5">
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 mb-3 flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-blue-600"></span>
                    Selection Procedure
                </h3>
                <ul class="text-xs text-neutral-700 space-y-2">
                    {sel_steps_html}
                </ul>
            </div>
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 mb-3 flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                    How to Apply Online
                </h3>
                <ol class="text-xs text-neutral-700 space-y-1.5 list-decimal list-inside">
                    {apply_steps_html}
                </ol>
            </div>
        </section>

        <!-- Official Links Table -->
        <section class="mb-10">
            <h2 class="text-sm font-black uppercase tracking-wide text-neutral-900 mb-3.5 flex items-center gap-2">
                <span class="w-2 h-4 rounded bg-emerald-600"></span>
                Official Verification Links &amp; PDF Downloads
            </h2>
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Link Description</th>
                            <th class="py-3 px-4">Format</th>
                            <th class="py-3 px-4 text-right">Access Link</th>
                        </tr>
                    </thead>
                    <tbody>
                        {links_rows_str if links_rows_str else '<tr><td colspan="3" class="p-4 text-xs text-neutral-400 text-center">Refer to official website</td></tr>'}
                    </tbody>
                </table>
            </div>
        </section>

        {related_section_html}

        <!-- CANDIDATE UTILITY TOOLS & EXAM PREPARATION SECTION -->
        <section class="mt-8 bg-white border border-neutral-200/90 rounded-3xl p-5 sm:p-7 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-5 rounded bg-emerald-600 inline-block"></span>
                    <div>
                        <h3 class="text-base sm:text-lg font-black text-neutral-900 tracking-tight">Free Candidate Utility Tools &amp; Form Fillers</h3>
                        <p class="text-xs text-neutral-500 font-medium">100% Free candidate utilities for hassle-free online form application</p>
                    </div>
                </div>
                <a href="../tools.html" class="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 px-3.5 py-1.5 rounded-xl border border-emerald-200 transition-colors shrink-0">
                    <span>Explore All 16 Tools</span>
                    <span>&rarr;</span>
                </a>
            </div>

            <!-- Quick Candidate Tools Grid -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-6">
                <a href="../tools.html?tool=photo-resizer" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-blue-50/60 border border-neutral-200/80 hover:border-blue-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center text-sm font-bold mb-2">📸</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-700">Photo Resizer</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">20KB – 50KB (3.5 × 4.5 cm)</p>
                    </div>
                    <span class="text-[10px] font-bold text-blue-600 mt-2 flex items-center gap-0.5">Resize Photo &rarr;</span>
                </a>

                <a href="../tools.html?tool=signature-resizer" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-indigo-50/60 border border-neutral-200/80 hover:border-indigo-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 flex items-center justify-center text-sm font-bold mb-2">✍️</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-indigo-700">Signature Resizer</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">10KB – 20KB for SSC/RRB</p>
                    </div>
                    <span class="text-[10px] font-bold text-indigo-600 mt-2 flex items-center gap-0.5">Resize Sign &rarr;</span>
                </a>

                <a href="../tools.html?tool=age-calculator" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-amber-50/60 border border-neutral-200/80 hover:border-amber-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center text-sm font-bold mb-2">📅</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-amber-700">Age Calculator</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">Exact age as on cutoff date</p>
                    </div>
                    <span class="text-[10px] font-bold text-amber-700 mt-2 flex items-center gap-0.5">Check Eligibility &rarr;</span>
                </a>

                <a href="../tools.html?tool=typing-test" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-emerald-50/60 border border-neutral-200/80 hover:border-emerald-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-sm font-bold mb-2">⌨️</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-emerald-700">Typing Test</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">English &amp; Hindi WPM test</p>
                    </div>
                    <span class="text-[10px] font-bold text-emerald-700 mt-2 flex items-center gap-0.5">Start Test &rarr;</span>
                </a>
            </div>

            <!-- Free Preparation Video Classes Banner -->
            <div class="p-4 sm:p-5 rounded-2xl bg-gradient-to-r from-blue-900 via-indigo-950 to-slate-900 text-white flex flex-col lg:flex-row lg:items-center justify-between gap-4 overflow-hidden" style="overflow: hidden;">
                <div class="flex items-start sm:items-center gap-3">
                    <div class="w-10 h-10 rounded-xl bg-red-600/30 text-red-400 border border-red-500/40 flex items-center justify-center text-lg shrink-0">
                        📺
                    </div>
                    <div class="min-w-0">
                        <div class="flex items-center gap-2 mb-0.5">
                            <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded bg-red-600 text-white shrink-0">RozgarOne Prep Zone</span>
                            <span class="text-[10px] text-emerald-400 font-bold truncate">&bull; 100% Free CBT Tests &amp; Classes</span>
                        </div>
                        <h4 class="text-xs sm:text-sm font-bold text-white">Live CBT Mock Tests &bull; Speed Maths &bull; Daily Video Classes</h4>
                        <p class="text-[11px] text-slate-300">Attempt 50-Q CBT tests with instant scoring and watch daily morning current affairs with zero ads.</p>
                    </div>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:flex lg:items-center gap-2.5 w-full lg:w-auto shrink-0">
                    <a href="../prep.html" class="inline-flex items-center justify-center gap-1.5 bg-white hover:bg-slate-100 text-blue-950 font-black text-xs px-4 py-2.5 rounded-xl transition-all shadow-xs text-center w-full lg:w-auto">
                        <span>🎯 Start CBT Mock</span>
                        <span>&rarr;</span>
                    </a>
                    <a href="../prep.html?tab=videos" class="inline-flex items-center justify-center gap-1.5 bg-gradient-to-r from-red-600 to-rose-600 hover:from-red-700 text-white font-black text-xs px-4 py-2.5 rounded-xl transition-all shadow-xs text-center w-full lg:w-auto">
                        <span>▶ Watch Classes</span>
                    </a>
                </div>
            </div>
        </section>

        </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-white py-8 mt-auto">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500">
            <div>
                <strong class="font-bold text-neutral-800">RozgarOne</strong> &mdash; #1 Indian Government Jobs, Admit Cards &amp; Results Portal.
            </div>
            <div class="flex flex-wrap items-center gap-3 sm:gap-4 font-medium">
                <a href="../index.html" class="hover:text-blue-600">Home</a>
                <a href="../news.html" class="hover:text-blue-600">Newspaper</a>
                <a href="../privacy.html" class="hover:text-blue-600">Privacy Policy</a>
                <a href="../terms.html" class="hover:text-blue-600">Terms of Use</a>
                <a href="../faq.html" class="hover:text-blue-600">FAQ</a>
                <a href="../disclaimer.html" class="hover:text-blue-600">Disclaimer</a>
                <a href="../contact.html" class="hover:text-blue-600">Contact Us</a>
                </div>
        </div>
    </footer>

    <script type="module" src="../firebase-init.js"></script>
    <script src="../bulletin-bar.js?v=1"></script>
    <script src="../playzora-promo.js?v=1"></script>
    <script src="../ads_config.js?v=1"></script>
    <script src="../ads-engine.js?v=1" defer></script>
    <script src="../home_data.js" defer></script>
    <script src="/affiliate_books.js" defer></script>
    <script src="/assets/ai-chat.js?v=25_auto_open_modal" defer></script>\n</body>
</html>
"""

# Regenerate all posts
if __name__ == '__main__':
    p_done = 0
    for p in master:
        slug = p.get('slug') or p.get('id')
        if slug:
            ind_path = os.path.join(DATA_DIR, "latest_jobs", "posts", f"{slug}.json")
            if os.path.exists(ind_path):
                try:
                    with open(ind_path, "r", encoding="utf-8") as f_ind:
                        ind_d = json.load(f_ind)
                        for k, v in ind_d.items():
                            if k in ['vacancy_overview', 'subject_vacancies']:
                                p[k] = v
                except Exception:
                    pass
        if not slug or 'upessc-up-tgt' in slug: continue
        html_page = render_post_page(p)
        with open(os.path.join(POSTS_DIR, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(html_page)
        p_done += 1

    print(f"[OK] Regenerated {p_done} post pages with clean tables & prominent PDF buttons.")

    # Automatically regenerate dynamic XML sitemaps and index
    try:
        import generate_sitemap
        generate_sitemap.generate_sitemap()
        print("[OK] Dynamic XML sitemaps and robots.txt refreshed automatically.")
    except Exception as e:
        print(f"[-] Error generating sitemap: {e}")
