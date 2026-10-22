import sys, os
sys.path.insert(0, r'D:\bharat-job')
import json, re
from datetime import datetime, date
from urllib.parse import urlparse
from scripts.date_utils import extract_deadline, parse_indian_date, CURRENT_DATE

# Clean organization names
def clean_organization(job):
    raw_org = str(job.get('organization') or job.get('org') or '').strip()
    title = str(job.get('title') or '').lower()
    cat = str(job.get('category_id') or job.get('cat') or '').lower()
    
    # Remove junk strings
    raw_org = re.sub(r'(Result.*|Download Mobile.*|App for.*|Click Here.*|Official Portal.*)', '', raw_org, flags=re.IGNORECASE).strip(' -|:,')

    full = f"{raw_org.lower()} {title} {cat}"

    if 'railway' in full or 'rrb' in full or 'rrc' in full:
        return "Railway Recruitment Board (RRB)"
    if 'hpsc' in full or 'haryana psc' in full:
        return "Haryana Public Service Commission (HPSC)"
    if 'hssc' in full or 'haryana ssc' in full:
        return "Haryana Staff Selection Commission (HSSC)"
    if 'bpsc' in full or 'bihar psc' in full:
        return "Bihar Public Service Commission (BPSC)"
    if 'bssc' in full or 'bihar ssc' in full:
        return "Bihar Staff Selection Commission (BSSC)"
    if 'upsssc' in full:
        return "UP Subordinate Services Selection Commission (UPSSSC)"
    if 'uppsc' in full:
        return "Uttar Pradesh Public Service Commission (UPPSC)"
    if 'upessc' in full or 'up education' in full:
        return "UP Education Services Selection Commission"
    if 'ssc' in full and 'upsssc' not in full and 'hssc' not in full and 'bssc' not in full:
        return "Staff Selection Commission (SSC)"
    if 'upsc' in full:
        return "Union Public Service Commission (UPSC)"
    if 'sbi' in full:
        return "State Bank of India (SBI)"
    if 'ibps' in full:
        return "Institute of Banking Personnel Selection (IBPS)"
    if 'supreme court' in full or 'sci' in full:
        return "Supreme Court of India (SCI)"
    if 'high court' in full or 'allahabad hc' in full:
        return "High Court of Judicature"
    if 'mpesb' in full or 'vyapam' in full:
        return "Madhya Pradesh Employees Selection Board (MPESB)"
    if 'rpsc' in full or 'rajasthan psc' in full:
        return "Rajasthan Public Service Commission (RPSC)"
    if 'rssb' in full or 'rsmssb' in full:
        return "Rajasthan Staff Selection Board (RSSB)"
    if 'dsssb' in full:
        return "Delhi Subordinate Services Selection Board (DSSSB)"
    if 'army' in full or 'indian army' in full:
        return "Indian Army"
    if 'navy' in full or 'indian navy' in full:
        return "Indian Navy"
    if 'airforce' in full or 'air force' in full:
        return "Indian Air Force (IAF)"
    if 'cisf' in full:
        return "Central Industrial Security Force (CISF)"
    if 'crpf' in full:
        return "Central Reserve Police Force (CRPF)"
    if 'bsf' in full:
        return "Border Security Force (BSF)"
    if 'itbp' in full:
        return "Indo-Tibetan Border Police (ITBP)"
    if 'police' in full:
        if 'up' in full: return "Uttar Pradesh Police Recruitment Board"
        if 'bihar' in full: return "Bihar Police Recruitment Board"
        if 'delhi' in full: return "Delhi Police"
        return "State Police Recruitment Board"

    return raw_org if len(raw_org) >= 3 else "Government of India"

# Extract Specific Qualification
def extract_qualification(job):
    text_corpus = ""
    if job.get('eligibility_summary'):
        if isinstance(job['eligibility_summary'], list):
            text_corpus += " " + " ".join(job['eligibility_summary'])
        else:
            text_corpus += " " + str(job['eligibility_summary'])
    if job.get('eligibility'):
        text_corpus += " " + str(job['eligibility'])
    if job.get('vacancies'):
        for r in job['vacancies']:
            if isinstance(r, list) and len(r) >= 3:
                text_corpus += " " + str(r[2])

    t_lower = text_corpus.lower()
    title_lower = (job.get('title') or '').lower()
    combined = title_lower + " " + t_lower

    if any(k in combined for k in ['mbbs', 'degree in medicine', 'bams', 'bhms']):
        return "MBBS / Medical Degree"
    if any(k in combined for k in ['b.tech', 'b.e.', 'degree in engineering', 'engineering graduate']):
        return "B.E. / B.Tech Engineering"
    if any(k in combined for k in ['llb', 'bachelor of law', 'degree in law', 'law graduate']):
        return "Bachelor Degree in Law (LLB)"
    if any(k in combined for k in ['b.ed', 'd.el.ed', 'btc', 'tet pass', 'ctet']):
        return "Teaching Degree (B.Ed / D.El.Ed / TET)"
    if any(k in combined for k in ['polytechnic', 'diploma in engineering', 'diploma in mechanical', 'diploma in electrical', 'diploma in civil']):
        return "Engineering Diploma"
    if any(k in combined for k in ['diploma in', 'dmlt', 'pharmacy', 'b.pharma']):
        return "Diploma / Pharmacy"
    if any(k in combined for k in ['iti certificate', 'iti ncvt', 'iti in trade']):
        return "10th + ITI in Related Trade"
    if any(k in combined for k in ['master degree', 'post graduate', 'm.sc', 'm.tech', 'm.com', 'm.a.']):
        return "Post Graduate / Master Degree"
    if any(k in combined for k in ['bachelor degree', 'graduate in any stream', 'degree in any stream', 'graduate degree']):
        return "Graduate in Any Stream"
    if any(k in combined for k in ['10+2', '12th pass', 'intermediate in science', 'intermediate']):
        return "10+2 Intermediate (12th Pass)"
    if any(k in combined for k in ['10th pass', 'high school', 'matric', 'matriculation']):
        return "10th Pass (Matriculation)"
    if '8th pass' in combined:
        return "8th Pass"

    if '10+2' in title_lower or 'inter' in title_lower:
        return "10+2 Intermediate (12th Pass)"
    if 'cgl' in title_lower or 'graduate' in title_lower:
        return "Graduate in Any Stream"
    if 'mts' in title_lower or 'constable' in title_lower:
        return "10th Pass (Matriculation)"

    return "Check Official Notification"

# Extract Verified Salary
def extract_salary(job):
    text_corpus = ""
    if job.get('short_info'):
        text_corpus += " " + str(job['short_info'])
    if job.get('vacancies'):
        for r in job['vacancies']:
            if isinstance(r, list):
                text_corpus += " " + " ".join(str(x) for x in r)

    m = re.search(r'(Pay Scale\s*:\s*|Pay Matrix\s*:\s*|Level\s*[-:]?\s*)(\d+)?\s*(₹\s*[\d,]+|\bRs\.?\s*[\d,]+)?\s*[-–to ]*\s*(₹\s*[\d,]+|\b[\d,]+)?', text_corpus, re.IGNORECASE)
    if m:
        matched = m.group(0).strip(' ,.-')
        if any(c.isdigit() for c in matched) and len(matched) < 60:
            return matched

    m2 = re.search(r'₹\s*[\d,]+\s*[-–to ]+\s*₹?\s*[\d,]+', text_corpus)
    if m2:
        return m2.group(0).strip()

    return None

# Detect State / Region
def detect_state(job):
    t = (job.get('title') or '').lower()
    org = (job.get('organization') or job.get('org') or '').lower()
    full = f"{t} {org}"

    if 'haryana' in full or 'hpsc' in full or 'hssc' in full: return "Haryana"
    if 'uttar pradesh' in full or 'up ' in full or 'upsssc' in full or 'uppsc' in full: return "Uttar Pradesh"
    if 'bihar' in full or 'bpsc' in full or 'bssc' in full: return "Bihar"
    if 'rajasthan' in full or 'rpsc' in full or 'rssb' in full: return "Rajasthan"
    if 'madhya pradesh' in full or 'mpesb' in full or 'mppsc' in full: return "Madhya Pradesh"
    if 'delhi' in full or 'dsssb' in full: return "Delhi"
    if 'uttarakhand' in full or 'uksssc' in full or 'ukpsc' in full: return "Uttarakhand"
    if 'chhattisgarh' in full or 'cgpsc' in full: return "Chhattisgarh"
    if 'jharkhand' in full or 'jpsc' in full: return "Jharkhand"
    return "All India / Central"

# Extract Advertisement Number
def extract_advt_no(job):
    if job.get('advt_no') and len(job['advt_no']) > 2:
        return job['advt_no']
    title = str(job.get('title') or '')
    short = str(job.get('short_info') or '')
    full = f"{title} {short}"
    m = re.search(r'\b(Advt\.?\s*No\.?\s*[:\s]*[A-Z0-9/-]+|CEN\s*[0-9/A-Z-]+)\b', full, re.IGNORECASE)
    if m:
        return m.group(0).strip()
    return "Official Notification 2026"

# Complete Single Job Verification Workflow (Requirement 4)
def verify_job_record(job):
    flags = []
    title = (job.get('title') or '').strip()
    if len(title) < 5:
        flags.append("Title too short or invalid")

    slug = (job.get('slug') or job.get('id') or '').strip()
    if not slug or not re.match(r'^[a-z0-9-_.]+$', slug.lower()):
        flags.append("Invalid or missing slug")

    # URL validation
    apply_url = job.get('apply_url')
    if apply_url and not apply_url.startswith(('http://', 'https://', 'posts/')):
        flags.append("Invalid apply_url protocol")

    pdf_url = job.get('pdf_url')
    if pdf_url and not pdf_url.startswith(('http://', 'https://', 'posts/')):
        flags.append("Invalid pdf_url protocol")

    # Expiry validation
    d_date, d_str, is_exp = extract_deadline(job)
    cat_id = (job.get('category_id') or job.get('cat') or '').lower()
    if cat_id in ['latest_jobs', 'state_psc', 'upsc', 'ssc', 'railways'] and not d_date:
        flags.append("Missing application deadline")

    # Check for repeated generic salary scams
    sal = job.get('salary')
    if sal and any(fake in str(sal) for fake in ['₹ 25,500 – 81,100', '₹ 36,000 – 63,800', '₹ 19,900 – 63,200']):
        flags.append("Detected hardcoded generic salary estimate")

    is_verified = (len(flags) == 0)
    return {
        "is_verified": is_verified,
        "flags": flags,
        "verified_at": "2026-10-22T23:30:00+05:30",
        "deadline_date": str(d_date) if d_date else None,
        "is_expired": is_exp
    }
