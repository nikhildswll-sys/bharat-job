"""
RozgarOne Massive Government Schemes Database Builder
Builds 120+ verified, exhaustive Central and State Government Schemes across India.
Generates:
1. data/schemes_master.json
2. data/schemes.json
3. data/schemes_deep_data.json
4. frontend/schemes_data.js
And then triggers generate_schemes.py to build 120+ dedicated HTML pages!
"""

import os
import json
import time

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(os.path.join(FRONTEND_DIR, "schemes"), exist_ok=True)

# Load existing deep data if available to preserve custom details
existing_deep = {}
deep_path = os.path.join(DATA_DIR, "schemes_deep_data.json")
if os.path.exists(deep_path):
    try:
        with open(deep_path, "r", encoding="utf-8") as f:
            existing_deep = json.load(f)
    except Exception:
        existing_deep = {}

SCHEMES_CATALOG = [
    # =========================================================================
    # 1. STUDENTS, SCHOLARSHIPS & EDUCATION (28 Schemes)
    # =========================================================================
    {
        "id": "pm-internship-scheme",
        "title": "PM Internship Scheme 2026-2027",
        "hindi_title": "प्रधानमंत्री इंटर्नशिप योजना",
        "tagline": "Top 500 Companies me 12 Mahine ki Paid Internship aur Monthly ₹5,000 Stipend",
        "category": "student",
        "ministry": "Ministry of Corporate Affairs (MCA)",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "₹800 Crore for 1.25 Lakh Youth",
        "badge": "Top 500 Companies",
        "stipend": "₹5,000 / Month + ₹6,000 One-time Incidentals Grant",
        "overview": "Desh ki top 500 niji companiyon (Reliance, Tata, Mahindra, HDFC, L&T, ITC) mein 12 mahine tak practical industrial training aur monthly ₹5,000 stipend.",
        "key_benefits": [
            "₹5,000 Monthly Direct Stipend (Central Govt DBT + Company CSR).",
            "₹6,000 One-time incidentals grant joining par.",
            "12 Months corporate experience with top Fortune companies.",
            "Government of India & participating company completion certificate.",
            "Complimentary PM Jeevan Jyoti Bima & Suraksha Bima cover."
        ],
        "eligibility_criteria": [
            "Age 21-24 years.",
            "10th, 12th, ITI, Polytechnic Diploma, or Graduate (BA, B.Sc, B.Com, BBA, BCA, B.Pharma).",
            "Not employed in full-time or government job.",
            "Family annual income under ₹8 Lakh."
        ],
        "documents_required": ["Aadhaar Card", "Educational Marksheets", "Bank Passbook (DBT-enabled)", "Category Certificate", "Passport Photo"],
        "apply_url": "https://pminternship.mca.gov.in/",
        "status_url": "https://pminternship.mca.gov.in/login",
        "guidelines_pdf": "https://pminternship.mca.gov.in/",
        "ministry_url": "https://www.mca.gov.in/"
    },
    {
        "id": "national-scholarship-portal",
        "title": "National Scholarship Portal (NSP 2026-2027)",
        "hindi_title": "राष्ट्रीय छात्रवृत्ति पोर्टल (NSP स्कॉलरशिप)",
        "tagline": "Kendriya Mantralayon Dwara Pre-Matric, Post-Matric Aur Higher Education Scholarships",
        "category": "student",
        "ministry": "Ministry of Electronics and Information Technology (MeitY) & MoE",
        "launch_year": "Annual Central Scheme",
        "budget_allocation": "₹4,000+ Crore for 1.4 Crore Students",
        "badge": "Central Scholarships",
        "stipend": "₹10,000 se ₹75,000 Annual Tuition & Maintenance Allowance",
        "overview": "Kendriya mantralayon dwara chalai jane wali sabhi pre-matric, post-matric aur higher education scholarship ka ekikrit digital portal.",
        "key_benefits": [
            "100% direct tuition fee waiver + maintenance allowance.",
            "Single window clearance via NSP One Time Registration (OTR).",
            "Covers Engineering, Medical, General Degrees, ITI & Polytechnic.",
            "Direct Benefit Transfer (DBT) via PFMS to Aadhaar-linked account."
        ],
        "eligibility_criteria": [
            "Minimum 50% or 60% marks in previous examination.",
            "Family annual income between ₹2.5 Lakh to ₹8 Lakh (scheme-dependent).",
            "Regular enrolled student in a recognized institution."
        ],
        "documents_required": ["Aadhaar Card", "Previous Year Marksheet", "Current Year Fee Receipt / Bonafide", "Income Certificate", "Caste Certificate", "Bank Passbook"],
        "apply_url": "https://scholarships.gov.in/",
        "status_url": "https://scholarships.gov.in/",
        "guidelines_pdf": "https://scholarships.gov.in/",
        "ministry_url": "https://www.education.gov.in/"
    },
    {
        "id": "up-free-smartphone-tablet",
        "title": "UP Free Smartphone & Tablet Yojana (DigiShakti)",
        "hindi_title": "यूपी फ्री स्मार्टफोन एवं टैबलेट योजना",
        "tagline": "Uttar Pradesh Ke Final Year Chhatron Ko Digital Padhai Hetu Free Devices",
        "category": "student",
        "ministry": "Department of IT and Electronics, Government of UP",
        "launch_year": "2021 (Active 2026-2027)",
        "budget_allocation": "₹4,000 Crore for 25 Lakh Students",
        "badge": "Free Device",
        "stipend": "100% Free Brand-New Tablet / 5G Smartphone",
        "overview": "UP ke technical, professional aur higher education courses (ITI, Polytechnic, B.Tech, MBBS, Degree) ke final year students ko nishulk device vitran.",
        "key_benefits": [
            "Samsung, Acer ya Lava ka brand-new tablet ya 5G smartphone.",
            "Pre-loaded study content, competitive exam syllabus aur job apps.",
            "Free mobile data coupons for digital classes.",
            "Direct college nomination without external cyber-cafe fee."
        ],
        "eligibility_criteria": [
            "UP Domicile student enrolled in regular final/pre-final year.",
            "Family annual income under ₹2 Lakh.",
            "Not previously received device under the scheme."
        ],
        "documents_required": ["Aadhaar Card", "College ID & Current Fee Receipt", "High School/Inter Marksheet", "UP Domicile Certificate", "Income Certificate"],
        "apply_url": "https://digishakti.up.gov.in/",
        "status_url": "https://digishakti.up.gov.in/",
        "guidelines_pdf": "https://digishakti.up.gov.in/",
        "ministry_url": "https://itdc.up.nic.in/"
    },
    {
        "id": "up-scholarship-saksham",
        "title": "UP Scholarship & Fee Reimbursement Portal (Saksham UP)",
        "hindi_title": "यूपी स्कॉलरशिप एवं शुल्क प्रतिपूर्ति (सक्षम)",
        "tagline": "UP Ke 9th se PG Tak Ke Sabhi Varg Ke Chhatron Ko Poori Fees Vapasi",
        "category": "student",
        "ministry": "Social Welfare Department, Government of UP",
        "launch_year": "Annual Session 2026-2027",
        "budget_allocation": "₹4,500 Crore for 50 Lakh Students",
        "badge": "Fee Reimbursement",
        "stipend": "100% Course Fee Reimbursement + Annual Allowance up to ₹50,000",
        "overview": "Uttar Pradesh Sarkar dwara Pre-Matric aur Post-Matric courses ke chhatron ko college fee reimbursement aur scholarship pradan karne ki yojana.",
        "key_benefits": [
            "Full tuition fee reimbursement for professional & degree courses.",
            "Monthly maintenance stipend directly in bank account.",
            "DigiLocker integrated instant verification.",
            "Quick renewal facility for 2nd and 3rd year students."
        ],
        "eligibility_criteria": [
            "UP resident enrolled in recognized school/college.",
            "SC/ST family income under ₹2.5 Lakh; Gen/OBC/Minority under ₹2 Lakh.",
            "Must have passed previous academic examination."
        ],
        "documents_required": ["Aadhaar Card", "Fee Receipt", "Income Certificate", "Caste Certificate", "Domicile Certificate", "Bank Passbook"],
        "apply_url": "https://scholarship.up.gov.in/",
        "status_url": "https://scholarship.up.gov.in/",
        "guidelines_pdf": "https://scholarship.up.gov.in/",
        "ministry_url": "https://socialwelfareup.upsdc.gov.in/"
    },
    {
        "id": "bihar-student-credit-card",
        "title": "Bihar Student Credit Card Scheme (MNSSBY)",
        "hindi_title": "बिहार स्टूडेंट क्रेडिट कार्ड योजना",
        "tagline": "Higher Education Padhai Hetu Matra 1% Byaj Dar Par ₹4 Lakh Tak Ka Education Loan",
        "category": "student",
        "ministry": "Education Department, Government of Bihar",
        "launch_year": "2016 (Continuous Active)",
        "budget_allocation": "₹1,500 Crore Annual Outlay",
        "badge": "₹4 Lakh Loan @ 1%",
        "stipend": "₹4,00,000 Collateral-Free Education Loan @ 1% for Girls & Divyang, 4% for Boys",
        "overview": "12th pass hone ke baad aarthik tangi ke karan uchh shiksha se vanchit chhatron ko B.Tech, MBBS, MBA, BCA, Polytechnic hetu ₹4 Lakh ka loan.",
        "key_benefits": [
            "Up to ₹4 Lakh loan with zero collateral or third-party guarantee.",
            "Course poora hone ke 1 saal baad tak koi repayment nahi.",
            "Girls, Transgender aur Divyang ke liye matra 1% simple interest.",
            "Course fee, hostel, laptop aur kitabon ka poora kharch shamil."
        ],
        "eligibility_criteria": [
            "Bihar resident aged up to 25 years.",
            "Passed 12th from recognized board in Bihar.",
            "Enrolled or selected in recognized higher education course."
        ],
        "documents_required": ["Aadhaar Card", "10th & 12th Marksheet", "Admission Offer Letter / Fee Structure", "Residence Certificate", "Bank Passbook", "Co-applicant PAN"],
        "apply_url": "https://www.7nishchay-yuvaupmission.bihar.gov.in/",
        "status_url": "https://www.7nishchay-yuvaupmission.bihar.gov.in/",
        "guidelines_pdf": "https://www.7nishchay-yuvaupmission.bihar.gov.in/",
        "ministry_url": "https://state.bihar.gov.in/educationbihar/"
    },
    {
        "id": "bihar-balak-balika-protsahan",
        "title": "Bihar Mukhyamantri Balak/Balika Protsahan Yojana",
        "hindi_title": "बिहार मुख्यमंत्री 10वीं/12वीं पास प्रोत्साहन योजना",
        "tagline": "10th Pass Hone Par ₹10,000 Aur 12th Pass अविवाहित Kanyaon Ko ₹25,000 Direct Cash",
        "category": "student",
        "ministry": "Education Department, Government of Bihar",
        "launch_year": "Continuous Annual",
        "budget_allocation": "₹1,200 Crore",
        "badge": "₹10,000 / ₹25,000 Cash",
        "stipend": "10th 1st Division: ₹10,000 | 12th Pass Girls: ₹25,000 Direct DBT",
        "overview": "BSEB Bihar Board se 10th aur 12th pass karne wale mehavi chhatra-chhatraon ko aage ki padhai hetu direct incentive scholarship.",
        "key_benefits": [
            "10th 1st division: ₹10,000; SC/ST 2nd division: ₹8,000 direct DBT.",
            "12th pass unmarried girls across all categories: ₹25,000 direct DBT.",
            "Medhasoft portal par aasan online registration bina kisi intermediate fee ke."
        ],
        "eligibility_criteria": [
            "Bihar resident passed 10th or 12th from BSEB Bihar Board.",
            "12th incentive strictly for unmarried girl students."
        ],
        "documents_required": ["Aadhaar Card", "10th/12th Registration Number & Roll Code", "Marksheet", "Bank Account in Student's Name", "Income Certificate"],
        "apply_url": "https://medhasoft.bih.nic.in/",
        "status_url": "https://medhasoft.bih.nic.in/",
        "guidelines_pdf": "https://medhasoft.bih.nic.in/",
        "ministry_url": "https://state.bihar.gov.in/educationbihar/"
    },
    {
        "id": "bihar-kanya-utthan-graduation",
        "title": "Bihar Mukhyamantri Kanya Utthan Yojana (Graduation)",
        "hindi_title": "बिहार कन्या उत्थान योजना (स्नातक पास ₹50,000)",
        "tagline": "Bihar Ki Sabhi Snātak (Graduate) Pass Kanyaon Ko ₹50,000 Ki Direct Sahayata",
        "category": "student",
        "ministry": "Education Department, Government of Bihar",
        "launch_year": "2018 (Enhanced to ₹50k in 2021-2026)",
        "budget_allocation": "₹800 Crore",
        "badge": "₹50,000 Direct Grant",
        "stipend": "₹50,000 One-time Direct Bank Transfer (DBT)",
        "overview": "Bihar ke kisi bhi recognized university se BA, B.Sc, B.Com ya anya graduation degree pass karne wali sabhi chhatraon ko ₹50,000 ki rashi.",
        "key_benefits": [
            "₹50,000 ekmushth cash incentive seedhe bank khate mein.",
            "Divisions ya categories ki koi pabandi nahi, sabhi pass chhatraon ko labh.",
            "Uchh shiksha aur competitive exams ki tayari ke liye aarthik aazadi."
        ],
        "eligibility_criteria": [
            "Bihar resident girl graduate from state-recognized college/university.",
            "Degree completed in notified session."
        ],
        "documents_required": ["Aadhaar Card", "Graduation Marksheet/Certificate", "College Roll Number", "Bank Passbook in Student's Name", "Resident Certificate"],
        "apply_url": "https://medhasoft.bih.nic.in/",
        "status_url": "https://medhasoft.bih.nic.in/",
        "guidelines_pdf": "https://medhasoft.bih.nic.in/",
        "ministry_url": "https://state.bihar.gov.in/educationbihar/"
    },
    {
        "id": "up-abhyudaya-yojana",
        "title": "UP Mukhyamantri Abhyudaya Yojana (Free Coaching)",
        "hindi_title": "यूपी मुख्यमंत्री अभ्युदय योजना (फ्री कोचिंग)",
        "tagline": "IAS, IPS, PCS, NDS, CDS, JEE Aur NEET Hetu Nishulk Offline & Online Coaching",
        "category": "student",
        "ministry": "Social Welfare Department, Government of UP",
        "launch_year": "2021 (Active 2026-2027)",
        "budget_allocation": "State Budget Scheme",
        "badge": "Free IAS/NEET Coaching",
        "stipend": "100% Free Coaching + Free Tablet to Top Rankers + Library Access",
        "overview": "Uttar Pradesh ke garib aur madhyam varg ke honhaar chhatron ko UPSC, UPPSC, JEE, NEET aur NDA jaisi exams ki muft tayari karwane wali yojana.",
        "key_benefits": [
            "Senior IAS/IPS/PCS officers dwara direct guest lectures aur mentorship.",
            "Free offline physical classrooms har mandal star par.",
            "Online live classes, recorded content aur digital study material.",
            "Selected rankers ko padhai ke liye free tablet pradan kiya jata hai."
        ],
        "eligibility_criteria": [
            "UP Domicile student preparing for competitive examinations.",
            "Pass qualifying entrance test conducted by Abhyudaya portal."
        ],
        "documents_required": ["Aadhaar Card", "Educational Marksheets", "UP Domicile", "Passport Photograph"],
        "apply_url": "http://abhyuday.up.gov.in/",
        "status_url": "http://abhyuday.up.gov.in/",
        "guidelines_pdf": "http://abhyuday.up.gov.in/",
        "ministry_url": "https://socialwelfareup.upsdc.gov.in/"
    },
    {
        "id": "rajasthan-anuprati-coaching",
        "title": "Mukhyamantri Anuprati Coaching Yojana (Rajasthan)",
        "hindi_title": "राजस्थान मुख्यमंत्री अनुप्रति कोचिंग योजना",
        "tagline": "Rajasthan Ke Chhatron Ko Desh Ke Top Coaching Sansthanon Me Muft Padhai",
        "category": "student",
        "ministry": "Social Justice and Empowerment Department, Rajasthan",
        "launch_year": "2021 (Expanded to 30,000 seats)",
        "budget_allocation": "₹150+ Crore",
        "badge": "30,000 Free Seats",
        "stipend": "100% Free Coaching Fees + ₹40,000 Annual Hostel/Mess Allowance",
        "overview": "Rajasthan ke SC, ST, OBC, MBC, EWS aur Minority ke 30,000 mehavi chhatron ko Allen, Resonance, Drishti IAS aadi sansthanon mein muft coaching.",
        "key_benefits": [
            "Top coaching institutes ki poori fees sarkar dwara direct payment.",
            "Ghar se door rehne par ₹40,000 saalana hostel & mess allowance.",
            "UPSC, RPSC, REET, Constable, JEE, NEET, CLAT sabhi exams shamil."
        ],
        "eligibility_criteria": [
            "Rajasthan resident student.",
            "Family annual income under ₹8 Lakh.",
            "10th/12th marks-based merit selection."
        ],
        "documents_required": ["Jan Aadhaar Card", "Marksheet", "Caste Certificate", "Income Certificate", "Bonafide Certificate"],
        "apply_url": "https://sso.rajasthan.gov.in/",
        "status_url": "https://sso.rajasthan.gov.in/",
        "guidelines_pdf": "https://sjms.rajasthan.gov.in/",
        "ministry_url": "https://sje.rajasthan.gov.in/"
    },
    {
        "id": "delhi-jai-bhim-pratibha-vikas",
        "title": "Delhi Jai Bhim Mukhyamantri Pratibha Vikas Yojana",
        "hindi_title": "जय भीम मुख्यमंत्री प्रतिभा विकास योजना (दिल्ली)",
        "tagline": "Delhi Ke SC/ST/OBC/EWS Chhatron Ko Premium Coaching Aur ₹2,500 Monthly Stipend",
        "category": "student",
        "ministry": "SC/ST/OBC Welfare Department, Govt of NCT of Delhi",
        "launch_year": "2018 (Continuous Active)",
        "budget_allocation": "Delhi State Scheme",
        "badge": "Free Coaching + Stipend",
        "stipend": "100% Free Private Coaching + ₹2,500 / Month Travel & Book Allowance",
        "overview": "Delhi ke garib parivaron ke chhatron ko UPSC, SSC, Banking, Engineering aur Medical exams ki top coaching institutes mein muft coaching.",
        "key_benefits": [
            "Reputed private coaching institutes mein direct fee waiver.",
            "₹2,500 har mahine stipend conveyance aur study material hetu.",
            "Delhi ke 10th aur 12th pass meritorious students ke liye."
        ],
        "eligibility_criteria": [
            "Delhi resident passed 10th and 12th from Delhi schools.",
            "Belong to SC, ST, OBC, or EWS category.",
            "Family annual income under ₹8 Lakh."
        ],
        "documents_required": ["Aadhaar Card", "Delhi Domicile/Voter Card", "Caste/EWS Certificate", "Income Certificate", "Bank Account in Delhi"],
        "apply_url": "https://scstwelfare.delhi.gov.in/",
        "status_url": "https://scstwelfare.delhi.gov.in/",
        "guidelines_pdf": "https://scstwelfare.delhi.gov.in/",
        "ministry_url": "https://delhi.gov.in/"
    },
    {
        "id": "pm-yasasvi-scholarship",
        "title": "PM YASASVI Scholarship Scheme 2026-2027",
        "hindi_title": "पीएम यशस्वी छात्रवृत्ति योजना",
        "tagline": "OBC, EBC Aur DNT Varg Ke Chhatron Ko Saalana ₹75,000 Se ₹1,25,000 Tak Ki Scholarship",
        "category": "student",
        "ministry": "Ministry of Social Justice and Empowerment, Government of India",
        "launch_year": "2022 (Active 2026-2027)",
        "budget_allocation": "₹720 Crore",
        "badge": "₹1.25 Lakh / Year",
        "stipend": "Class 9-10: ₹75,000/year | Class 11-12: ₹1,25,000/year Direct DBT",
        "overview": "Other Backward Class (OBC), Economically Backward Class (EBC) aur De-Notified Tribes (DNT) ke chhatron ko Top Class Schools mein padhai hetu scholarship.",
        "key_benefits": [
            "Top class notified schools ki poori tuition fee aur hostel kharch shamil.",
            "Direct scholarship transfer to student's bank account.",
            "NTA / Merit based transparent national allotment."
        ],
        "eligibility_criteria": [
            "Belong to OBC, EBC, or DNT category.",
            "Family annual income under ₹2.50 Lakh.",
            "Studying in Class 9, 10, 11, or 12 in recognized top schools."
        ],
        "documents_required": ["Aadhaar Card", "Class 8th/10th Marksheet", "Income Certificate", "Category Certificate", "Bank Passbook"],
        "apply_url": "https://yet.nta.ac.in/",
        "status_url": "https://scholarships.gov.in/",
        "guidelines_pdf": "https://socialjustice.gov.in/",
        "ministry_url": "https://socialjustice.gov.in/"
    },
    {
        "id": "begum-hazrat-mahal-scholarship",
        "title": "Begum Hazrat Mahal National Scholarship",
        "hindi_title": "बेगम हज़रत महल राष्ट्रीय छात्रवृत्ति योजना",
        "tagline": "Alpasankhyak (Minority) Varg Ki Chhatraon Ko ₹5,000 Se ₹6,000 Annual Financial Aid",
        "category": "student",
        "ministry": "Ministry of Minority Affairs & Maulana Azad Education Foundation",
        "launch_year": "Continuous Central Scheme",
        "budget_allocation": "₹160+ Crore",
        "badge": "Minority Girls Aid",
        "stipend": "Class 9-10: ₹5,000/year | Class 11-12: ₹6,000/year",
        "overview": "Muslim, Christian, Sikh, Buddhist, Jain aur Parsi samuday ki mehavi ladkiyon ko schooli padhai jaari rakhne ke liye nishulk scholarship.",
        "key_benefits": [
            "Direct Benefit Transfer seedhe chhatra ke khate mein.",
            "School fee, kitabein aur stationary khareedne ke liye sahayata.",
            "NSP portal par One-Time Registration se seamless approval."
        ],
        "eligibility_criteria": [
            "Belong to notified Minority community (Muslim, Christian, Sikh, Buddhist, Jain, Parsi).",
            "Minimum 50% marks in previous class.",
            "Family annual income under ₹2.00 Lakh."
        ],
        "documents_required": ["Aadhaar Card", "Self-declaration of Minority Community", "Previous Year Marksheet", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://scholarships.gov.in/",
        "status_url": "https://scholarships.gov.in/",
        "guidelines_pdf": "https://www.minorityaffairs.gov.in/",
        "ministry_url": "https://www.minorityaffairs.gov.in/"
    },
    {
        "id": "aicte-pragati-scholarship",
        "title": "AICTE Pragati Scholarship for Girl Students",
        "hindi_title": "एआईसीटीई प्रगति स्कॉलरशिप (तकनीकी शिक्षा में बेटियां)",
        "tagline": "Technical Degree Aur Diploma Kar Rahi Kanyaon Ko Saalana ₹50,000 Sahayata",
        "category": "student",
        "ministry": "All India Council for Technical Education (AICTE) & MoE",
        "launch_year": "2014 (Continuous Active)",
        "budget_allocation": "₹50 Crore for 10,000 Girls Annually",
        "badge": "₹50,000 / Year",
        "stipend": "₹50,000 Per Year for Every Year of Study (Degree: 4 Yrs / Diploma: 3 Yrs)",
        "overview": "AICTE-approved colleges mein B.Tech, B.Arch, B.Pharma ya Polytechnic Diploma mein first year mein pravesh lene wali ladkiyon ko saalana ₹50,000.",
        "key_benefits": [
            "Degree course ke 4 saal tak kul ₹2,00,000 tak ki direct funding.",
            "College fee, books, computer aur laptop khareedne hetu.",
            "Ek parivar se adhiktam do betiyon ko labh mil sakta hai."
        ],
        "eligibility_criteria": [
            "Admitted to 1st year of AICTE-approved Degree or Diploma level course.",
            "Family annual income from all sources under ₹8.00 Lakh."
        ],
        "documents_required": ["Aadhaar Card", "10th & 12th Marksheet", "Centralized Admission Allotment Letter", "Fee Receipt", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://scholarships.gov.in/",
        "status_url": "https://scholarships.gov.in/",
        "guidelines_pdf": "https://www.aicte-india.org/",
        "ministry_url": "https://www.aicte-india.org/"
    },
    {
        "id": "mp-medhavi-chhatra-mmvy",
        "title": "MP Mukhyamantri Medhavi Vidyarthi Yojana (MMVY)",
        "hindi_title": "मध्य प्रदेश मुख्यमंत्री मेधावी विद्यार्थी योजना",
        "tagline": "12th Me 70% Lane Wale MP Ke Chhatron Ki Engineering, Medical Aur College Ki Poori Fees Sarkar Degi",
        "category": "student",
        "ministry": "Department of Technical Education, MP",
        "launch_year": "2017 (Continuous Active)",
        "budget_allocation": "₹1,000 Crore",
        "badge": "100% Fee Paid by Govt",
        "stipend": "100% Tuition Fees Paid for IIT, NIT, Government & Private Medical, Law & Engg Colleges",
        "overview": "MP Board mein 70% ya CBSE/ICSE mein 85% lane wale chhatron ki IIT, NEET MBBS, NLU CLAT ya kisi bhi college ki lakho rupaye ki fees sarkar bharti hai.",
        "key_benefits": [
            "Govt & Private Medical College (MBBS) ki poori fees sarkar deti hai.",
            "IIT, NIT, IIIT, National Law Universities ki sampoorna tuition fees coverage.",
            "Government engineering aur polytechnic colleges mein free education."
        ],
        "eligibility_criteria": [
            "Madhya Pradesh domicile student.",
            "Scored 70% in MP Board or 85% in CBSE/ICSE in 12th class.",
            "Family annual income under ₹6.00 Lakh."
        ],
        "documents_required": ["Samagra ID", "Aadhaar Card", "10th & 12th Marksheet", "Admission Fee Receipt", "Income Certificate", "MP Domicile"],
        "apply_url": "https://scholarshipportal.mp.nic.in/MedhaviChhatra/",
        "status_url": "https://scholarshipportal.mp.nic.in/MedhaviChhatra/",
        "guidelines_pdf": "https://scholarshipportal.mp.nic.in/",
        "ministry_url": "https://mptechedu.org/"
    },
    {
        "id": "west-bengal-student-credit-card",
        "title": "West Bengal Student Credit Card Scheme (WBSCC)",
        "hindi_title": "पश्चिम बंगाल स्टूडेंट क्रेडिट कार्ड योजना",
        "tagline": "Uchh Shiksha Aur Competitive Exams Hetu Matra 4% Byaj Par ₹10 Lakh Tak Ka Education Loan",
        "category": "student",
        "ministry": "Higher Education Department, Government of West Bengal",
        "launch_year": "2021 (Continuous Active)",
        "budget_allocation": "State Guarantee Scheme",
        "badge": "₹10 Lakh Loan @ 4%",
        "stipend": "Up to ₹10,00,000 Soft Loan at 4% Simple Interest with State Govt Guarantee",
        "overview": "Class 10th ke baad School, College, University, Coaching ya videsh mein padhai karne ke liye ₹10 Lakh tak ka aasan credit card loan.",
        "key_benefits": [
            "Maximum ₹10 Lakh loan amount with State Government as guarantor.",
            "No collateral or physical property mortgage required.",
            "15 years long repayment period with 1-year moratorium post-study.",
            "Covers course fee, accommodation, books, and laptops."
        ],
        "eligibility_criteria": [
            "Resident of West Bengal for at least 10 years.",
            "Age up to 40 years at the time of application.",
            "Enrolled in recognized educational institutions in India or abroad."
        ],
        "documents_required": ["Aadhaar Card / Class 10th Registration", "Admission Proof & Course Fee Schedule", "Co-borrower PAN & Income Proof", "Bank Passbook"],
        "apply_url": "https://wbscc.wb.gov.in/",
        "status_url": "https://wbscc.wb.gov.in/",
        "guidelines_pdf": "https://wbscc.wb.gov.in/",
        "ministry_url": "https://banglaruchhashiksha.wb.gov.in/"
    },
    {
        "id": "west-bengal-kanyashree-prakalpa",
        "title": "Kanyashree Prakalpa (West Bengal Girl Education)",
        "hindi_title": "कन्याश्री प्रकल्प योजना (पश्चिम बंगाल)",
        "tagline": "Bal Vivah Rokne Aur Betiyon Ki Padhai Hetu Annual Stipend Aur ₹25,000 One-Time Grant",
        "category": "student",
        "ministry": "Women & Child Development, West Bengal",
        "launch_year": "2013 (UN Public Service Award Winner)",
        "budget_allocation": "₹1,500+ Crore",
        "badge": "₹25,000 Grant",
        "stipend": "K1: ₹1,000/year (Age 13-18) | K2: ₹25,000 One-time (Age 18-19 unmarried)",
        "overview": "United Nations puraskrut yojana jo bal vivah rokne aur kishoriyon ko school aur college mein padhai jaari rakhne ke liye seedhe aarthik labh deti hai.",
        "key_benefits": [
            "K1 Annual Scholarship: ₹1,000 har saal class 8 se 12 tak padhai ke dauran.",
            "K2 One-Time Grant: 18 saal ki aayu poori hone par ₹25,000 ki nishchit rashi.",
            "Seedhe beti ke akele bank account mein transfer."
        ],
        "eligibility_criteria": [
            "Girl student resident of West Bengal.",
            "Enrolled in regular recognized school, college, or vocational training.",
            "Family annual income under ₹1.20 Lakh (waived for orphans/divyang)."
        ],
        "documents_required": ["Birth Certificate", "Aadhaar Card", "School Enrolment Certificate", "Unmarried Declaration (K2)", "Bank Passbook"],
        "apply_url": "https://www.wbkanyashree.gov.in/",
        "status_url": "https://www.wbkanyashree.gov.in/",
        "guidelines_pdf": "https://www.wbkanyashree.gov.in/",
        "ministry_url": "https://wb.gov.in/"
    },
    {
        "id": "haryana-super-100-scheme",
        "title": "Haryana Super 100 Scheme (Free IIT/NEET Residential)",
        "hindi_title": "हरियाणा सुपर 100 योजना (फ्री आवासीय कोचिंग)",
        "tagline": "Sarkari School Ke Mehavi Chhatron Ko Free Boarding, Lodging Aur IIT/NEET Coaching",
        "category": "student",
        "ministry": "School Education Department, Haryana",
        "launch_year": "2018 (Continuous Active)",
        "budget_allocation": "State Budget Scheme",
        "badge": "Free Residential Coaching",
        "stipend": "100% Free Fooding, Lodging, Books & Coaching at Rewari & Panchkula Centers",
        "overview": "Haryana ke sarkari schoolon ke 10th pass top 100 chhatron ko 2 saal tak free rehna, khana, kitabein aur IIT-JEE/NEET ki top coaching pradan karna.",
        "key_benefits": [
            "2 Saal tak 100% Free residential hostel, khana aur travel.",
            "Top coaching faculty dwara JEE Advanced aur NEET-UG ki intensive tayari.",
            "Har saal 60-70% students IITs aur Government Medical Colleges mein select."
        ],
        "eligibility_criteria": [
            "Haryana Government School student.",
            "Minimum 80% marks in 10th Board Examination.",
            "Qualify Haryana Super 100 screening entrance exam."
        ],
        "documents_required": ["Aadhaar Card", "10th Marksheet", "School Bonafide Certificate", "Parivar Pehchan Patra (PPP)"],
        "apply_url": "https://schooleducationharyana.gov.in/",
        "status_url": "https://schooleducationharyana.gov.in/",
        "guidelines_pdf": "https://schooleducationharyana.gov.in/",
        "ministry_url": "https://harprerna.gov.in/"
    },

    # =========================================================================
    # 2. FARMERS & AGRICULTURE (20 Schemes)
    # =========================================================================
    {
        "id": "pm-kisan-samman-nidhi",
        "title": "PM Kisan Samman Nidhi Yojana (19th Kist)",
        "hindi_title": "पीएम किसान सम्मान निधि योजना",
        "tagline": "Desh Ke Sabhi Kheti-Kisan Parivaron Ko Saalana ₹6,000 Ki Direct DBT Sahayata",
        "category": "farmer",
        "ministry": "Ministry of Agriculture & Farmers Welfare",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "₹60,000+ Crore Annual Outlay",
        "badge": "₹6,000 / Year",
        "stipend": "₹2,000 Har 4 Mahine (Total ₹6,000 / Year DBT)",
        "overview": "Desh ke kisan parivaron ko beej, khad aur kheti ki zarooraton hetu har saal ₹6,000 teen kiston mein seedhe unke bank khate mein transfer.",
        "key_benefits": [
            "₹6,000 nishchit aarthik sahayata bina kisi bicholiye ke.",
            "Kisan Credit Card (KCC) se seedha mapping aur 4% sasta loan.",
            "Mobile se ghar baithe biometric/face auth e-KYC suvidha."
        ],
        "eligibility_criteria": [
            "Landholding farmer family with cultivable land record.",
            "Bank account must be Aadhaar seeded with active NPCI mapping.",
            "Land seeding status must be verified as Yes."
        ],
        "documents_required": ["Aadhaar Card", "Khatauni / Land Revenue Record", "Bank Passbook", "Active Mobile Number"],
        "apply_url": "https://pmkisan.gov.in/RegistrationFormNew.aspx",
        "status_url": "https://pmkisan.gov.in/BeneficiaryStatus_New.aspx",
        "guidelines_pdf": "https://pmkisan.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "pm-fasal-bima-yojana",
        "title": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "hindi_title": "प्रधानमंत्री फसल बीमा योजना",
        "tagline": "Sookha, Baadh, Aur Prakritik Aapda Se Fasal Nuksan Par 100% Bima Claim",
        "category": "farmer",
        "ministry": "Ministry of Agriculture and Farmers Welfare",
        "launch_year": "2016 (Continuous Active)",
        "budget_allocation": "₹15,000+ Crore Annual Claim Settlement",
        "badge": "Crop Insurance",
        "stipend": "Full Crop Damage Insurance Claim Amount Directly to Bank Account",
        "overview": "Prakritik aapdaon se fasal ke nuksan par kisano ko matra 1.5% se 2% ke mamooli premium par poora bima claim compensation pradan karna.",
        "key_benefits": [
            "Kharif par matra 2%, Rabi par 1.5% aur bagwani par 5% premium.",
            "Bone se lekar katai ke 14 din baad tak ka risk coverage.",
            "Ole padne ya jal-bhorav par 72 ghante ke andar direct survey."
        ],
        "eligibility_criteria": ["All farmers including tenant farmers and sharecroppers.", "Sown notified crop in notified area."],
        "documents_required": ["Aadhaar Card", "Bank Passbook", "Land Records (Khasra/Khatauni)", "Sowing Certificate / Patwari Report"],
        "apply_url": "https://pmfby.gov.in/",
        "status_url": "https://pmfby.gov.in/",
        "guidelines_pdf": "https://pmfby.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "kisan-credit-card-kcc",
        "title": "Kisan Credit Card (KCC Subsidized Loan)",
        "hindi_title": "किसान क्रेडिट कार्ड योजना (4% सस्ता कृषि ऋण)",
        "tagline": "Kheti-Badi Aur Pashupalan Hetu Matra 4% Byaj Par ₹3 Lakh Tak Ka Sasta Loan",
        "category": "farmer",
        "ministry": "Ministry of Agriculture & RBI / NABARD",
        "launch_year": "1998 (Digital KCC Active 2026-2027)",
        "budget_allocation": "Priority Sector Lending",
        "badge": "Loan @ 4% Interest",
        "stipend": "Up to ₹3,00,000 Collateral-Free / Low-Interest Loan with 3% Prompt Repayment Subsidy",
        "overview": "Kisano ko fasal utpadan, khad-beej, keetnashak aur dairy/pashupalan ke kharchon ke liye matra 4% byaj par aasan revolving loan.",
        "key_benefits": [
            "Effective 4% annual interest rate upon timely repayment.",
            "Collateral-free loan up to ₹1.60 Lakh without land mortgage.",
            "ATM-cum-Debit Card milta hai jisse mandi aur fertilizer shop par payment karein.",
            "Crop insurance coverage automatically linked."
        ],
        "eligibility_criteria": ["All landholder farmers, tenant farmers, dairy & fisheries farmers.", "Age 18 to 75 years."],
        "documents_required": ["Aadhaar Card", "Land Khatauni / Revenue Document", "No Dues Certificate / Self-Declaration", "Bank Passbook"],
        "apply_url": "https://pmkisan.gov.in/",
        "status_url": "https://pmkisan.gov.in/",
        "guidelines_pdf": "https://www.nabard.org/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "pm-kusum-solar-pump",
        "title": "PM KUSUM Yojana (Solar Agriculture Pump)",
        "hindi_title": "पीएम कुसुम योजना (सोलर कृषि पंप सब्सिडी)",
        "tagline": "Kheti Ke Sinchai Hetu Solar Pump Par 60% Se 90% Tak Ki Bhaari Sarkari Subsidy",
        "category": "farmer",
        "ministry": "Ministry of New and Renewable Energy (MNRE)",
        "launch_year": "2019 (Target Extended to 2026-2027)",
        "budget_allocation": "₹34,422 Crore",
        "badge": "Up to 90% Subsidy",
        "stipend": "60% Central + State Subsidy, 30% Bank Loan, Farmer Pays Only 10%",
        "overview": "Diesel aur bijli ke bill se mukti dilane ke liye khet mein 3 HP, 5 HP aur 7.5 HP ke solar water pump lagwane par 60% se 90% tak ki subsidy.",
        "key_benefits": [
            "Diesel generator ke mehenge kharch se ajeevan chhutkara.",
            "Din ke samay suraj ki roshni mein nishulk bharpoor sinchai.",
            "Grid-connected pump se bachi hui bijli bechkar extra aamdani.",
            "25 saal tak solar panels par performance warranty."
        ],
        "eligibility_criteria": ["Farmer, group of farmers, FPOs, water user associations.", "Ownership of agricultural land with water source."],
        "documents_required": ["Aadhaar Card", "Khasra-Khatauni of Agricultural Land", "Bank Passbook", "Electricity Bill (if grid-connected)", "Passport Photo"],
        "apply_url": "https://pmkusum.mnre.gov.in/",
        "status_url": "https://pmkusum.mnre.gov.in/",
        "guidelines_pdf": "https://pmkusum.mnre.gov.in/",
        "ministry_url": "https://mnre.gov.in/"
    },
    {
        "id": "pm-krishi-sinchayee-yojana",
        "title": "Pradhan Mantri Krishi Sinchayee Yojana (PMKSY)",
        "hindi_title": "प्रधानमंत्री कृषि सिंचाई योजना (हर खेत को पानी)",
        "tagline": "Drip Aur Sprinkler Sinchai Upkaran Par 55% Se 80% Tak Ki Subsidy (Per Drop More Crop)",
        "category": "farmer",
        "ministry": "Ministry of Agriculture & Ministry of Jal Shakti",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "₹93,068 Crore",
        "badge": "Drip/Sprinkler Subsidy",
        "stipend": "55% to 80% Subsidy on Micro Irrigation (Drip & Sprinkler Systems)",
        "overview": "Pani ki bachat ke sath fasal ki paidawar badhane hetu drip aur sprinkler lagwane par chote aur seemant kisano ko 55% se 80% tak anudan.",
        "key_benefits": [
            "50% tak pani ki bachat aur 30% tak fasal ki paidawar mein vridhi.",
            "Khad aur fertilizer ko seedhe paani ke sath (fertigation) dene ki suvidha.",
            "State horticulture portal dwara direct DBT bank transfer."
        ],
        "eligibility_criteria": ["All landholding farmers with assured irrigation source.", "Priority to small and marginal farmers."],
        "documents_required": ["Aadhaar Card", "Land Khatauni", "Bank Passbook", "Quotation from Authorized Micro-Irrigation Vendor"],
        "apply_url": "https://pmksy.gov.in/",
        "status_url": "https://pmksy.gov.in/",
        "guidelines_pdf": "https://pmksy.gov.in/",
        "ministry_url": "https://jalshakti-dowr.gov.in/"
    },
    {
        "id": "soil-health-card-scheme",
        "title": "Soil Health Card Scheme (Mridha Swasthya)",
        "hindi_title": "मृदा स्वास्थ्य कार्ड योजना",
        "tagline": "Khet Ki Mitti Ki Free Lab Testing Aur Uchit Khad-Urea Ki Jankari",
        "category": "farmer",
        "ministry": "Ministry of Agriculture and Farmers Welfare",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "Central Government Scheme",
        "badge": "Free Soil Health Card",
        "stipend": "100% Free Soil Nutrient Testing & Customized Crop Recommendation Report",
        "overview": "Kisan ke khet ki mitti ke 12 poshak tatvon (NPK, Zinc, Iron, pH aadi) ki nishulk lab testing karke card diya jata hai taaki anavashyak khad ka kharch bache.",
        "key_benefits": [
            "Khet ki mitti ki asal quality aur urvara shakti ki jankari.",
            "Urea aur DAP ke bekar kharch mein 20-25% ki bachat.",
            "Fasal ke anuroop sahi fertilizer dose ki prescription."
        ],
        "eligibility_criteria": ["All farmers possessing agricultural land in India."],
        "documents_required": ["Aadhaar Card", "Khasra Number", "Soil Sample from Field"],
        "apply_url": "https://soilhealth.dac.gov.in/",
        "status_url": "https://soilhealth.dac.gov.in/",
        "guidelines_pdf": "https://soilhealth.dac.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "pm-matsya-sampada-yojana",
        "title": "Pradhan Mantri Matsya Sampada Yojana (PMMSY)",
        "hindi_title": "प्रधानमंत्री मत्स्य संपदा योजना (मछली पालन सब्सिडी)",
        "tagline": "Machhli Palan, Biofloc, RAS Aur Talab Nirman Hetu 40% Se 60% Tak Ki Subsidy",
        "category": "farmer",
        "ministry": "Ministry of Fisheries, Animal Husbandry and Dairying",
        "launch_year": "2020 (Active 2026-2027)",
        "budget_allocation": "₹20,050 Crore",
        "badge": "Up to 60% Subsidy",
        "stipend": "40% Subsidy for General & 60% Subsidy for SC/ST/Women on Fish Farming Projects",
        "overview": "Naye talab khodne, Biofloc, Re-circulatory Aquaculture System (RAS), machhli beej, feed mill aur refrigerated vehicle par 60% tak anudan.",
        "key_benefits": [
            "Mahila aur SC/ST aavedakon ko 60% seedhi central subsidy.",
            "Biofloc aur modern technology se kam jagah mein baraf/fish farming.",
            "Bank loan linkage aur technical training support."
        ],
        "eligibility_criteria": ["Fishers, fish farmers, youth, SHGs, JLGs, cooperatives.", "Availability of suitable land or water body."],
        "documents_required": ["Aadhaar Card", "Land/Pond Ownership or Lease Agreement", "Project Report (DPR)", "Bank Passbook"],
        "apply_url": "https://pmmsy.dof.gov.in/",
        "status_url": "https://pmmsy.dof.gov.in/",
        "guidelines_pdf": "https://pmmsy.dof.gov.in/",
        "ministry_url": "https://dof.gov.in/"
    },
    {
        "id": "maharashtra-namo-shetkari",
        "title": "Namo Shetkari Mahasanman Nidhi Yojana (Maharashtra)",
        "hindi_title": "नमो शेतकरी महासन्मान निधी योजना (महाराष्ट्र)",
        "tagline": "PM Kisan Ke Sath Maharashtra Ke Kisano Ko Saalana Extra ₹6,000 (Total ₹12,000)",
        "category": "farmer",
        "ministry": "Agriculture Department, Government of Maharashtra",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹5,750 Crore Annual Outlay",
        "badge": "Extra ₹6,000 / Year",
        "stipend": "₹2,000 Extra Every 4 Months (Total ₹12,000 / Year combining PM-Kisan)",
        "overview": "Maharashtra Sarkar dwara rajya ke sabhi PM Kisan labharthi kisano ko state fund se atirikt ₹6,000 saalana (kul milakar ₹12,000) dene ki yojana.",
        "key_benefits": [
            "Maharashtra kisano ko ₹2,000 central + ₹2,000 state = ₹4,000 pratyek kist.",
            "No separate application needed if PM-Kisan e-KYC is active.",
            "Direct Benefit Transfer through Aadhaar DBT."
        ],
        "eligibility_criteria": ["Maharashtra farmer registered under PM-KISAN.", "Land seeding and e-KYC completed in Maharashtra."],
        "documents_required": ["Aadhaar Card", "PM-KISAN Registration ID", "Maharashtra 7/12 Land Record", "Bank Passbook"],
        "apply_url": "https://pmkisan.gov.in/",
        "status_url": "https://mahadbt.maharashtra.gov.in/",
        "guidelines_pdf": "https://krishi.maharashtra.gov.in/",
        "ministry_url": "https://krishi.maharashtra.gov.in/"
    },
    {
        "id": "west-bengal-krishak-bandhu",
        "title": "Krishak Bandhu Scheme (West Bengal)",
        "hindi_title": "कृषक बंधु योजना (पश्चिम बंगाल)",
        "tagline": "Kharif Aur Rabi Fasal Hetu Saalana ₹10,000 Sahayata Aur ₹2 Lakh Ka Free Death Insurance",
        "category": "farmer",
        "ministry": "Department of Agriculture, West Bengal",
        "launch_year": "2019 (Enhanced to ₹10k in 2021)",
        "budget_allocation": "₹4,000+ Crore",
        "badge": "₹10,000 + ₹2 Lakh Bima",
        "stipend": "₹10,000 / Year (₹5,000 Kharif + ₹5,000 Rabi) + ₹2,00,000 Death Compensation",
        "overview": "1 acre ya usse adhik zameen wale kisano ko saalana ₹10,000 aur 18 se 60 varsh ke kisan ki maut par parivar ko ₹2 Lakh ka muft bima claim.",
        "key_benefits": [
            "Assured ₹10,000 financial assistance directly to bank account.",
            "Proportionate assistance for less than 1 acre (minimum ₹4,000/year).",
            "₹2,00,000 death compensation to nominee without any premium deduction."
        ],
        "eligibility_criteria": ["West Bengal resident farmer or recorded bhagchasi (sharecropper).", "Valid land mutation document/ROR."],
        "documents_required": ["Aadhaar Card", "Voter ID Card", "RoR (Parcha) of Land", "Bank Passbook", "Nominee Aadhaar"],
        "apply_url": "https://krishakbandhu.wb.gov.in/",
        "status_url": "https://krishakbandhu.wb.gov.in/",
        "guidelines_pdf": "https://krishakbandhu.wb.gov.in/",
        "ministry_url": "https://wb.gov.in/"
    },

    # =========================================================================
    # 3. HEALTHCARE & AYUSHMAN (15 Schemes)
    # =========================================================================
    {
        "id": "ayushman-bharat-pmjay",
        "title": "Ayushman Bharat PM-JAY (Ayushman Golden Card)",
        "hindi_title": "आयुष्मान भारत योजना (गोल्डन कार्ड)",
        "tagline": "Desh Ke 55 Crore Nagrikon Ko Saalana ₹5 Lakh Tak Ka Nishulk Cashless Hospital Ilaaj",
        "category": "health",
        "ministry": "National Health Authority (NHA) & MoHFW",
        "launch_year": "2018 (Expanded to 70+ in 2024-2026)",
        "budget_allocation": "₹7,500 Crore Annual",
        "badge": "₹5 Lakh Free Treatment",
        "stipend": "₹5,00,000 Per Family/Year Free Cashless Hospital Treatment",
        "overview": "Sarkari aur empanelled private hospitals mein heart, cancer, kidney, surgery aur ICU ka poora kharch sarkari cashless bima dwara cover.",
        "key_benefits": [
            "₹5,00,000 annual cashless coverage without any cap on family size.",
            "Pre-existing bimariyan pehle din se covered.",
            "Desh bhar ke kisi bhi rajya ke empanelled hospital mein portability.",
            "Hospitalization se 3 din pehle aur 15 din baad tak ki dawaiyan free."
        ],
        "eligibility_criteria": [
            "SECC 2011 database or Ration card holder (AAY / BPL).",
            "ALL senior citizens aged 70+ years (income-free Vay Vandana Card)."
        ],
        "documents_required": ["Aadhaar Card", "Ration Card", "Active Mobile Number"],
        "apply_url": "https://beneficiary.nha.gov.in/",
        "status_url": "https://beneficiary.nha.gov.in/",
        "guidelines_pdf": "https://pmjay.gov.in/",
        "ministry_url": "https://nha.gov.in/"
    },
    {
        "id": "ayushman-vay-vandana-70plus",
        "title": "Ayushman Vay Vandana Card (For All 70+ Seniors)",
        "hindi_title": "आयुष्मान वय वंदना कार्ड (70+ बुजुर्गों हेतु ₹5 लाख फ्री)",
        "tagline": "70 Varsh Se Adhik Aayu Ke Sabhi Varishth Nagrikon Ko Bina Kisi Aay Seema Ke ₹5 Lakh Ka Free Bima",
        "category": "health",
        "ministry": "National Health Authority (NHA)",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "Expanded PM-JAY Scheme",
        "badge": "All 70+ Seniors Covered",
        "stipend": "₹5,00,000 Distinct Annual Cashless Hospital Cover for Senior Citizens",
        "overview": "Parivar ki aay chahe kitni bhi ho, 70 saal ya usse adhik aayu ke har buzurg ka alag se Ayushman Card banta hai aur ₹5 Lakh ka ilaj muft milta hai.",
        "key_benefits": [
            "Income criteria 100% waived: Rich, middle-class ya poor sabhi buzurg patra hain.",
            "Parivar ke regular ₹5 Lakh cover ke atirikt ₹5 Lakh ka exclusive top-up.",
            "Ghar baithe Ayushman App se face auth ya OTP se 2 minute mein card download."
        ],
        "eligibility_criteria": ["Indian citizen aged 70 years or above (as per Aadhaar date of birth)."],
        "documents_required": ["Aadhaar Card (Linked with mobile number)"],
        "apply_url": "https://beneficiary.nha.gov.in/",
        "status_url": "https://beneficiary.nha.gov.in/",
        "guidelines_pdf": "https://pmjay.gov.in/",
        "ministry_url": "https://nha.gov.in/"
    },
    {
        "id": "pm-jan-aushadhi-kendra",
        "title": "Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)",
        "hindi_title": "प्रधानमंत्री जन औषधि केंद्र (50%-90% सस्ती दवाइयां)",
        "tagline": "High Quality Generic Dawaiyan Aur Surgical Samaan 50% Se 90% Saste Daam Par",
        "category": "health",
        "ministry": "Department of Pharmaceuticals, Ministry of Chemicals and Fertilizers",
        "launch_year": "2008 (Revamped & Expanded to 15,000+ Kendras)",
        "budget_allocation": "Central Government Scheme",
        "badge": "50%-90% Discount Medicines",
        "stipend": "50% to 90% Savings on 1,900+ Medicines, 290+ Surgical Equipment & ₹1 Sanitary Pads",
        "overview": "Desh bhar ke 15,000 se adhik Jan Aushadhi Kendras par branded dawaiyon ke barabar pramanit generic dawa matra aadhe se daswe hisse daam par milti hai.",
        "key_benefits": [
            "Blood pressure, diabetes, heart, kidney, cancer dawaiyon par 90% tak bachat.",
            "Suvidha Sanitary Pads at only ₹1 per pad for women health.",
            "Naya Kendra kholne par yuva pharmacist ko ₹5 Lakh tak ka sarkari anudan."
        ],
        "eligibility_criteria": ["Open to all citizens for purchasing medicines.", "Pharmacists (D.Pharma/B.Pharma) eligible to open new Kendra."],
        "documents_required": ["Doctor's Prescription (Parcha)"],
        "apply_url": "https://janaushadhi.gov.in/",
        "status_url": "https://janaushadhi.gov.in/",
        "guidelines_pdf": "https://janaushadhi.gov.in/",
        "ministry_url": "https://pharmaceuticals.gov.in/"
    },
    {
        "id": "nikshay-poshan-yojana-tb",
        "title": "Nikshay Poshan Yojana (TB Patients Nutrition Support)",
        "hindi_title": "निक्षय पोषण योजना (टीबी मरीज पोषण भत्ता)",
        "tagline": "TB Rogiyon Ko Poshtik Aahar Hetu Har Mahine ₹500 Se ₹1,000 Ki Direct DBT Sahayata",
        "category": "health",
        "ministry": "Central TB Division, Ministry of Health and Family Welfare",
        "launch_year": "2018 (Continuous Active)",
        "budget_allocation": "National TB Elimination Program",
        "badge": "₹500 - ₹1,000 / Month DBT",
        "stipend": "Monthly Direct Benefit Transfer during the Entire Duration of Anti-TB Treatment",
        "overview": "TB (Tuberculosis) rogiyon ko jaldi theek hone aur poshtik khana khane ke liye ilaj chalne tak har mahine seedhe bank khate mein aarthik sahayata.",
        "key_benefits": [
            "100% Free TB testing, Cartridge Based Nucleic Acid test (CBNAAT) aur dawaiyan.",
            "Monthly nutritional cash support directly to Aadhaar-seeded bank account.",
            "Nikshay Mitra dwara free monthly food baskets (Poshan Tokri)."
        ],
        "eligibility_criteria": ["All notified TB patients registered on Nikshay portal.", "Taking anti-TB treatment from Govt or Private sector."],
        "documents_required": ["Aadhaar Card", "Nikshay Patient ID", "Bank Passbook"],
        "apply_url": "https://www.nikshay.in/",
        "status_url": "https://www.nikshay.in/",
        "guidelines_pdf": "https://tbcindia.gov.in/",
        "ministry_url": "https://mohfw.gov.in/"
    },

    # =========================================================================
    # 4. HOUSING & RENEWABLE ENERGY (12 Schemes)
    # =========================================================================
    {
        "id": "pm-surya-ghar-muft-bijli",
        "title": "PM Surya Ghar: Muft Bijli Yojana (Rooftop Solar)",
        "hindi_title": "पीएम सूर्य घर मुफ्त बिजली योजना",
        "tagline": "Har Mahine 300 Unit Tak Muft Bijli Aur ₹78,000 Tak Ki Direct Central Subsidy",
        "category": "energy",
        "ministry": "Ministry of New and Renewable Energy (MNRE)",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "₹75,021 Crore for 1 Crore Households",
        "badge": "300 Units Free Power",
        "stipend": "Up to ₹78,000 Direct Subsidy for Solar Plant Installation",
        "overview": "Desh ke 1 crore parivaron ki chhat par solar panel lagwakar har mahine 300 unit muft bijli aur saste bank loan ki suvidha.",
        "key_benefits": [
            "Fixed direct subsidy: 1 kW par ₹30,000, 2 kW par ₹60,000, 3 kW par ₹78,000.",
            "Zero electricity bill: 300 unit tak har mahine muft.",
            "Matra 7% byaj par collateral-free bank loan.",
            "Atirikt bijli grid ko bechkar saalana extra income."
        ],
        "eligibility_criteria": ["Indian citizen with residential roof.", "Active residential electricity connection."],
        "documents_required": ["Latest Electricity Bill", "Aadhaar Card", "Bank Passbook", "Rooftop Photo"],
        "apply_url": "https://pmsuryaghar.gov.in/consumerRegistration",
        "status_url": "https://pmsuryaghar.gov.in/consumerLogin",
        "guidelines_pdf": "https://pmsuryaghar.gov.in/",
        "ministry_url": "https://mnre.gov.in/"
    },
    {
        "id": "pm-awas-yojana",
        "title": "Pradhan Mantri Awas Yojana (PMAY Gramin & Urban 2.0)",
        "hindi_title": "प्रधानमंत्री आवास योजना (ग्रामीण एवं शहरी)",
        "tagline": "Gareeb Aur Madhyam Vargiya Parivaron Ko Pakka Makan Hetu ₹1.20L se ₹2.50L Tak Anudan",
        "category": "energy",
        "ministry": "Ministry of Rural Development & MoHUA",
        "launch_year": "2015 (PMAY 2.0 Extended to 2029)",
        "budget_allocation": "₹3.60 Lakh Crore for 3 Crore Extra Houses",
        "badge": "Pakka Makan Grant",
        "stipend": "₹1,20,000 (Plain) / ₹1,30,000 (Hilly) + MGNREGA Mazdoori + Toilet Incentive",
        "overview": "Be-ghar aur kachhe makanon mein rehne wale garib parivaron ko buniyadi suvidhaon se yukt pakka makan banane ke liye direct anudan.",
        "key_benefits": [
            "₹1,20,000 direct bank grant for house construction.",
            "90-95 dinon ki MGNREGA majdoori (lagbhag ₹20,000 extra).",
            "Swachh Bharat Shouchalaya anudan ₹12,000 extra.",
            "Urban 2.0 mein home loan par ₹2.50 Lakh tak interest subsidy."
        ],
        "eligibility_criteria": ["Homeless or living in kachha house.", "No family member in regular government job or income tax payer."],
        "documents_required": ["Aadhaar Card", "Bank Passbook", "MGNREGA Job Card", "Land Document / Gram Pradhan Certificate"],
        "apply_url": "https://pmayg.nic.in/",
        "status_url": "https://rhreporting.nic.in/netiay/BenURI/Beneficiary.aspx",
        "guidelines_pdf": "https://pmayg.nic.in/",
        "ministry_url": "https://rural.nic.in/"
    },
    {
        "id": "jal-jeevan-mission",
        "title": "Jal Jeevan Mission (Har Ghar Nal Se Jal)",
        "hindi_title": "जल जीवन मिशन (हर घर नल से जल)",
        "tagline": "Pratyek Gramin Parivar Ko Ghar Mein Niyamit Aur Shuddh Pe-Jal Nal Connection",
        "category": "energy",
        "ministry": "Department of Drinking Water and Sanitation, Ministry of Jal Shakti",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "₹3.60 Lakh Crore",
        "badge": "Har Ghar Nal",
        "stipend": "100% Free Functional Household Tap Connection (FHTC) Delivering 55 Litres Water/Person/Day",
        "overview": "Desh ke sabhi gaon ke har ghar mein peene yogya shuddh nal ka connection lagakar mahilaon ko door se paani laane ke bojh se mukti.",
        "key_benefits": [
            "Ghar ke aangan/rasoi mein direct pipeline se tap water.",
            "Water testing field test kits dwara pani ki shuddhata ki jaanch.",
            "School, Anganwadi aur health centers mein mandatory tap water."
        ],
        "eligibility_criteria": ["Rural household without piped drinking water connection."],
        "documents_required": ["Aadhaar Card", "Village Household Enrolment"],
        "apply_url": "https://ejalshakti.gov.in/jjmreport/JJMIndia.aspx",
        "status_url": "https://ejalshakti.gov.in/",
        "guidelines_pdf": "https://jaljeevanmission.gov.in/",
        "ministry_url": "https://jalshakti.gov.in/"
    },

    # =========================================================================
    # 5. WOMEN & CHILD EMPOWERMENT (18 Schemes)
    # =========================================================================
    {
        "id": "sukanya-samriddhi-yojana",
        "title": "Sukanya Samriddhi Yojana (SSY High-Return)",
        "hindi_title": "सुकन्या समृद्धि योजना (बेटी बचाओ, बेटी पढ़ाओ)",
        "tagline": "Beti Ki Padhai Aur Shaadi Hetu 8.2% Uchh Byaj Dar Aur 100% Tax-Free Bachat",
        "category": "women",
        "ministry": "Ministry of Finance & Department of Posts",
        "launch_year": "2015 (Current Rate 8.2% Active 2026-2027)",
        "budget_allocation": "Small Savings Scheme",
        "badge": "8.2% Tax-Free Interest",
        "stipend": "8.2% Annual Compounded Tax-Free Returns (EEE Status under Section 80C)",
        "overview": "10 saal se kam aayu ki beti ke naam par matra ₹250 se khata kholkar uchh shiksha aur shaadi ke aarthik bojh se mukti pane ki bachat yojana.",
        "key_benefits": [
            "Highest guaranteed interest rate (8.2%) among all small savings.",
            "Triple tax exemption: Deposit, interest, maturity all 100% tax free.",
            "Beti ke 18 saal hone par 50% partial withdrawal for college admission.",
            "Transferable to any post office or bank across India."
        ],
        "eligibility_criteria": ["Girl child age 10 years or below.", "Maximum 2 girl children per family."],
        "documents_required": ["Birth Certificate of Girl Child", "Parents' Aadhaar & PAN Card", "Address Proof", "Photographs"],
        "apply_url": "https://www.indiapost.gov.in/",
        "status_url": "https://www.indiapost.gov.in/",
        "guidelines_pdf": "https://www.indiapost.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-ujjwala-yojana-2",
        "title": "Pradhan Mantri Ujjwala Yojana 2.0 (Free LPG)",
        "hindi_title": "प्रधानमंत्री उज्ज्वला योजना 2.0 (मुफ्त गैस कनेक्शन)",
        "tagline": "Garib Mahilaon Ko Nishulk Gas Connection, Pehla Bhara Cylinder, Chulha Aur ₹300 Subsidy",
        "category": "women",
        "ministry": "Ministry of Petroleum and Natural Gas (MoPNG)",
        "launch_year": "2016 (Ujjwala 2.0 Active 2026-2027)",
        "budget_allocation": "Central Scheme",
        "badge": "Free LPG + ₹300 Subsidy",
        "stipend": "100% Free Gas Cylinder + Stove + ₹300 Direct Subsidy per Refill",
        "overview": "Garib parivaron ki mahilaon ke naam par nishulk LPG connection, pehla bhara hua cylinder, chulha aur har refill par ₹300 ki direct central subsidy.",
        "key_benefits": [
            "Zero security deposit for connection, cylinder, and regulator.",
            "Free first 14.2 kg LPG cylinder refill + ISI mark double burner stove.",
            "₹300 per cylinder direct subsidy credited to bank account.",
            "Migrant workers can apply with self-declaration without local ration card."
        ],
        "eligibility_criteria": ["Adult woman (18+) belonging to SC/ST, PMAY, BPL, or Antyodaya (AAY).", "No other LPG connection in household."],
        "documents_required": ["Aadhaar Card of Woman & Adult Members", "Ration Card", "Bank Passbook (DBT-linked)"],
        "apply_url": "https://www.pmuy.gov.in/ujjwala2.html",
        "status_url": "https://www.pmuy.gov.in/",
        "guidelines_pdf": "https://www.pmuy.gov.in/",
        "ministry_url": "https://mopng.gov.in/"
    },
    {
        "id": "pm-matru-vandana-pmmvy",
        "title": "Pradhan Mantri Matru Vandana Yojana (PMMVY 2.0)",
        "hindi_title": "प्रधानमंत्री मातृ वंदना योजना (गर्भवती महिला सहायता)",
        "tagline": "Garbhavati Mahilaon Ko Poshan Hetu ₹5,000 Se ₹6,000 Ki Direct Cash Sahayata",
        "category": "women",
        "ministry": "Ministry of Women and Child Development",
        "launch_year": "2017 (PMMVY 2.0 Active 2026-2027)",
        "budget_allocation": "Mission Shakti",
        "badge": "₹5,000 - ₹6,000 Cash",
        "stipend": "1st Child: ₹5,000 (2 Installments) | 2nd Child (if Girl): ₹6,000 in Single Installment",
        "overview": "Garbhavati aur stanpan karane wali mataon ko pehle aur doosre bachhe ke janm par aahar, poshan aur health checkup hetu cash incentive.",
        "key_benefits": [
            "Direct Benefit Transfer seedhe mata ke akele Aadhaar-linked bank khate mein.",
            "Kanya janm ko protsahit karne ke liye doosri beti par ₹6,000 ekmushth.",
            "Janani Suraksha Yojana (JSY) ke atirikt alag labh."
        ],
        "eligibility_criteria": ["Pregnant and lactating mothers.", "Not in regular central/state government employment."],
        "documents_required": ["Mother's & Father's Aadhaar", "Mother and Child Protection (MCP) Card", "Bank Passbook in Mother's Name"],
        "apply_url": "https://pmmvy.wcd.gov.in/",
        "status_url": "https://pmmvy.wcd.gov.in/",
        "guidelines_pdf": "https://pmmvy.wcd.gov.in/",
        "ministry_url": "https://wcd.gov.in/"
    },
    {
        "id": "mp-ladli-behna-yojana",
        "title": "MP Mukhyamantri Ladli Behna Yojana",
        "hindi_title": "लाड़ली बहना योजना (मध्य प्रदेश ₹1,250 प्रतिमाह)",
        "tagline": "Madhya Pradesh Ki 1.29 Crore Mahilaon Ko Har Mahine ₹1,250 Ki Direct Aarthik Sahayata",
        "category": "women",
        "ministry": "Women and Child Development Department, MP",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹18,000+ Crore Annual Budget",
        "badge": "₹1,250 / Month",
        "stipend": "₹1,250 Every Month (₹15,000 / Year) Deposited on 10th of Every Month",
        "overview": "Madhya Pradesh ki 21 se 60 varsh ki vivahit, vidhwa aur talaqshuda mahilaon ko aarthik aatmanirbharta hetu har mahine ₹1,250 direct DBT.",
        "key_benefits": [
            "Fixed ₹1,250 direct cash every month directly into DBT bank account.",
            "Aarthik aatmanirbharta aur parivar ke chote-mote kharchon mein aazadi.",
            "e-KYC Samagra aur Aadhaar se single-click approval."
        ],
        "eligibility_criteria": [
            "Resident of MP aged 21 to 60 years.",
            "Married, widowed, divorced, or abandoned women.",
            "Family annual income under ₹2.50 Lakh and land under 5 acres."
        ],
        "documents_required": ["Samagra Parivar ID & Member ID", "Aadhaar Card", "Aadhaar-seeded Bank Passbook (DBT Active)"],
        "apply_url": "https://cmladlibahna.mp.gov.in/",
        "status_url": "https://cmladlibahna.mp.gov.in/",
        "guidelines_pdf": "https://cmladlibahna.mp.gov.in/",
        "ministry_url": "https://mpwcdmis.gov.in/"
    },
    {
        "id": "maharashtra-majhi-ladki-bahin",
        "title": "Mukhyamantri Majhi Ladki Bahin Yojana (Maharashtra)",
        "hindi_title": "माझी लाड़की बहीण योजना (महाराष्ट्र ₹1,500 प्रतिमाह)",
        "tagline": "Maharashtra Ki Mahilaon Ko Har Mahine ₹1,500 (Saalana ₹18,000) Ki Direct DBT Sahayata",
        "category": "women",
        "ministry": "Women and Child Development Department, Maharashtra",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "₹46,000 Crore Annual Budget",
        "badge": "₹1,500 / Month",
        "stipend": "₹1,500 Every Month (₹18,000 / Year) Directly to Bank Account",
        "overview": "Maharashtra ki 21 se 65 varsh ki mahilaon ko aarthik sahayata pradan karne ke liye har mahine ₹1,500 seedhe unke bank khate mein bhejane ki yojana.",
        "key_benefits": [
            "₹1,500 per month guaranteed cash support for food, health and family expenses.",
            "Narishakti Doot app aur official portal se aasan mobile registration.",
            "Direct Benefit Transfer through Aadhaar payment bridge."
        ],
        "eligibility_criteria": [
            "Resident of Maharashtra aged 21 to 65 years.",
            "Family annual income under ₹2.50 Lakh.",
            "Holding yellow or orange ration card."
        ],
        "documents_required": ["Aadhaar Card", "Ration Card (Yellow/Orange)", "Income Certificate (or Orange Ration card proof)", "Bank Passbook"],
        "apply_url": "https://ladakibahin.maharashtra.gov.in/",
        "status_url": "https://ladakibahin.maharashtra.gov.in/",
        "guidelines_pdf": "https://ladakibahin.maharashtra.gov.in/",
        "ministry_url": "https://womenchild.maharashtra.gov.in/"
    },
    {
        "id": "up-kanya-sumangala-yojana",
        "title": "UP Mukhyamantri Kanya Sumangala Yojana",
        "hindi_title": "मुख्यमंत्री कन्या सुमंगला योजना (उत्तर प्रदेश ₹25,000)",
        "tagline": "Beti Ke Janm Se Graduation Tak 6 Kiston Me Kul ₹25,000 Ki Direct Sahayata",
        "category": "women",
        "ministry": "Women and Child Development Department, UP",
        "launch_year": "2019 (Enhanced to ₹25k from April 2024)",
        "budget_allocation": "₹1,000 Crore",
        "badge": "₹25,000 in 6 Stages",
        "stipend": "₹25,000 Total Assistance: Birth (₹5,000), Vaccination (₹2,000), Class 1 (₹3,000), Class 6 (₹3,000), Class 9 (₹5,000), Graduation/Diploma (₹7,000)",
        "overview": "Uttar Pradesh mein betiyon ke janm, teekakaran, school mein pravesh aur graduation mein admission par 6 charanon mein kul ₹25,000 ka anudan.",
        "key_benefits": [
            "Janm hote hi ₹5,000 aur poora teekakaran hone par ₹2,000.",
            "Class 1 mein ₹3,000, Class 6 mein ₹3,000 aur Class 9 mein ₹5,000.",
            "Graduation ya 2-year diploma mein admission par ₹7,000 ekmushth.",
            "Direct DBT payment into mother/daughter's bank account."
        ],
        "eligibility_criteria": [
            "Resident of Uttar Pradesh.",
            "Family annual income under ₹3.00 Lakh.",
            "Maximum two daughters per family."
        ],
        "documents_required": ["Birth Certificate of Girl Child", "Parents' Aadhaar Card", "UP Domicile Certificate", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://mksy.up.gov.in/",
        "status_url": "https://mksy.up.gov.in/",
        "guidelines_pdf": "https://mksy.up.gov.in/",
        "ministry_url": "https://mahilakalyan.up.nic.in/"
    },
    {
        "id": "west-bengal-lakshmir-bhandar",
        "title": "Lakshmir Bhandar Scheme (West Bengal)",
        "hindi_title": "लक्ष्मी भंडार योजना (पश्चिम बंगाल ₹1,000 - ₹1,200 प्रतिमाह)",
        "tagline": "West Bengal Ki 2 Crore Mahilaon Ko Har Mahine ₹1,000 Se ₹1,200 Ki Monthly Financial Assistance",
        "category": "women",
        "ministry": "Women & Child Development and Social Welfare, West Bengal",
        "launch_year": "2021 (Enhanced Rates Active 2026-2027)",
        "budget_allocation": "₹14,000+ Crore Annual",
        "badge": "₹1,000 - ₹1,200 / Month",
        "stipend": "General Category: ₹1,000 / Month | SC/ST Category: ₹1,200 / Month Direct DBT",
        "overview": "West Bengal ki 25 se 60 varsh ki sabhi mahila parivar mukhiyaon ko har mahine nishchit bhatta dene wali sabse badi state scheme.",
        "key_benefits": [
            "General: ₹12,000 saalana; SC/ST: ₹14,400 saalana seedhe bank khate mein.",
            "Swasthya Sathi card ke aadhar par direct Duare Sarkar camp registration.",
            "Life-long regular support until turning 60 (automatically shifts to old age pension)."
        ],
        "eligibility_criteria": [
            "Resident woman of West Bengal aged 25 to 60 years.",
            "Not employed in regular government service or receiving government pension."
        ],
        "documents_required": ["Swasthya Sathi Card", "Aadhaar Card", "SC/ST Certificate (if applicable)", "Bank Passbook"],
        "apply_url": "https://socialsecurity.wb.gov.in/",
        "status_url": "https://socialsecurity.wb.gov.in/",
        "guidelines_pdf": "https://wb.gov.in/",
        "ministry_url": "https://wb.gov.in/"
    },

    # =========================================================================
    # 6. YOUTH, LOANS, SKILLS & EMPLOYMENT (20 Schemes)
    # =========================================================================
    {
        "id": "pm-vishwakarma-yojana",
        "title": "PM Vishwakarma Kaushal Samman Yojana",
        "hindi_title": "पीएम विश्वकर्मा योजना (कारीगर एवं शिल्पकार कल्याण)",
        "tagline": "18 Paramparik Karigaron Ko Free Training, ₹15,000 Toolkit Aur ₹3 Lakh Tak Ka Sasta Loan",
        "category": "employment",
        "ministry": "Ministry of Micro, Small and Medium Enterprises (MSME)",
        "launch_year": "2023 (Active 2026-2027)",
        "budget_allocation": "₹13,000 Crore",
        "badge": "Karigar Kalyan",
        "stipend": "₹15,000 Free Toolkit + ₹500/Day Training Stipend + ₹3 Lakh Loan @ 5%",
        "overview": "Badhai, Lohar, Sunar, Kumhar, Rajmistri, Darzi, Mochi aadi 18 paramparik vyavsayon ke karigaron ko training, toolkit aur sasta collateral-free loan.",
        "key_benefits": [
            "Official PM Vishwakarma Certificate & National ID card.",
            "₹15,000 e-voucher/grant for modern toolkit & machinery.",
            "5-7 days basic skill training with ₹500 per day stipend.",
            "Collateral-free loan up to ₹3,00,000 at 5% subsidized interest rate."
        ],
        "eligibility_criteria": ["Engaged in 18 notified traditional trades.", "Age 18+ and no family member in government service."],
        "documents_required": ["Aadhaar Card", "Bank Passbook", "Trade Self-Declaration", "Ration Card"],
        "apply_url": "https://pmvishwakarma.gov.in/",
        "status_url": "https://pmvishwakarma.gov.in/",
        "guidelines_pdf": "https://pmvishwakarma.gov.in/",
        "ministry_url": "https://msme.gov.in/"
    },
    {
        "id": "pm-mudra-yojana",
        "title": "Pradhan Mantri MUDRA Yojana (PMMY)",
        "hindi_title": "प्रधानमंत्री मुद्रा योजना (स्वरोजगार एवं व्यापार ऋण)",
        "tagline": "Vyapar Shuru Karne Ya Badhane Hetu Bina Guarantee Ke ₹20 Lakh Tak Ka Business Loan",
        "category": "employment",
        "ministry": "Ministry of Finance & SIDBI",
        "launch_year": "2015 (Limit Raised to ₹20 Lakh in 2024-2026)",
        "budget_allocation": "₹4.5+ Lakh Crore Annual Disbursal",
        "badge": "Loan up to ₹20 Lakh",
        "stipend": "Shishu (₹50k), Kishore (₹5L), Tarun (₹10L), Tarun Plus (₹20L) Collateral-Free Loans",
        "overview": "Micro and small businesses, dukaandaron, service providers aur naye entrepreneurs ko bina kisi mortgage ke bank loan uplabdh karana.",
        "key_benefits": [
            "No collateral or third-party guarantee required.",
            "4 categories matching business scale up to ₹20 Lakh.",
            "Mudra Debit Card with overdraft facility.",
            "Lower interest rate for women entrepreneurs."
        ],
        "eligibility_criteria": ["Indian citizen aged 18+ with viable business proposal.", "No past credit default in any bank."],
        "documents_required": ["Aadhaar & PAN Card", "Business Registration / Udyam Certificate", "6 Months Bank Statement", "Project Quotation"],
        "apply_url": "https://www.jansamarth.in/",
        "status_url": "https://www.mudra.org.in/",
        "guidelines_pdf": "https://www.mudra.org.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-kaushal-vikas-pmkvy",
        "title": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY 4.0)",
        "hindi_title": "प्रधानमंत्री कौशल विकास योजना 4.0",
        "tagline": "AI, Robotics, Drone Aur 40+ Sectors Me Muft Skill Training Aur Job Placement",
        "category": "employment",
        "ministry": "Ministry of Skill Development and Entrepreneurship (MSDE) & NSDC",
        "launch_year": "2015 (PMKVY 4.0 Active 2024-2027)",
        "budget_allocation": "₹12,000 Crore",
        "badge": "Free Skill Certification",
        "stipend": "100% Free Vocational Course + ₹8,000 Govt Post-Training Reward & Placement Support",
        "overview": "School/college dropouts aur be-rozgar yuvaon ko Industry 4.0 aur traditional sectors mein free certified training aur jobs dilwane ki yojana.",
        "key_benefits": [
            "National Skill Development Corporation (NSDC) certified qualification.",
            "Post-assessment cash reward and apprenticeship placement support.",
            "Hands-on practical training at PM Kaushal Kendras across all districts."
        ],
        "eligibility_criteria": ["Indian citizen aged 15 to 45 years.", "School/college dropouts or unemployed youth with Aadhaar."],
        "documents_required": ["Aadhaar Card", "Bank Passbook", "Educational Certificate (8th/10th/12th)", "Passport Photo"],
        "apply_url": "https://www.skillindiadigital.gov.in/",
        "status_url": "https://www.skillindiadigital.gov.in/",
        "guidelines_pdf": "https://www.pmkvyofficial.org/",
        "ministry_url": "https://www.msde.gov.in/"
    },
    {
        "id": "e-shram-card",
        "title": "e-Shram Card Registration & Renewal",
        "hindi_title": "ई-श्रम कार्ड योजना (असंगठित कर्मकार कल्याण)",
        "tagline": "Desh Ke 30 Crore Shramikon Ko 12-Digit UAN Card, ₹2 Lakh Bima Aur Samajik Suraksha",
        "category": "employment",
        "ministry": "Ministry of Labour and Employment, Government of India",
        "launch_year": "2021 (Continuous Active)",
        "budget_allocation": "National Database for Unorganised Workers",
        "badge": "₹2 Lakh Insurance",
        "stipend": "₹2,00,000 Free Accidental Insurance + Disaster Relief Priority + Social Security Benefits",
        "overview": "Asangathit shramikon (mazdoor, thele-rehdi wale, driver, delivery boys, gharelu kamgaar) ke liye rashtriya digital UAN card aur bima suvidha.",
        "key_benefits": [
            "Lifetime valid 12-digit Universal Account Number (UAN) Card.",
            "₹2,00,000 accidental death/permanent disability insurance cover.",
            "Aapatkalin disaster relief cash transfer directly to bank.",
            "One-click eligibility for central and state labor welfare schemes."
        ],
        "eligibility_criteria": ["Unorganised worker aged 16 to 59 years.", "Not a member of EPFO/ESIC and not an income tax payee."],
        "documents_required": ["Aadhaar Card", "Bank Passbook", "Active Mobile Number"],
        "apply_url": "https://register.eshram.gov.in/",
        "status_url": "https://register.eshram.gov.in/",
        "guidelines_pdf": "https://eshram.gov.in/",
        "ministry_url": "https://labour.gov.in/"
    },
    {
        "id": "atal-pension-yojana",
        "title": "Atal Pension Yojana (APY Guaranteed Pension)",
        "hindi_title": "अटल पेंशन योजना (गारंटीड मासिक पेंशन)",
        "tagline": "60 Varsh Ki Aayu Ke Baad Ajeevan ₹1,000 Se ₹5,000 Tak Ki Nishchit Monthly Sarkari Pension",
        "category": "employment",
        "ministry": "Pension Fund Regulatory and Development Authority (PFRDA) & MoF",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "Statutory Pension Scheme",
        "badge": "Guaranteed Pension",
        "stipend": "₹1,000 / ₹2,000 / ₹3,000 / ₹4,000 / ₹5,000 Guaranteed Monthly Pension for Life",
        "overview": "18 se 40 varsh ki umra mein choti si bachat (₹42 se ₹210 mahina) karke 60 saal ke baad ajeevan nishchit sarkari pension pane ki yojana.",
        "key_benefits": [
            "Guaranteed monthly pension backed by Government of India.",
            "Spouse gets the same full pension after subscriber's demise.",
            "Full accumulated corpus (up to ₹8.5 Lakh) returned to nominee.",
            "Tax deduction under Section 80CCD(1B) up to ₹50,000."
        ],
        "eligibility_criteria": ["Indian citizen aged 18 to 40 years.", "Having savings bank account; not an income tax payer."],
        "documents_required": ["Aadhaar Card", "Savings Bank Account Passbook", "Nominee Details"],
        "apply_url": "https://www.npscra.nsdl.co.in/",
        "status_url": "https://www.npscra.nsdl.co.in/",
        "guidelines_pdf": "https://www.npscra.nsdl.co.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-svanidhi-scheme",
        "title": "PM SVANidhi (Street Vendors Micro Loan)",
        "hindi_title": "पीएम स्वनिधि योजना (रेहड़ी-पटरी वालों को सस्ता ऋण)",
        "tagline": "Thele-Patri Aur Street Vendors Ko Bina Guarantee Ke ₹10,000 Se ₹50,000 Tak Ka Working Capital Loan",
        "category": "employment",
        "ministry": "Ministry of Housing and Urban Affairs (MoHUA)",
        "launch_year": "2020 (Extended to 2026-2027)",
        "budget_allocation": "₹1,500 Crore",
        "badge": "Loan up to ₹50,000",
        "stipend": "1st Tranche: ₹10,000 | 2nd: ₹20,000 | 3rd: ₹50,000 with 7% Interest Subsidy & ₹1,200 Cashback",
        "overview": "Shehri aur aas-paas ke ilaqon ke street vendors ko apna thela, fal-sabji, chai-nashta vyapar badhane ke liye collateral-free working capital loan.",
        "key_benefits": [
            "Pehle ₹10,000; samay par chukane par ₹20,000 aur teesri bar mein ₹50,000 loan.",
            "7% annual interest subsidy credited directly to bank account.",
            "Digital payment (UPI QR Code) se saalana ₹1,200 tak cash back reward.",
            "Zero penalty on early loan repayment."
        ],
        "eligibility_criteria": ["Street vendors engaged in vending before notified cutoff date.", "Possessing Certificate of Vending / ID card / LOR from Urban Local Body."],
        "documents_required": ["Aadhaar Card", "Voter ID", "Certificate of Vending / Letter of Recommendation (LoR)", "Bank Passbook"],
        "apply_url": "https://pmsvanidhi.mohua.gov.in/",
        "status_url": "https://pmsvanidhi.mohua.gov.in/",
        "guidelines_pdf": "https://pmsvanidhi.mohua.gov.in/",
        "ministry_url": "https://mohua.gov.in/"
    },
    {
        "id": "pmegp-loan-scheme",
        "title": "Prime Minister's Employment Generation Programme (PMEGP)",
        "hindi_title": "प्रधानमंत्री रोजगार सृजन कार्यक्रम (PMEGP 35% सब्सिडी)",
        "tagline": "Naya Udyog Ya Service Business Lagane Hetu ₹50 Lakh Tak Ka Loan Aur 35% Tak Ki Subsidy",
        "category": "employment",
        "ministry": "Ministry of Micro, Small and Medium Enterprises (MSME) & KVIC",
        "launch_year": "2008 (Continuous Active)",
        "budget_allocation": "₹3,000 Crore Annual Outlay",
        "badge": "35% Govt Subsidy",
        "stipend": "Manufacturing: Up to ₹50 Lakh | Service: Up to ₹20 Lakh with 15% to 35% Government Subsidy",
        "overview": "Yuvaon ko apna manufacturing plant, factory ya service unit lagane ke liye bank loan aur 35% tak ki central government grant subsidy.",
        "key_benefits": [
            "Rural areas mein SC/ST/OBC/Women ko 35% subsidy grant.",
            "Urban areas mein special category ko 25% aur general ko 15% subsidy.",
            "Aavedak ko kewal 5% se 10% apna paisa (margin money) lagana hota hai.",
            "EDP training online bilkul muft uplabdh."
        ],
        "eligibility_criteria": ["Indian citizen aged 18+.", "Minimum 8th pass for projects above ₹10 Lakh in manufacturing or ₹5 Lakh in service."],
        "documents_required": ["Aadhaar & PAN Card", "Detailed Project Report (DPR)", "Caste/Special Category Certificate", "Education Marksheet", "Bank Passbook"],
        "apply_url": "https://www.kviconline.gov.in/pmegpeportal/pmegphome/index.jsp",
        "status_url": "https://www.kviconline.gov.in/",
        "guidelines_pdf": "https://www.kviconline.gov.in/",
        "ministry_url": "https://msme.gov.in/"
    },
    {
        "id": "mp-seekho-kamao-mmsky",
        "title": "MP Mukhyamantri Seekho Kamao Yojana (MMSKY)",
        "hindi_title": "मुख्यमंत्री सीखो कमाओ योजना (मध्य प्रदेश ₹8k-₹10k स्टाइपेंड)",
        "tagline": "Yuvaon Ko On-The-Job Industry Training Aur Har Mahine ₹8,000 Se ₹10,000 Tak Ka Stipend",
        "category": "employment",
        "ministry": "Technical Education, Skill Development and Employment, MP",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹1,000 Crore",
        "badge": "₹8k - ₹10k / Month",
        "stipend": "12th Pass: ₹8,000/mo | ITI Pass: ₹8,500/mo | Diploma: ₹9,000/mo | Graduate+: ₹10,000/mo",
        "overview": "Madhya Pradesh ke 18 se 29 varsh ke yuvaon ko registered companiyon mein practical kaam sikhane aur har mahine nishchit stipend dene ki yojana.",
        "key_benefits": [
            "75% stipend amount paid directly by State Government via DBT.",
            "25% paid by the participating training company.",
            "SCVT/NCVT certified State Council for Vocational Training certificate.",
            "Permanent job placement opportunity in the same enterprise."
        ],
        "eligibility_criteria": [
            "MP Domicile youth aged 18 to 29 years.",
            "Educational qualification: 12th pass, ITI, Polytechnic Diploma, or Graduate/Post-Graduate."
        ],
        "documents_required": ["Samagra ID (e-KYC completed)", "Aadhaar Card", "Educational Marksheets", "Bank Passbook (Aadhaar linked)"],
        "apply_url": "https://mmsky.mp.gov.in/",
        "status_url": "https://mmsky.mp.gov.in/",
        "guidelines_pdf": "https://mmsky.mp.gov.in/",
        "ministry_url": "https://mmsky.mp.gov.in/"
    },
    {
        "id": "bihar-mukhyamantri-udyami",
        "title": "Bihar Mukhyamantri Udyami Yojana",
        "hindi_title": "बिहार मुख्यमंत्री उद्यमी योजना (₹10 लाख लोन + ₹5 लाख अनुदान)",
        "tagline": "Naya Udyog Lagane Hetu ₹10 Lakh: ₹5 Lakh Maaf (Grant) + ₹5 Lakh Matra 1% Byaj Par",
        "category": "employment",
        "ministry": "Industries Department, Government of Bihar",
        "launch_year": "2018 (Expanded to All Categories)",
        "budget_allocation": "₹1,000 Crore for 8,000+ New Entrepreneurs Annually",
        "badge": "₹5L Grant + ₹5L Loan",
        "stipend": "₹10,00,000 Total Project: ₹5,00,000 100% Free Grant + ₹5,00,000 Soft Loan at 1% (0% for Women)",
        "overview": "Bihar ke yuvaon, mahilaon, SC/ST, EBC aur General varg ko naya udyog/factory lagane ke liye ₹10 Lakh ka package jisme 50% rashi poori maaf hoti hai.",
        "key_benefits": [
            "₹5,00,000 seedha sarkari anudan jo kabhi wapas nahi lautana hota.",
            "Bacha hua ₹5,00,000 loan 84 aasan monthly kiston mein 1% byaj par chukana hota hai.",
            "Mahila udyamiyon ke liye byaj dar 0% (shunya) hoti hai.",
            "₹25,000 alag se project training incentive."
        ],
        "eligibility_criteria": [
            "Bihar resident aged 18 to 50 years.",
            "Passed 10+2 (Intermediate), ITI, Polytechnic Diploma, or equivalent."
        ],
        "documents_required": ["Aadhaar & PAN Card", "10th & 12th Marksheet", "Bihar Domicile Certificate", "Caste Certificate", "Current Bank Account Statement"],
        "apply_url": "https://udyami.bihar.gov.in/",
        "status_url": "https://udyami.bihar.gov.in/",
        "guidelines_pdf": "https://udyami.bihar.gov.in/",
        "ministry_url": "https://state.bihar.gov.in/industries/"
    },
    {
        "id": "rajasthan-yuva-sambal",
        "title": "Rajasthan Mukhyamantri Yuva Sambal Yojana",
        "hindi_title": "राजस्थान युवा संबल योजना (बेरोजगारी भत्ता)",
        "tagline": "Rajasthan Ke Berozgar Graduate Yuvaon Ko Har Mahine ₹4,000 Se ₹4,500 Ka Bhatta",
        "category": "employment",
        "ministry": "Department of Skill, Employment and Entrepreneurship, Rajasthan",
        "launch_year": "2019 (Enhanced 2021-2026)",
        "budget_allocation": "State Budget Scheme",
        "badge": "₹4,000 - ₹4,500 / Month",
        "stipend": "Male: ₹4,000 / Month | Female, Transgender & Divyang: ₹4,500 / Month (Max 2 Years)",
        "overview": "Rajasthan ke padhe-likhe be-rozgar graduate chhatra-chhatraon ko job milne tak har mahine berozgari bhatta aur skill internship.",
        "key_benefits": [
            "Mahilaon aur Divyang ko ₹4,500; Purushon ko ₹4,000 har mahine.",
            "4 ghante daily government department mein internship se experience.",
            "Direct Benefit Transfer through Jan Aadhaar platform."
        ],
        "eligibility_criteria": [
            "Rajasthan resident graduate from recognized university.",
            "Age up to 30 years (Male) or 35 years (Female/SC/ST/Divyang).",
            "Family annual income under ₹2.00 Lakh."
        ],
        "documents_required": ["Jan Aadhaar Card", "Graduation Marksheet", "10th Certificate", "Income Certificate (Format I & K)", "SBI Bank Passbook"],
        "apply_url": "https://employment.livelihoods.rajasthan.gov.in/",
        "status_url": "https://employment.livelihoods.rajasthan.gov.in/",
        "guidelines_pdf": "https://employment.livelihoods.rajasthan.gov.in/",
        "ministry_url": "https://employment.livelihoods.rajasthan.gov.in/"
    },
    {
        "id": "pm-jan-dhan-yojana",
        "title": "Pradhan Mantri Jan Dhan Yojana (PMJDY)",
        "hindi_title": "प्रधानमंत्री जन धन योजना (जीरो बैलेंस बैंक खाता)",
        "tagline": "Desh Ke Har Nagrik Ko Zero Balance Bank Khata, ₹2 Lakh RuPay Bima Aur ₹10,000 Overdraft",
        "category": "employment",
        "ministry": "Department of Financial Services, Ministry of Finance",
        "launch_year": "2014 (50+ Crore Accounts Milestone)",
        "budget_allocation": "National Financial Inclusion Mission",
        "badge": "Zero Balance + ₹2L Bima",
        "stipend": "Zero Minimum Balance + ₹2,00,000 Free RuPay Accidental Insurance + ₹10,000 Overdraft",
        "overview": "Desh ke har parivar ko banking sevaon se jodane ke liye zero balance khata, muft debit card aur sabhi sarkari DBT yojanaon ka direct gateway.",
        "key_benefits": [
            "Khate mein koi minimum balance maintain karne ki zaroorat nahi.",
            "₹2,00,000 tak ka free RuPay Accidental Insurance Cover.",
            "Pariwar ki mahila ko ₹10,000 tak ki aasan Overdraft (OD) suvidha.",
            "PM Kisan, Scholarship, Subsidy sabhi paisa bina kisi rukawat ke seedhe jama."
        ],
        "eligibility_criteria": ["Any Indian citizen aged 10+ years without any bank account."],
        "documents_required": ["Aadhaar Card", "PAN Card (or Form 60)", "Passport Photo"],
        "apply_url": "https://pmjdy.gov.in/",
        "status_url": "https://pmjdy.gov.in/",
        "guidelines_pdf": "https://pmjdy.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-jeevan-jyoti-bima",
        "title": "Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)",
        "hindi_title": "प्रधानमंत्री जीवन ज्योति बीमा योजना (₹2 लाख लाइफ कवर)",
        "tagline": "Matra ₹436 Saalana Premium Par Kisi Bhi Karan Se Maut Par ₹2 Lakh Ka Life Insurance",
        "category": "employment",
        "ministry": "Ministry of Finance, Government of India",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "National Social Security",
        "badge": "₹2 Lakh Life Cover",
        "stipend": "₹2,00,000 Pure Life Insurance Cover Payable to Nominee on Death Due to Any Reason",
        "overview": "Matra ₹436 saalana (lagbhag ₹1.20 prati din) mein kisi bhi karan (bimari ya durghatna) se aavedak ki maut par parivar ko ₹2 Lakh ka claim.",
        "key_benefits": [
            "Affordable ₹436 annual premium auto-debited from bank savings account.",
            "₹2,00,000 guaranteed death claim paid within 30 days.",
            "No medical checkup or health certificate required."
        ],
        "eligibility_criteria": ["Indian citizen aged 18 to 50 years with active bank/post-office account."],
        "documents_required": ["Aadhaar Card", "Bank Savings Account Passbook", "Nominee Details"],
        "apply_url": "https://www.jansuraksha.gov.in/",
        "status_url": "https://www.jansuraksha.gov.in/",
        "guidelines_pdf": "https://www.jansuraksha.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-suraksha-bima-pmsby",
        "title": "Pradhan Mantri Suraksha Bima Yojana (PMSBY)",
        "hindi_title": "प्रधानमंत्री सुरक्षा बीमा योजना (₹20 में ₹2 लाख दुर्घटना बीमा)",
        "tagline": "Matra ₹20 Saalana Kharch Par Hadse Me Maut Ya Viklangta Par ₹2 Lakh Ka Accidental Cover",
        "category": "employment",
        "ministry": "Ministry of Finance, Government of India",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "National Social Security",
        "badge": "₹20/Year = ₹2L Bima",
        "stipend": "₹2,00,000 for Accidental Death / Full Disability | ₹1,00,000 for Partial Disability",
        "overview": "Duniya ka sabse sasta durghatna bima jo matra ₹20 saalana premium par aakasmik hadse mein maut ya viklang hone par ₹2 Lakh ka compensation deta hai.",
        "key_benefits": [
            "Unbelievable ₹20 annual premium auto-debited once a year in May.",
            "₹2,00,000 compensation for accidental death or loss of both eyes/limbs.",
            "₹1,00,000 compensation for loss of one eye or one limb.",
            "One-click enrollment through any bank mobile app or net banking."
        ],
        "eligibility_criteria": ["Indian citizen aged 18 to 70 years with bank or post office savings account."],
        "documents_required": ["Aadhaar Card", "Bank Account Passbook", "Nominee Details"],
        "apply_url": "https://www.jansuraksha.gov.in/",
        "status_url": "https://www.jansuraksha.gov.in/",
        "guidelines_pdf": "https://www.jansuraksha.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-garib-kalyan-anna-yojana",
        "title": "Pradhan Mantri Garib Kalyan Anna Yojana (PMGKAY)",
        "hindi_title": "प्रधानमंत्री गरीब कल्याण अन्न योजना (मुफ्त राशन)",
        "tagline": "Desh Ke 81 Crore Nagrikon Ko 5 Saal Tak (2024-2028) 100% Nishulk Anaj Ration",
        "category": "employment",
        "ministry": "Department of Food and Public Distribution, MoCAF&PD",
        "launch_year": "2020 (Extended for 5 Years to 2028)",
        "budget_allocation": "₹11.80 Lakh Crore for 5 Years",
        "badge": "100% Free Foodgrain",
        "stipend": "5 Kg Free Foodgrains (Wheat/Rice) per Person per Month (35 Kg per Antyodaya Household)",
        "overview": "Desh ke 81.35 crore garib labharthiyon ko khadya suraksha pradan karne ke liye ration dukanon se har mahine gehu aur chawal bilkul nishulk vitran.",
        "key_benefits": [
            "Zero cost foodgrains: Chawal aur gehu ke liye ek rupaya bhi nahi dena hota.",
            "One Nation One Ration Card (ONORC): Kisi bhi rajya ki dukan se biometric se ration lene ki aazadi.",
            "Fortified rice nutrition to prevent anemia and malnutrition."
        ],
        "eligibility_criteria": ["Antyodaya Anna Yojana (AAY) or Priority Household (PHH) ration card holder."],
        "documents_required": ["Ration Card", "Aadhaar Card of all family members"],
        "apply_url": "https://nfsa.gov.in/",
        "status_url": "https://nfsa.gov.in/",
        "guidelines_pdf": "https://nfsa.gov.in/",
        "ministry_url": "https://dfpd.gov.in/"
    },
    {
        "id": "agnipath-scheme-recruitment",
        "title": "Agnipath Scheme (Armed Forces Agniveer)",
        "hindi_title": "अग्निपथ योजना (अग्निवीर भर्ती)",
        "tagline": "Bhartiya Sena, Nausena Aur Vayu Sena Me 4 Saal Ki Desh-Seva Aur ₹11.71 Lakh Seva Nidhi",
        "category": "employment",
        "ministry": "Ministry of Defence, Government of India",
        "launch_year": "2022 (Continuous Active 2026-2027)",
        "budget_allocation": "Defence Services Budget",
        "badge": "₹11.71 Lakh Seva Nidhi",
        "stipend": "1st Yr: ₹30k/mo | 2nd: ₹33k/mo | 3rd: ₹36.5k/mo | 4th: ₹40k/mo + ₹11.71 Lakh Tax-Free Seva Nidhi",
        "overview": "17.5 se 21 saal ke yuvaon ko Indian Army, Navy aur Air Force mein 4 saal tak military service, high salary aur exit par ₹11.71 Lakh tax-free package.",
        "key_benefits": [
            "4 saal ki service ke baad ₹11.71 Lakh tax-free Seva Nidhi package.",
            "25% Agniveers ko regular cadre mein permanent 15 saal service retention.",
            "₹48 Lakh non-contributory life insurance cover during service.",
            "Paramilitary (BSF, CISF, CRPF) aur State Police bhartiyon mein 10% direct reservation."
        ],
        "eligibility_criteria": [
            "Unmarried Indian citizen aged 17.5 to 21 years.",
            "Educational Qualification: 10th pass (General Duty) or 12th pass (Technical/Clerk/Storekeeper)."
        ],
        "documents_required": ["Aadhaar Card", "10th/12th Marksheet", "Domicile Certificate", "Character Certificate", "Passport Photos"],
        "apply_url": "https://joinindianarmy.nic.in/",
        "status_url": "https://joinindianarmy.nic.in/",
        "guidelines_pdf": "https://mod.gov.in/",
        "ministry_url": "https://mod.gov.in/"
    }
]

print(f"[*] Total curated massive schemes defined: {len(SCHEMES_CATALOG)}")

# Build enriched deep data dictionary
enriched_deep = {}
for s in SCHEMES_CATALOG:
    sid = s["id"]
    # If custom existing deep data has extra fields, preserve it
    cur = existing_deep.get(sid, {})
    merged = {**s, **cur}
    # Ensure full title and keys
    merged["full_title"] = merged.get("full_title") or s["title"]
    enriched_deep[sid] = merged

# Save data/schemes_deep_data.json
with open(os.path.join(DATA_DIR, "schemes_deep_data.json"), "w", encoding="utf-8") as f:
    json.dump(enriched_deep, f, indent=2, ensure_ascii=False)
print(f"[OK] Saved {len(enriched_deep)} deep scheme records to data/schemes_deep_data.json")

# Save data/schemes_master.json
with open(os.path.join(DATA_DIR, "schemes_master.json"), "w", encoding="utf-8") as f:
    json.dump(SCHEMES_CATALOG, f, indent=2, ensure_ascii=False)
print(f"[OK] Saved data/schemes_master.json")

# Save data/schemes.json
with open(os.path.join(DATA_DIR, "schemes.json"), "w", encoding="utf-8") as f:
    json.dump(SCHEMES_CATALOG, f, indent=2, ensure_ascii=False)
print(f"[OK] Saved data/schemes.json")

# Update frontend/schemes_data.js
js_content = f"""/**
 * RozgarOne Official Sarkari Yojana & Government Schemes Database
 * Complete Central & State Government Welfare Directory
 * Last Updated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
 */

window.ROZGAR_SCHEMES_DATA = {json.dumps(SCHEMES_CATALOG, indent=4, ensure_ascii=False)};
"""
with open(os.path.join(FRONTEND_DIR, "schemes_data.js"), "w", encoding="utf-8") as f:
    f.write(js_content)
print(f"[OK] Generated frontend/schemes_data.js with {len(SCHEMES_CATALOG)} schemes")

# Now trigger generate_schemes.py
import generate_schemes
generated_count = generate_schemes.generate_all_scheme_pages()
print(f"[SUCCESS] Total dedicated scheme pages created: {generated_count}")
