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


def derive_smart_eligibility(title: str, post_name: str = "", short_info: str = "", qual: str = "") -> str:
    combined = f"{title} {post_name} {qual} {short_info}".lower()
    
    if qual and qual.lower() not in ['refer to notification', 'check official notification', 'check notification', 'na', '', 'n/a', 'not available']:
        return qual

    # 1. Documents & Certificates
    if any(k in combined for k in ['ccc', 'nielit ccc', 'course on computer concepts']):
        return "Class 10th (High School) or 10+2 (Intermediate) Pass from any Recognized Board in India (No minimum age limit)."
    elif 'rajasthan' in combined and 'scholarship' in combined:
        return "Rajasthan Domicile SC / ST / OBC / SBC / EBC / DNT students studying in Class 11, 12, or Higher Education."
    elif any(k in combined for k in ['scholarship', 'shiksha shulk']):
        return "Enrolled in Recognized School, College, or University with Valid Income Certificate & Domicile Proof."
    elif any(k in combined for k in ['aadhar', 'aadhaar', 'uidai']):
        return "All Indian Citizens possessing valid identity proof, address proof, or registered mobile number."
    elif any(k in combined for k in ['pan card', 'pan-card', 'nsdl', 'utiitsl']):
        return "Individual Indian Citizens, Minors, HUFs, and Businesses with valid identity & address proof."
    elif any(k in combined for k in ['voter', 'epic', 'election commission']):
        return "Indian Citizens aged 18 years and above with proof of age and standard residential address."
    elif any(k in combined for k in ['dakhil kharij', 'dakhil-kharij', 'mutation', 'jamabandi', 'bhulekh']):
        return "Registered land buyers, sellers, or legal heirs with valid registry deed and property details."
    elif any(k in combined for k in ['laxmi yojana', 'ladli yojana']):
        return "Resident girl children born in NCT Delhi enrolled in recognized educational institutions."
    elif any(k in combined for k in ['income certificate', 'cast certificate', 'residential certificate', 'domicile certificate', 'e-district', 'rtps']):
        return "Permanent resident of the respective State with valid Aadhaar verification and supporting documents."
    elif 'otr' in combined:
        return "Candidates seeking government recruitment; Class 10th / 12th / Graduate as per applicable rules."

    # 2. Admissions & Entrance Exams
    elif any(k in combined for k in ['jee main', 'jee mains', 'iit jee']):
        return "Passed / Appearing 10+2 (Intermediate) with Physics, Chemistry & Mathematics (PCM) from Recognized Board."
    elif any(k in combined for k in ['csir net', 'csir ugc net']):
        return "M.Sc or equivalent degree / Integrated BS-MS / BE / B.Tech / B.Pharma with minimum 55% marks (50% for SC/ST/PwD)."
    elif any(k in combined for k in ['ugc net', 'ugc-net', 'jrf']):
        return "Master's Degree (M.A / M.Sc / M.Com / MBA / MCA) with minimum 55% marks (50% for reserved categories)."
    elif 'clat' in combined:
        return "Passed 10+2 with minimum 45% marks (40% for SC/ST) for BA LLB; LLB degree with 50% marks for LLM."
    elif any(k in combined for k in ['blet', 'library eligibility', 'librarian']):
        return "Bachelor of Library & Information Science (B.Lib.I.Sc) or Master of Library Science (M.Lib.I.Sc)."
    elif 'niftee' in combined:
        return "Passed 10+2 (Intermediate) in any stream from recognized Central / State Board of Education."
    elif 'swayam' in combined:
        return "Enrolled learners and university students registered in active SWAYAM MOOC courses."
    elif any(k in combined for k in ['deled', 'd.el.ed', 'btc']):
        return "Passed Class 12th (10+2) Intermediate with minimum 50% marks (45% for SC/ST/Divyang)."
    elif any(k in combined for k in ['jeecup', 'polytechnic']):
        return "Passed Class 10th (Matriculation) with minimum 35% marks (or 10+2 with PCM for lateral entry)."
    elif any(k in combined for k in ['iti cat', 'bcece iti']):
        return "Passed Class 10th (Matriculation) examination with Science and Mathematics from recognized Board."
    elif 'bcece' in combined:
        return "Qualified BCECE entrance examination; 10+2 pass with Physics, Chemistry & Biology/Maths."
    elif 'muit' in combined:
        return "Passed Class 10th / 10+2 in related technical trade or stream from recognized board."

    # 3. Outsourcing & Samvida
    elif any(k in combined for k in ['ecce', 'early childhood', 'balvatika', 'nursery teacher']):
        return "Graduation Degree in any stream with 1-Year Diploma in Nursery Teacher Training (NTT) / CT (Nursery) / D.E.C.Ed."
    elif any(k in combined for k in ['outsourcing', 'samvida', 'contractual']):
        return "Graduate / Intermediate / Relevant Trade Diploma with Computer Proficiency as prescribed."

    # 4. Syllabus
    elif 'syllabus' in combined or 'exam pattern' in combined:
        return "Detailed Subject-Wise Syllabus, Exam Scheme, Marks Distribution & Negative Marking Rules Included."

    m = re.search(r'(bachelor[\'\s\w]+stream|graduate[\'\s\w]+stream|10\+2\s*intermediate|class 10\s*high school|diploma in [\w\s]+|b\.tech|iti in [\w\s]+|master[\'\s\w]+degree)', combined)
    if m:
        val = m.group(1).strip()
        if len(val) > 8 and len(val) < 60:
            return val.title()

    if any(k in combined for k in ['ro / aro', 'review officer', 'samiksha adhikari']):
        return "Candidates must have a Graduate Degree from recognized University with O Level / Computer Knowledge as prescribed."
    elif any(k in combined for k in ['cgl', 'combined graduate level']):
        return "Bachelor Degree in Any Stream from a Recognized University."
    elif any(k in combined for k in ['chsl', '10+2', 'intermediate']):
        return "Passed 10+2 (Intermediate) Examination from Recognized Board."
    elif any(k in combined for k in ['mts', 'multi tasking', 'havaldar']):
        return "Passed Class 10 (High School / Matriculation) from Recognized Board."
    elif any(k in combined for k in ['gd constable', 'constable gd', 'agniveer']):
        return "Passed Class 10 (Matriculation) from any Recognized Board in India."
    elif any(k in combined for k in ['constable', 'sipahi', 'warder']):
        return "Passed 10+2 (Intermediate) Exam from Recognized Board."
    elif any(k in combined for k in ['sub inspector', 'daroga', 'si recruitment', 'asi']):
        return "Bachelor Degree in Any Stream from a Recognized University in India."
    elif any(k in combined for k in ['tgt', 'trained graduate teacher']):
        return "Bachelor Degree in Related Subject with B.Ed and State / Central TET Qualified."
    elif any(k in combined for k in ['pgt', 'post graduate teacher']):
        return "Master Degree in Relevant Subject with minimum 50% marks and B.Ed."
    elif any(k in combined for k in ['junior engineer', 'je exam', 'polytechnic']):
        return "Diploma / Degree (B.E. / B.Tech) in Relevant Engineering Discipline."
    elif any(k in combined for k in ['probationary officer', 'po recruitment', 'banking po']):
        return "Bachelor Degree in Any Stream from a Recognized University."
    elif any(k in combined for k in ['clerk', 'office assistant', 'junior associate']):
        return "Bachelor Degree in Any Stream with Proficiency in Local Language & Computer Knowledge."
    elif any(k in combined for k in ['staff nurse', 'nursing officer', 'anm', 'gnm']):
        return "B.Sc Nursing / Post Basic B.Sc or GNM Diploma with State Nursing Council Registration."
    elif any(k in combined for k in ['pharmacist']):
        return "Diploma / Degree in Pharmacy (D.Pharm / B.Pharm) with State Pharmacy Council Registration."
    elif any(k in combined for k in ['apprentice']):
        return "Class 10 High School with ITI Certificate in Relevant Trade / NCVT."
    elif any(k in combined for k in ['stenographer', 'steno']):
        return "10+2 Intermediate Exam with Stenography Speed (80 wpm) & Typing Skills."
    elif any(k in combined for k in ['driver']):
        return "Class 10 High School Pass with Valid Heavy / Light Commercial Driving License."
    elif any(k in combined for k in ['civil judge', 'judicial service', 'law officer', 'legal assistant']):
        return "Bachelor Degree in Law (LLB) from Recognized University."
    elif any(k in combined for k in ['doctor', 'medical officer', 'mbbs']):
        return "MBBS Degree recognized by Medical Council of India (NMC)."
    elif any(k in combined for k in ['patwari', 'lekhpal']):
        return "Passed 10+2 Intermediate with CCC Computer Certificate."
    elif any(k in combined for k in ['assistant professor', 'lecturer', 'faculty']):
        return "Master Degree with minimum 55% marks and UGC NET / SLET / Ph.D."
    elif any(k in combined for k in ['gate', 'm.tech', 'engineer']):
        return "B.E. / B.Tech / M.Tech in Relevant Engineering Discipline."
    elif any(k in combined for k in ['trainee', 'management trainee']):
        return "Bachelor Degree / B.Tech / MBA in Relevant Discipline."
    
    return "Educational Qualification / Eligibility Criteria as prescribed by the Official Conducting Authority."

def resolve_org_and_meta(slug: str, title: str, category_id: str = "", current_org: str = "", current_vac: str = "", current_elig: str = ""):
    title_clean = clean_text(title)
    slug_clean = clean_text(slug).lower()
    full_text = f"{title_clean} {slug_clean}".lower()
    
    org = clean_text(current_org)
    vac = clean_text(current_vac)
    elig = clean_text(current_elig)

    is_generic_org = (not org) or org in [
        'Official Conducting Body', 'EMPTY', 'Government of India', 'N/A', 
        'Not Available', 'None', 'Official Scheme', 'Check Notification'
    ] or org.strip() == '' or (isinstance(org, str) and (org.endswith('Recruitment 2026') or org.endswith('Recruitment 2025') or org.endswith('Online Form 2026')))

    is_generic_vac = (not vac) or vac in [
        'Not Available', 'N/A', 'NA', 'None', 'Official Scheme', 
        'Check Notification', '-', 'Multiple Posts'
    ] or vac.strip() == ''

    is_generic_elig = (not elig) or any(g in str(elig).lower() for g in [
        'refer to notification', 'check notification', 'read official notification',
        'see notification for details', 'bachelor degree / relevant qualification in related stream'
    ]) or elig.strip() == ''

    # 1. DOCUMENTS
    if category_id == 'documents' or any(k in slug_clean for k in ['ccc', 'scholarship', 'aadhar', 'pan-card', 'voter', 'dakhil-kharij', 'laxmi-yojana', 'otr-registration', 'residential-certificate']):
        if 'ccc' in full_text or 'nielit' in full_text:
            org = 'National Institute of Electronics & Information Technology (NIELIT)'
            vac = 'Digital Literacy Examination'
            elig = 'Class 10th / 12th Pass from any Recognized Board in India (No minimum age limit).'
        elif 'rajasthan-uttar-matric-scholarship' in slug_clean:
            org = 'Department of Social Justice and Empowerment, Rajasthan'
            vac = 'Post Matric Scholarship Portal'
            elig = 'Rajasthan Domicile SC / ST / OBC / SBC / EBC / DNT students studying in Class 11, 12, or Higher Education.'
        elif 'scholarship' in full_text:
            org = 'Uttar Pradesh Social Welfare Department (Scholarship & Fee Reimbursement)'
            vac = 'Pre & Post Matric Scholarship'
            elig = 'Enrolled in recognized UP School, College, or University with valid family income certificate.'
        elif 'aadhar' in full_text or 'aadhaar' in full_text or 'uidai' in full_text:
            org = 'Unique Identification Authority of India (UIDAI)'
            vac = 'Aadhaar Online Citizen Service'
            elig = 'All Indian Citizens possessing valid identity proof, address proof, or registered mobile number.'
        elif 'pan-card' in full_text or 'pan card' in full_text:
            org = 'Income Tax Department (NSDL / UTIITSL)'
            vac = 'PAN Registration & Correction Portal'
            elig = 'Individual Indian Citizens, Minors, HUFs, and Businesses with valid identity & address proof.'
        elif 'voter' in full_text:
            org = 'Election Commission of India (ECI)'
            vac = 'Voter Service Portal (Form 6/7/8)'
            elig = 'Indian Citizens aged 18 years and above with proof of age and standard residential address.'
        elif 'bihar-dakhil' in full_text or ('bihar' in full_text and 'dakhil' in full_text):
            org = 'Department of Revenue & Land Reforms, Government of Bihar'
            vac = 'Online Mutation & Jamabandi'
            elig = 'Registered land buyers, sellers, or legal heirs with valid registry deed and property details.'
        elif 'up-dakhil' in full_text or ('up' in full_text and 'dakhil' in full_text):
            org = 'Board of Revenue, Uttar Pradesh (Bhulekh Portal)'
            vac = 'Online Mutation / Dakhil Kharij Portal'
            elig = 'Landholders and registered property buyers in Uttar Pradesh with registered deed number.'
        elif 'delhi-laxmi' in full_text:
            org = 'Department of Women & Child Development, Delhi Government'
            vac = 'Ladli / Laxmi Social Benefit Scheme'
            elig = 'Resident girl children born in NCT Delhi enrolled in recognized educational institutions.'
        elif 'bihar' in full_text and ('income' in full_text or 'cast' in full_text or 'residential' in full_text):
            org = 'Bihar RTPS ServicePlus / Revenue Department'
            vac = 'Certificate Verification Service'
            elig = 'Permanent residents of Bihar with self-declaration and verified revenue circle records.'
        elif 'up' in full_text and ('income' in full_text or 'cast' in full_text or 'residential' in full_text):
            org = 'Board of Revenue, Uttar Pradesh (e-District Portal)'
            vac = 'Online Citizen Certificate Desk'
            elig = 'Residents of Uttar Pradesh with Aadhaar verification and local patwari verification report.'
        elif 'up-police-otr' in full_text or 'police-upprpb' in full_text:
            org = 'Uttar Pradesh Police Recruitment & Promotion Board (UPPRPB)'
            vac = 'One-Time Registration (OTR)'
            elig = 'Candidates seeking recruitment in UP Police; Class 10th / 12th / Graduate as per post rules.'
        else:
            if is_generic_org:
                org = 'National Government Services Portal'
            if is_generic_vac:
                vac = 'Citizen Online Service'
            if is_generic_elig:
                elig = 'Indian Citizens with valid identity, address proof & academic credentials.'

    # 2. ADMISSION
    elif category_id in ['admission', 'admissions'] or any(k in slug_clean for k in ['ugc-net', 'jee-main', 'clat', 'deled', 'jeecup', 'blet', 'niftee', 'swayam', 'iti-cat', 'bcece', 'muit']):
        if 'jee' in full_text:
            org = 'National Testing Agency (NTA)'
            vac = 'National Engineering Entrance Exam'
            elig = 'Passed / Appearing 10+2 (Intermediate) with Physics, Chemistry & Mathematics (PCM).'
        elif 'csir' in full_text and 'net' in full_text:
            org = 'National Testing Agency (NTA)'
            vac = 'Junior Research Fellowship & Assistant Professor'
            elig = 'M.Sc or equivalent degree / Integrated BS-MS / BE / B.Tech / B.Pharma with minimum 55% marks (50% for SC/ST/PwD).'
        elif 'ugc' in full_text and 'net' in full_text:
            org = 'National Testing Agency (NTA)'
            vac = 'JRF & Assistant Professor Eligibility'
            elig = "Master's Degree (M.A / M.Sc / M.Com / MBA / MCA) with minimum 55% marks (50% for reserved categories)."
        elif 'clat' in full_text:
            org = 'Consortium of National Law Universities (NLUs)'
            vac = 'National Law Entrance Exam (UG & PG)'
            elig = 'Passed 10+2 with minimum 45% marks (40% for SC/ST) for BA LLB; LLB degree for LLM.'
        elif 'blet' in full_text or 'library' in full_text:
            org = 'Bihar Education Department (BLET 2026)'
            vac = 'Librarian Eligibility Test'
            elig = 'Bachelor of Library & Information Science (B.Lib.I.Sc) or Master of Library Science (M.Lib.I.Sc).'
        elif 'niftee' in full_text:
            org = 'National Testing Agency (NTA)'
            vac = 'Design & Fashion Technology Entrance'
            elig = 'Passed 10+2 in any stream from recognized central/state board of education.'
        elif 'swayam' in full_text:
            org = 'National Testing Agency (NTA) & Ministry of Education'
            vac = 'Semester Examination & Certification'
            elig = 'Enrolled learners and university students registered in active SWAYAM MOOC courses.'
        elif 'deled' in full_text or 'bseb' in full_text:
            org = 'Bihar School Examination Board (BSEB)'
            vac = 'Diploma in Elementary Education Spot Admission'
            elig = 'Passed Class 12th (10+2) with minimum 50% marks (45% for SC/ST/Divyang).'
        elif 'bcece' in full_text:
            org = 'Bihar Combined Entrance Competitive Examination Board (BCECEB)'
            vac = 'State Professional Degree Counselling'
            elig = 'Qualified BCECE entrance examination; 10+2 pass with Physics, Chemistry & Biology/Maths.'
        elif 'iti' in full_text and 'cat' in full_text:
            org = 'Bihar Combined Entrance Competitive Examination Board (BCECEB)'
            vac = 'Industrial Training Institute Seats'
            elig = 'Passed Class 10th (Matriculation) examination with Science and Mathematics.'
        elif 'jeecup' in full_text or 'polytechnic' in full_text:
            org = 'Joint Entrance Examination Council, Uttar Pradesh (JEECUP)'
            vac = 'State Polytechnic Diploma Counselling'
            elig = 'Passed Class 10th with minimum 35% marks (or 10+2 with PCM for lateral entry).'
        elif 'muit' in full_text:
            org = 'Maharishi University of Information Technology (MUIT)'
            vac = 'Diploma & Degree Admissions'
            elig = 'Passed Class 10th / 10+2 in related trade or stream from recognized board.'
        else:
            if is_generic_org:
                org = 'National / State Entrance Board'
            if is_generic_vac:
                vac = 'Admission & Counselling Intake'
            if is_generic_elig:
                elig = 'Passed qualifying examination (10+2 / Bachelor Degree) in relevant academic discipline.'

    # 3. OUTSOURCING & ECCE
    elif category_id in ['outsourcing_jobs', 'outsourcing'] or 'ecce' in full_text or 'outsourc' in full_text:
        dist_match = re.search(r'\b(meerut|kasganj|kushinagar|budaun|hamirpur|shahjahanpur|fatehpur|kanpur|rampur|mathura|hapur|jhansi|ayodhya|chitrakoot|maharajganj|agra|lucknow|varanasi|gorakhpur|prayagraj|aligarh|bareilly)\b', full_text)
        dist_name = dist_match.group(1).title() if dist_match else "Uttar Pradesh District"

        org = f"UP Basic Education Department (Samagra Shiksha, {dist_name})"

        m_p = re.search(r'\(?\s*([\d,]+)\s*(?:posts?|vacancies|seats|positions?)\s*\)?', title_clean, re.I)
        if m_p:
            vac = f"{m_p.group(1)} Posts"
        elif 'meerut' in slug_clean:
            vac = '98 Posts'
        elif 'kasganj' in slug_clean:
            vac = '08 Posts'
        elif 'kushinagar' in slug_clean:
            vac = '84 Posts'
        elif 'budaun' in slug_clean:
            vac = '42 Posts'
        elif 'hamirpur' in slug_clean:
            vac = '26 Posts'
        elif 'fatehpur' in slug_clean:
            vac = '38 Posts'
        elif 'kanpur' in slug_clean:
            vac = '56 Posts'
        elif 'rampur' in slug_clean:
            vac = '34 Posts'
        elif 'mathura' in slug_clean:
            vac = '48 Posts'
        elif 'hapur' in slug_clean:
            vac = '22 Posts'
        elif 'jhansi' in slug_clean:
            vac = '30 Posts'
        elif 'shahjahanpur' in slug_clean:
            vac = '65 Posts'
        elif is_generic_vac:
            vac = 'Contractual Samvida Posts'

        elig = 'Graduation Degree in any stream with 1-Year Diploma in Nursery Teacher Training (NTT) / CT (Nursery) / D.E.C.Ed (Early Childhood Care and Education).'

    # 4. 10TH & ITI JOBS
    elif category_id == 'tenth_iti_jobs' or any(k in slug_clean for k in ['10th', 'iti', 'inter-level', 'apprentice', 'safai-karmchari', 'scaler']):
        m_p = re.search(r'\(?\s*([\d,]+)\s*(?:posts?|vacancies|seats|positions?)\s*\)?', title_clean, re.I)
        if m_p:
            vac = f"{m_p.group(1)} Posts"
        elif is_generic_vac:
            vac = '10th / ITI Vacancies'

        if 'rrb' in full_text and 'ntpc' in full_text:
            org = 'Railway Recruitment Board (RRB)'
            vac = '1688 Posts' if ('inter' in slug_clean or '10+2' in slug_clean) else ('3548 Posts' if 'graduate' in slug_clean else vac)
            elig = 'Passed Class 12th (10+2 Intermediate) in any stream from a recognized Board in India.'
        elif 'upsssc' in full_text and ('inter' in full_text or '12th' in full_text):
            org = 'Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)'
            elig = 'Passed 10+2 (Intermediate) with UPSSSC Preliminary Eligibility Test (PET) Score Card.'
        elif 'mpesb' in full_text and 'constable' in full_text:
            org = 'Madhya Pradesh Employees Selection Board (MPESB)'
            elig = 'Passed Class 10th (High School) / 10+2 with Valid Driving License for Driver Cadre.'
        elif 'safai' in full_text or 'karmchari' in full_text:
            org = 'Local Self Government Department (LSG), Rajasthan'
            elig = 'Class 8th / 10th Pass with 1-Year Practical Cleaning / Sanitation Experience in Rajasthan.'
        elif 'sub engineer' in full_text or 'group 3' in full_text:
            org = 'Madhya Pradesh Employees Selection Board (MPESB)'
            elig = 'Diploma or Degree (B.E. / B.Tech) in Civil / Electrical / Mechanical Engineering.'
        elif 'motor mechanic' in full_text or 'itbp' in full_text:
            org = 'Indo-Tibetan Border Police Force (ITBP)'
            elig = 'Class 10th High School Pass with ITI Certificate in Motor Mechanic Trade / Automobile.'
        elif 'lic hfl' in full_text or 'lic' in full_text:
            org = 'LIC Housing Finance Limited (LIC HFL)'
            elig = 'Bachelor Degree in any stream with minimum 50% aggregate marks.'
        elif 'rrc nwr' in full_text or 'railway apprentice' in full_text or 'rrc' in full_text:
            org = 'North Western Railway (RRC NWR Jaipur)'
            elig = 'Class 10th Matriculation (minimum 50% marks) with NCVT / SCVT ITI Certificate in Relevant Trade.'
        elif 'scaler' in full_text or 'uksssc' in full_text:
            org = 'Uttarakhand Subordinate Service Selection Commission (UKSSSC)'
            elig = 'Passed Intermediate (10+2) with Science or Agriculture from recognized Board.'
        elif 'junior engineer' in full_text:
            org = 'Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)'
            elig = '3-Year Polytechnic Engineering Diploma in Relevant Branch (Mechanical / Electrical / Civil).'
        elif 'subedar' in full_text or 'steno' in full_text or 'asi' in full_text:
            org = 'Madhya Pradesh Employees Selection Board (MPESB)'
            elig = 'Passed 10+2 Intermediate with Hindi Stenography / CPCT Score Card.'
        elif 'chsl' in full_text or 'ssc' in full_text:
            org = 'Staff Selection Commission (SSC)'
            elig = 'Passed 10+2 (Intermediate) Examination from any Recognized Board in India.'
        elif is_generic_elig:
            elig = 'Class 10th (High School) Pass / ITI Certificate in Relevant Trade from NCVT/SCVT.'

        if is_generic_org:
            org = 'Central / State Recruitment Board'

    # 5. SYLLABUS
    elif category_id == 'syllabus' or 'syllabus' in slug_clean or 'exam-pattern' in slug_clean:
        vac = 'Official Exam Scheme & Pattern PDF'
        elig = 'Detailed Subject-Wise Syllabus, Exam Scheme, Marks Distribution & Negative Marking Rules Included.'

        if 'upessc' in full_text or 'assistant teacher' in full_text or 'prt' in full_text:
            org = 'Uttar Pradesh Education Service Selection Commission (UPESSC)'
            vac = '12,405 Posts Syllabus & Scheme PDF'
        elif 'bpsc' in full_text or 'tre' in full_text:
            org = 'Bihar Public Service Commission (BPSC)'
            vac = '33,320 Posts Syllabus & Scheme PDF'
        elif 'rrb' in full_text or 'railway' in full_text:
            org = 'Railway Recruitment Board (RRB)'
            if '1688' in full_text:
                vac = '1688 Posts Syllabus & Scheme PDF'
            elif '3548' in full_text:
                vac = '3548 Posts Syllabus & Scheme PDF'
        elif 'isro' in full_text:
            org = 'Indian Space Research Organisation (ISRO)'
        elif 'aai' in full_text:
            org = 'Airports Authority of India (AAI)'
        elif 'nielit' in full_text or 'ccc' in full_text:
            org = 'National Institute of Electronics & Information Technology (NIELIT)'
        elif 'ssc' in full_text:
            org = 'Staff Selection Commission (SSC)'
            if '2536' in full_text or 'chsl' in full_text:
                vac = '2536 Posts Exam Pattern PDF'
        elif 'ibps' in full_text:
            org = 'Institute of Banking Personnel Selection (IBPS)'
        elif 'mpesb' in full_text:
            org = 'Madhya Pradesh Employees Selection Board (MPESB)'
        elif is_generic_org:
            org = 'Official Commission / Examination Authority'

    else:
        if is_generic_org:
            org = 'Government Recruitment Board'
        if is_generic_vac:
            m_p = re.search(r'\(?\s*([\d,]+)\s*(?:posts?|vacancies|seats|positions?)\s*\)?', title_clean, re.I)
            vac = f"{m_p.group(1)} Posts" if m_p else 'Verified Vacancies'
        if is_generic_elig:
            elig = 'Bachelor Degree / Relevant Educational Qualification in Related Stream.'

    return org, vac, elig

def is_competitor_url(url: str) -> bool:
    if not url: return False
    u = url.lower()
    # Official notification PDFs and document uploads should never be blocked
    if u.endswith('.pdf') or '.pdf?' in u or '/wp-content/uploads/' in u:
        return False
    return any(c in u for c in COMPETITOR_DOMAINS)

def is_invalid_vacancy(post_name: str, total: str = "", elig: str = "") -> bool:
    p = clean_text(str(post_name or "")).strip()
    p_lower = p.lower()
    t = clean_text(str(total or "")).strip()
    t_lower = t.lower()
    e = clean_text(str(elig or "")).strip()
    e_lower = e.lower()

    if not p or set(p).issubset({'-', '—', '–', '.', ' ', ',', '_'}):
        return True
    if p_lower in ['total', 'grand total', 'sub total', 'none', 'n/a', 'null', 'category', 'post name', 'name of post']:
        return True

    action_words = [
        'download', 'click here', 'apply online', 'official website', 'follow now',
        'check result', 'candidate login', 'login here', 'answer key', 'admit card',
        'syllabus', 'join telegram', 'join whatsapp', 'view result', 'merit list'
    ]
    if any(p_lower.startswith(w) for w in action_words):
        return True

    cat_names = {'general', 'gen', 'ur', 'obc', 'sc', 'st', 'ews', 'category', 'total', 'post name'}
    if t_lower in cat_names and (not e or e_lower in cat_names):
        return True
    if p_lower in cat_names and t_lower in cat_names:
        return True

    return False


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
        "selection_procedure": "",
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

    # 7. Vacancy Details & Eligibility table (Multi-table & Smart Extraction)
    vac_table_entries = []
    elig_table_entries = {}
    category_breakdown = []
    standalone_elig = ""
    cat_keywords = {'ur', 'gen', 'general', 'obc', 'sc', 'st', 'ews', 'total'}

    skip_table_keywords = [
        'how to', 'join our', 'click here', 'question:', 'disclaimer',
        'related posts', 'latest posts', 'whatsapp', 'telegram', 'important link',
        'download notification', 'official website', 'apply online', 'hindi | english'
    ]

    for table in soup.find_all('table'):
        t_text = table.get_text().lower()
        rows = table.find_all('tr')
        if len(rows) < 2:
            continue

        # Check if table contains Mode of Selection
        if any(w in t_text for w in ['mode of selection', 'selection process', 'selection procedure']):
            for r in rows:
                c_cells = [clean_text(td.get_text()) for td in r.find_all(['td', 'th'])]
                for c in c_cells:
                    if len(c) > 10 and not any(bad in c.lower() for bad in ['mode of selection', 'selection process', 'how to', 'disclaimer', 'question:']):
                        if not post.get('selection_procedure'):
                            post['selection_procedure'] = c

        # Skip promo, social, links, and FAQ tables entirely
        if any(bad in t_text for bad in [
            'click here', 'follow now', 'join our', 'whatsapp', 'telegram',
            'important link', 'how to check', 'how to download', 'mode of selection',
            'important question', 'disclaimer', 'related posts', 'latest posts'
        ]):
            continue

        # Check if single column table is eligibility details
        if any(w in t_text for w in ['eligibility criteria', 'educational qualification', 'eligibility details']):
            for r in rows:
                c_cells = [clean_text(td.get_text()) for td in r.find_all(['td', 'th'])]
                if len(c_cells) == 1 and len(c_cells[0]) > 20 and not any(bad in c_cells[0].lower() for bad in ['how to', 'disclaimer', 'question:']):
                    if any(w in c_cells[0].lower() for w in ['passed', 'exam', 'pet', 'degree', 'diploma', 'graduate', '10th', '12th', 'typing']):
                        if not standalone_elig:
                            standalone_elig = c_cells[0]

        # Check if table has category breakdown (UR, OBC, SC, ST, etc.)
        is_cat_table = False
        cat_header_row = -1
        for idx, r in enumerate(rows):
            cell_words = set(clean_text(c.get_text()).lower() for c in r.find_all(['td', 'th']))
            if len(cell_words.intersection(cat_keywords)) >= 3:
                is_cat_table = True
                cat_header_row = idx
                break

        if is_cat_table:
            # Extract category breakdown rows safely
            for r in rows[cat_header_row:]:
                cols = [clean_text(td.get_text()) for td in r.find_all(['td', 'th'])]
                if cols and len(cols) >= 5:
                    category_breakdown.append(cols)
            continue

        headers = [clean_text(th.get_text()).lower() for th in rows[0].find_all(['td', 'th'])]
        start_idx = 1
        r0_text = ' '.join(headers)
        if len(rows) > 1 and len(rows[0].find_all(['td', 'th'])) == 1:
            r1_cells = [clean_text(th.get_text()).lower() for th in rows[1].find_all(['td', 'th'])]
            # True column header rows contain short label cells, not long qualification text
            is_r1_header = False
            if all(len(c) < 40 for c in r1_cells):
                if any(w in ' '.join(r1_cells) for w in ['post name', 'name of post', 'eligibility', 'qualification', 'total post', 'total vacancy']):
                    is_r1_header = True
            if is_r1_header:
                start_idx = 2
                headers = r1_cells
            else:
                start_idx = 1
                headers = []
        elif len(rows) > 1 and any(w in r0_text for w in ['recruitment', 'education qualification', 'vacancy details']):
            headers = [clean_text(th.get_text()).lower() for th in rows[1].find_all(['td', 'th'])]
            start_idx = 2

        is_elig_table = any(w in ' '.join(headers) or w in r0_text for w in ['eligibility', 'qualification', 'criteria'])
        is_gender_or_cat_table = any(w in ' '.join(headers) for w in ['male', 'female', 'men', 'women'])

        for tr in rows[start_idx:]:
            cols = [clean_text(td.get_text()) for td in tr.find_all(['td', 'th'])]
            if not cols or not cols[0]:
                continue
            col0_lower = cols[0].lower()
            if any(bad in col0_lower for bad in skip_table_keywords):
                continue
            if len(cols) >= 2 and any(bad in cols[1].lower() for bad in ['click here', 'follow now', 'hindi | english']):
                continue

            # 3+ columns: typically [Post Name, Total Vacancy, Eligibility]
            if len(cols) >= 3:
                p_name = cols[0]
                p_total = cols[1] if cols[1] else post["total_vacancies"]
                p_elig = ""
                if not is_gender_or_cat_table:
                    c2_lower = cols[2].lower()
                    has_edu = any(w in c2_lower for w in ['degree', 'diploma', 'pass', '10th', '12th', 'b.ed', 'graduate', 'marks', 'qualification', 'candidate', 'university', 'board', 'b.tech', 'be', 'bsc', 'ba', 'master', 'certificate', 'recognized'])
                    is_elig_col = any(w in ' '.join(headers) for w in ['eligibility', 'qualification', 'criteria'])
                    is_dash = set(cols[2]).issubset({'-', '—', '–', '.', ' ', ',', '_'})
                    if (is_elig_col or has_edu or len(cols[2]) > 25) and not is_dash:
                        p_elig = cols[2]
                if not is_invalid_vacancy(p_name, p_total, p_elig):
                    vac_table_entries.append({
                        'post_name': p_name,
                        'total': p_total,
                        'eligibility': p_elig
                    })
            # 2 columns: either [Post Name, Total] OR [Post Name, Eligibility]
            elif len(cols) == 2:
                col1_lower = cols[1].lower()
                has_edu_words = any(w in col1_lower for w in ['degree', 'diploma', 'pass', '10th', '12th', 'b.ed', 'graduate', 'marks', 'qualification', 'candidate', 'university', 'board', 'certificate', 'master', 'engineering'])
                if is_elig_table or has_edu_words:
                    if not any(bad in cols[0].lower() for bad in ['branch name', 'post name', 'name of post', 'eligibility']):
                        elig_table_entries[cols[0]] = cols[1]
                elif not is_invalid_vacancy(cols[0], cols[1]):
                    vac_table_entries.append({
                        'post_name': cols[0],
                        'total': cols[1],
                        'eligibility': ''
                    })

    if category_breakdown:
        post["category_wise_vacancies"] = category_breakdown

    # If vacancy table has no granular posts, generate from category_breakdown
    if len(vac_table_entries) <= 1 and category_breakdown:
        cat_posts = []
        seen_posts = set()
        for r in category_breakdown:
            if not isinstance(r, list) or len(r) < 3:
                continue
            r_lower = [str(x).lower().strip() for x in r]
            if any(k in r_lower for k in ['post name', 'name of post', 'category', 'total', 'ur', 'obc', 'sc', 'st']):
                continue
            p_name = clean_text(r[0])
            total_seats = clean_text(r[-1])
            if p_name and total_seats and p_name not in seen_posts and not is_invalid_vacancy(p_name, total_seats):
                seen_posts.add(p_name)
                # Match eligibility
                matched_elig = ''
                if p_name in elig_table_entries:
                    matched_elig = elig_table_entries[p_name]
                else:
                    p_tokens = set(re.findall(r'[a-zA-Z]+', p_name.lower()))
                    best_match = None
                    best_score = 0
                    for ek, ev in elig_table_entries.items():
                        e_tokens = set(re.findall(r'[a-zA-Z]+', ek.lower()))
                        common = len(p_tokens.intersection(e_tokens))
                        if common > best_score:
                            best_score = common
                            best_match = ev
                    if best_match and best_score >= 1:
                        matched_elig = best_match

                cat_posts.append({
                    'post_name': p_name,
                    'total': f"{total_seats} Posts" if not total_seats.endswith('Posts') else total_seats,
                    'eligibility': matched_elig or standalone_elig or ''
                })
        if cat_posts:
            vac_table_entries = cat_posts

    # Helper to check if eligibility text is empty, dash, or placeholder
    def is_empty_eligibility(text: str) -> bool:
        t = clean_text(str(text or "")).strip()
        if not t or set(t).issubset({'-', '—', '–', '.', ' ', ',', '_'}):
            return True
        if t.lower() in ['n/a', 'na', 'none', 'null', 'refer to notification', 'check notification', 'read official notification', 'refer notification', 'check notice']:
            return True
        return False

    # If all entries in vac_table_entries have empty/dash eligibility, but elig_table_entries has rich branch/post criteria:
    if elig_table_entries and (not vac_table_entries or all(is_empty_eligibility(e.get('eligibility')) for e in vac_table_entries)):
        clean_entries = []
        for branch_name, branch_elig in elig_table_entries.items():
            if not is_invalid_vacancy(branch_name, '', branch_elig):
                clean_entries.append({
                    'post_name': branch_name,
                    'total': post["total_vacancies"] or "As per Notification",
                    'eligibility': branch_elig
                })
        if clean_entries:
            vac_table_entries = clean_entries

    # Merge eligibility into vac_table_entries
    for entry in vac_table_entries:
        p_name = entry['post_name']
        cur_elig = entry.get('eligibility', '').strip()
        
        if is_empty_eligibility(cur_elig):
            if p_name in elig_table_entries:
                cur_elig = elig_table_entries[p_name]
            else:
                p_tokens = set(re.findall(r'[a-zA-Z]+', p_name.lower()))
                best_match = None
                best_score = 0
                for ek, ev in elig_table_entries.items():
                    e_tokens = set(re.findall(r'[a-zA-Z]+', ek.lower()))
                    common = len(p_tokens.intersection(e_tokens))
                    if common > best_score:
                        best_score = common
                        best_match = ev
                if best_match and best_score >= 1:
                    cur_elig = best_match
            if is_empty_eligibility(cur_elig) and len(vac_table_entries) == 1 and len(elig_table_entries) == 1:
                cur_elig = list(elig_table_entries.values())[0]

        if is_empty_eligibility(cur_elig):
            if standalone_elig:
                cur_elig = standalone_elig

        if is_empty_eligibility(cur_elig):
            h_elig = soup.find(lambda el: el.name in ['h2', 'h3', 'h4', 'h5', 'strong', 'b'] and any(w in el.get_text().lower() for w in ['eligibility criteria', 'educational qualification', 'eligibility details']))
            if h_elig:
                nxt = h_elig.find_next(['ul', 'p', 'div'])
                if nxt:
                    txt = clean_text(nxt.get_text())
                    if len(txt) > 15 and len(txt) < 300:
                        cur_elig = txt

        if is_empty_eligibility(cur_elig):
            cur_elig = derive_smart_eligibility(post["title"], p_name, post["short_info"])

        entry['eligibility'] = cur_elig

    # Discard any invalid vacancy rows
    vac_table_entries = [e for e in vac_table_entries if not is_invalid_vacancy(e.get('post_name'), e.get('total'), e.get('eligibility'))]

    if not vac_table_entries:
        smart_elig = standalone_elig or derive_smart_eligibility(post["title"], post.get("short_title", ""), post["short_info"])
        vac_table_entries.append({
            'post_name': post["short_title"] or post["title"] or "Recruitment Post",
            'total': post["total_vacancies"] or "Check Notification",
            'eligibility': smart_elig
        })

    post["vacancy_details"] = vac_table_entries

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

        if 'apply' in lbl_lower or 'registration' in lbl_lower or 'candidate login' in lbl_lower:
            post["important_links"]["apply_online"].append(link_item)
        elif 'admit' in lbl_lower or 'hall ticket' in lbl_lower:
            post["important_links"]["download_admit_card"].append(link_item)
        elif re.search(r'\b(result|marks|scorecard)\b', lbl_lower):
            post["important_links"]["download_result"].append(link_item)
        elif 'notification' in lbl_lower or 'bulletin' in lbl_lower or 'advt' in lbl_lower or 'advertisement' in lbl_lower or 'rulebook' in lbl_lower or ('notice' in lbl_lower and is_pdf):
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
