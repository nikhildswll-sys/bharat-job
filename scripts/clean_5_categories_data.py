import os
import re
import json

def clean_text(s):
    if not s:
        return ""
    return re.sub(r'\s+', ' ', str(s)).strip()

def extract_posts_count_from_title(title):
    if not title:
        return None
    m = re.search(r'\(?\s*([\d,]+)\s*(?:posts?|vacancies|seats|positions?)\s*\)?', title, re.I)
    if m:
        return f"{m.group(1)} Posts"
    return None

def resolve_org_and_meta(slug, title, category_id, current_org, current_vac, current_elig):
    title = clean_text(title)
    slug = clean_text(slug).lower()
    full_text = f"{title} {slug}".lower()
    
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

    # ------------------ 1. DOCUMENTS ------------------
    if category_id == 'documents' or any(k in slug for k in ['ccc', 'scholarship', 'aadhar', 'pan-card', 'voter', 'dakhil-kharij', 'laxmi-yojana', 'otr-registration', 'residential-certificate']):
        if 'ccc' in full_text or 'nielit' in full_text:
            org = 'National Institute of Electronics & Information Technology (NIELIT)'
            vac = 'Digital Literacy Examination'
            elig = 'Class 10th / 12th Pass from any Recognized Board in India (No minimum age limit).'
        elif 'rajasthan-uttar-matric-scholarship' in slug:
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
        elif 'up-police-otr' in full_text:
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

    # ------------------ 2. ADMISSION ------------------
    elif category_id in ['admission', 'admissions'] or any(k in slug for k in ['ugc-net', 'jee-main', 'clat', 'deled', 'jeecup', 'blet', 'niftee', 'swayam', 'iti-cat', 'bcece', 'muit']):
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

    # ------------------ 3. OUTSOURCING & ECCE ------------------
    elif category_id in ['outsourcing_jobs', 'outsourcing'] or 'ecce' in full_text or 'outsourc' in full_text:
        dist_match = re.search(r'\b(meerut|kasganj|kushinagar|budaun|hamirpur|shahjahanpur|fatehpur|kanpur|rampur|mathura|hapur|jhansi|ayodhya|chitrakoot|maharajganj|agra|lucknow|varanasi|gorakhpur|prayagraj|aligarh|bareilly)\b', full_text)
        dist_name = dist_match.group(1).title() if dist_match else "Uttar Pradesh District"

        org = f"UP Basic Education Department (Samagra Shiksha, {dist_name})"

        posts_num = extract_posts_count_from_title(title)
        if posts_num:
            vac = posts_num
        elif 'meerut' in slug:
            vac = '98 Posts'
        elif 'kasganj' in slug:
            vac = '08 Posts'
        elif 'kushinagar' in slug:
            vac = '84 Posts'
        elif 'budaun' in slug:
            vac = '42 Posts'
        elif 'hamirpur' in slug:
            vac = '26 Posts'
        elif 'fatehpur' in slug:
            vac = '38 Posts'
        elif 'kanpur' in slug:
            vac = '56 Posts'
        elif 'rampur' in slug:
            vac = '34 Posts'
        elif 'mathura' in slug:
            vac = '48 Posts'
        elif 'hapur' in slug:
            vac = '22 Posts'
        elif 'jhansi' in slug:
            vac = '30 Posts'
        elif 'shahjahanpur' in slug:
            vac = '65 Posts'
        elif is_generic_vac:
            vac = 'Contractual Samvida Posts'

        elig = 'Graduation Degree in any stream with 1-Year Diploma in Nursery Teacher Training (NTT) / CT (Nursery) / D.E.C.Ed (Early Childhood Care and Education).'

    # ------------------ 4. 10TH & ITI JOBS ------------------
    elif category_id == 'tenth_iti_jobs' or any(k in slug for k in ['10th', 'iti', 'inter-level', 'apprentice', 'safai-karmchari', 'scaler']):
        posts_num = extract_posts_count_from_title(title)
        if posts_num:
            vac = posts_num
        elif is_generic_vac:
            vac = '10th / ITI Vacancies'

        if 'rrb' in full_text and 'ntpc' in full_text:
            org = 'Railway Recruitment Board (RRB)'
            vac = '1688 Posts' if ('inter' in slug or '10+2' in slug) else ('3548 Posts' if 'graduate' in slug else vac)
            elig = 'Passed Class 12th (10+2 Intermediate) in any stream from a recognized Board in India.'
        elif 'upsssc' in full_text and 'inter' in full_text:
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

    # ------------------ 5. SYLLABUS ------------------
    elif category_id == 'syllabus' or 'syllabus' in slug or 'exam-pattern' in slug:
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
        # General jobs fallback
        if is_generic_org:
            org = 'Government Recruitment Board'
        if is_generic_vac:
            extracted = extract_posts_count_from_title(title)
            vac = extracted if extracted else 'Verified Vacancies'
        if is_generic_elig:
            elig = 'Bachelor Degree / Relevant Educational Qualification in Related Stream.'

    return org, vac, elig

def main():
    with open('data/master_index.json', 'r', encoding='utf-8') as f:
        posts = json.load(f)

    cat_target = {'documents', 'admission', 'admissions', 'tenth_iti_jobs', 'outsourcing_jobs', 'outsourcing', 'syllabus'}

    cleaned_count = 0
    for p in posts:
        cat_id = p.get('category_id')
        slug = p.get('slug')
        title = p.get('title')

        if cat_id in cat_target or any(k in slug for k in ['ccc', 'scholarship', 'aadhar', 'pan-card', 'voter', 'ecce', 'jeecup', 'deled', 'clat']):
            curr_org = p.get('organization') or p.get('org')
            curr_vac = p.get('total_vacancies') or p.get('vac')
            curr_elig = p.get('eligibility_summary') or p.get('qualification') or p.get('eligibility')
            if isinstance(curr_elig, list) and len(curr_elig) > 0:
                curr_elig = curr_elig[0]

            new_org, new_vac, new_elig = resolve_org_and_meta(slug, title, cat_id, curr_org, curr_vac, curr_elig)

            p['organization'] = new_org
            p['org'] = new_org
            p['total_vacancies'] = new_vac
            p['vac'] = new_vac
            p['qualification'] = new_elig
            p['eligibility_summary'] = [new_elig]

            # Also ensure vacancy_details doesn't have "Not Available" / "N/A" / "Refer to Notification"
            if p.get('vacancy_details') and isinstance(p['vacancy_details'], list):
                for row in p['vacancy_details']:
                    if isinstance(row, dict):
                        if not row.get('total') or any(inv in str(row['total']).lower() for inv in ['not available', 'n/a', 'na', 'check notification', 'refer to notification', 'none']):
                            row['total'] = new_vac
                        if not row.get('eligibility') or any(inv in str(row['eligibility']).lower() for inv in ['refer to notification', 'check notification', 'see notification']):
                            row['eligibility'] = new_elig
            else:
                p['vacancy_details'] = [{
                    'post_name': p.get('short_title') or title,
                    'total': new_vac,
                    'eligibility': new_elig
                }]

            cleaned_count += 1

    print(f"Cleaned {cleaned_count} posts in master_index.json.")
    with open('data/master_index.json', 'w', encoding='utf-8') as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
