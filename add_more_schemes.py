"""
Pushes schemes database past 110+ comprehensive Central and State Welfare Schemes.
"""

import os
import json
import time

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

with open(os.path.join(DATA_DIR, "schemes.json"), "r", encoding="utf-8") as f:
    schemes = json.load(f)

existing_ids = {s["id"] for s in schemes}

ROUND2_SCHEMES = [
    {
        "id": "janani-suraksha-yojana-jsy",
        "title": "Janani Suraksha Yojana (JSY Cash Assistance)",
        "hindi_title": "जननी सुरक्षा योजना (अस्पताल डिलीवरी नकद सहायता)",
        "tagline": "Sarkari Aspataal Me Surakshit Prasav (Delivery) Par Mahila Ko ₹1,400 Se ₹1,000 Cash",
        "category": "health",
        "ministry": "Ministry of Health and Family Welfare",
        "launch_year": "2005 (Continuous Active)",
        "budget_allocation": "National Health Mission (NHM)",
        "badge": "Delivery Cash Incentive",
        "stipend": "Rural: ₹1,400 Cash | Urban: ₹1,000 Cash Paid Directly at the Hospital Upon Delivery",
        "overview": "Mata aur shishu dono ki suraksha ke liye sarkari aspataal mein institutional delivery karwane par seedha cash bhatta.",
        "key_benefits": [
            "Dehati kshetra ki mahila ko ₹1,400 aur shehri mahila ko ₹1,000 cash.",
            "ASHA worker ko delivery karwane par ₹600 tak ka samman-rashi bhatta.",
            "Nishulk delivery, dawai, test aur ambulance suvidha."
        ],
        "eligibility_criteria": ["Pregnant women delivering in government or accredited private hospital.", "BPL/SC/ST prioritized."],
        "documents_required": ["Aadhaar Card", "MCP Card (Mamta Card)", "Bank Passbook"],
        "apply_url": "https://nhm.gov.in/index1.php?lang=1&level=3&sublinkid=841&lid=309",
        "status_url": "https://nhm.gov.in/",
        "guidelines_pdf": "https://nhm.gov.in/",
        "ministry_url": "https://mohfw.gov.in/"
    },
    {
        "id": "mission-indradhanush-vaccination",
        "title": "Mission Indradhanush (Universal Immunization)",
        "hindi_title": "मिशन इंद्रधनुष (मुफ्त सम्पूर्ण टीकाकरण)",
        "tagline": "Navjaat Shishu Aur Garbhavati Mataon Ko 12 Janleva Bimariyon Se Muft Teekakaran",
        "category": "health",
        "ministry": "Ministry of Health and Family Welfare",
        "launch_year": "2014 (Intensified Mission Indradhanush Active)",
        "budget_allocation": "National Health Mission",
        "badge": "100% Free Vaccination",
        "stipend": "100% Free Vaccines against 12 Life-Threatening Diseases at All Anganwadi & Govt Centers",
        "overview": "Desh ke sabhi bachhon ko Polio, Khusra, Rubella, Tetanus, Diphtheria, Kali Khansi aur Hepatitis B se bachane hetu muft teekakaran.",
        "key_benefits": [
            "12 janleva bimariyon se poori ajeevan suraksha.",
            "U-WIN digital portal dwara electronic vaccination certificate.",
            "Door-daraaz ke gaon mein mobile health teams dwara doorstep teeka."
        ],
        "eligibility_criteria": ["All infants (0 to 2 years) and pregnant women."],
        "documents_required": ["Birth Certificate / Aadhaar (if available)", "Mother and Child Protection (MCP) Card"],
        "apply_url": "https://uwin.mohfw.gov.in/",
        "status_url": "https://uwin.mohfw.gov.in/",
        "guidelines_pdf": "https://nhm.gov.in/",
        "ministry_url": "https://mohfw.gov.in/"
    },
    {
        "id": "tele-manas-mental-health",
        "title": "Tele-MANAS (Free National Mental Health Helpline)",
        "hindi_title": "टेली-मानस (निशुल्क राष्ट्रीय मानसिक स्वास्थ्य परामर्श)",
        "tagline": "Tanaav, Anxiety, Depression Aur Exam Stress Par 24x7 Nishulk Psychiatrist Counseling",
        "category": "health",
        "ministry": "Ministry of Health and Family Welfare & NIMHANS",
        "launch_year": "2022 (Continuous Active)",
        "budget_allocation": "National Health Mission",
        "badge": "24x7 Toll-Free Counseling",
        "stipend": "100% Free Confidential Video / Audio Mental Health Counseling by Clinical Psychologists",
        "overview": "Students aur aam nagrikon ko exam stress, depression aur tanaav se nikalne ke liye 20 se adhik bhashaon mein 24 ghante muft phone counseling.",
        "key_benefits": [
            "Toll-free 14416 dial karke kisi bhi samay expert doctor se baat karein.",
            "20+ bhashaon (Hindi, English aur regional languages) mein suvidha.",
            "Pehchan poori tarah confidential aur surakshit rakhi jaati hai."
        ],
        "eligibility_criteria": ["Open to all Indian citizens, students, and youth."],
        "documents_required": ["None required (Direct Phone Call)"],
        "apply_url": "https://telemanas.mohfw.gov.in/",
        "status_url": "https://telemanas.mohfw.gov.in/",
        "guidelines_pdf": "https://telemanas.mohfw.gov.in/",
        "ministry_url": "https://mohfw.gov.in/"
    },
    {
        "id": "deendayal-antyodaya-nrlm",
        "title": "Deendayal Antyodaya Yojana - NRLM (Aajeevika SHG)",
        "hindi_title": "दीनदयाल अंत्योदय योजना - एनआरएलएम (स्वयं सहायता समूह ऋण)",
        "tagline": "Gramin Mahila Swayam Sahayata Samuhon (SHG) Ko Matra 4% Byaj Par ₹10 Lakh Tak Ka Loan",
        "category": "women",
        "ministry": "Ministry of Rural Development, Government of India",
        "launch_year": "2011 (Revamped & Active 2026-2027)",
        "budget_allocation": "₹14,000+ Crore for Lakhpati Didi Mission",
        "badge": "Lakhpati Didi Mission",
        "stipend": "Collateral-Free Bank Loans up to ₹10-₹20 Lakh at 7% Interest (4% with prompt subvention)",
        "overview": "10 crore gramin mahilaon ko Self Help Groups (SHG) se jodkar unhein Lakhpati Didi banane aur vyapar shuru karne hetu sasta loan.",
        "key_benefits": [
            "Collateral-free revolving fund aur community investment fund.",
            "Achar, papad, handloom, dairy, tailoring vyapar hetu bank loan.",
            "Lakhpati Didi banakar saalana ₹1,00,000+ aamdani ka lakshya."
        ],
        "eligibility_criteria": ["Rural poor women member of a recognized Self-Help Group (SHG)."],
        "documents_required": ["SHG Membership Resolution", "Aadhaar Card", "SHG Group Bank Passbook"],
        "apply_url": "https://aajeevika.gov.in/",
        "status_url": "https://aajeevika.gov.in/",
        "guidelines_pdf": "https://aajeevika.gov.in/",
        "ministry_url": "https://rural.nic.in/"
    },
    {
        "id": "ddu-gky-rural-skills",
        "title": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana (DDU-GKY)",
        "hindi_title": "दीनदयाल उपाध्याय ग्रामीण कौशल्या योजना",
        "tagline": "Gramin Berozgar Yuvaon Ko Nishulk Residential Skill Training Aur Private Sector Me Guaranteed Job",
        "category": "employment",
        "ministry": "Ministry of Rural Development",
        "launch_year": "2014 (Continuous Active)",
        "budget_allocation": "National Rural Livelihoods Mission",
        "badge": "Free Residential Skills",
        "stipend": "100% Free Fooding, Lodging, Uniform, Books & Mandatory 70% Placement Guarantee",
        "overview": "15 se 35 varsh ke gaon ke garib yuvaon ko nishulk rehna-khana aur industry-standard skill training dekar mahina kam se kam ₹10,000 ki naukri dilwana.",
        "key_benefits": [
            "Hospitality, Retail, IT, Healthcare aur Automobile sectors mein training.",
            "Minimum 70% candidates ki guaranteed salary placement.",
            "Tablet/computer lab access aur English speaking classes."
        ],
        "eligibility_criteria": ["Rural youth aged 15 to 35 years (up to 45 for SC/ST/Women/Divyang).", "Belonging to rural poor household."],
        "documents_required": ["Aadhaar Card", "Educational Marksheets", "BPL Card / MGNREGA Job Card of Family", "Passport Photos"],
        "apply_url": "http://ddugky.gov.in/",
        "status_url": "http://ddugky.gov.in/",
        "guidelines_pdf": "http://ddugky.gov.in/",
        "ministry_url": "https://rural.nic.in/"
    },
    {
        "id": "pm-formalisation-micro-food-pmfme",
        "title": "PM Formalisation of Micro Food Processing Enterprises (PMFME)",
        "hindi_title": "पीएम सूक्ष्म खाद्य प्रसंस्करण उद्यम योजना (PMFME 35% सब्सिडी)",
        "tagline": "Khana/Food Processing Unit (Aata Chakki, Masala, Bakery, Achar) Lagane Hetu ₹10 Lakh Tak 35% Subsidy",
        "category": "employment",
        "ministry": "Ministry of Food Processing Industries (MoFPI)",
        "launch_year": "2020 (Extended to 2026-2027)",
        "budget_allocation": "₹10,000 Crore",
        "badge": "35% Food Subsidy",
        "stipend": "Credit-Linked Capital Subsidy of 35% of Eligible Project Cost (Maximum ₹10,00,000)",
        "overview": "Gaon aur shehar mein masala udyog, bakery, namkeen, juice, sarson tel kolhu aur food packing units lagane par ₹10 Lakh tak ki 35% direct subsidy.",
        "key_benefits": [
            "35% seedha capital subsidy grant loan account mein jama.",
            "Self-Help Groups (SHG) ko seed capital ₹40,000 per member alag se.",
            "Free FSSAI registration aur brand packaging support."
        ],
        "eligibility_criteria": ["Individual entrepreneur, FPO, SHG, or producer cooperative.", "Micro food processing enterprise."],
        "documents_required": ["Aadhaar & PAN Card", "Detailed Project Report (DPR)", "Land / Electricity Document", "Bank Passbook"],
        "apply_url": "https://pmfme.mofpi.gov.in/",
        "status_url": "https://pmfme.mofpi.gov.in/",
        "guidelines_pdf": "https://pmfme.mofpi.gov.in/",
        "ministry_url": "https://mofpi.gov.in/"
    },
    {
        "id": "paramparagat-krishi-pkvy",
        "title": "Paramparagat Krishi Vikas Yojana (PKVY Organic Farming)",
        "hindi_title": "परम्परागत कृषि विकास योजना (जैविक खेती ₹50,000 सब्सिडी)",
        "tagline": "Khet Me Desi Jaivik Kheti Karne Hetu Prati Hectare ₹50,000 Ki Direct Sahayata",
        "category": "farmer",
        "ministry": "Ministry of Agriculture and Farmers Welfare",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "National Mission for Sustainable Agriculture",
        "badge": "₹50,000 / Hectare",
        "stipend": "₹50,000 per Hectare for 3 Years (₹31,000 Direct Cash for Bio-fertilizers + ₹19,000 Value Addition)",
        "overview": "Khad-keetnashak mukt shuddh jaivik (organic) kheti karne wale kisano ke samooh ko 3 saal mein prati hectare ₹50,000 ka direct anudan.",
        "key_benefits": [
            "₹31,000 seedhe kisan ke khate mein bio-fertilizer aur desi beej khareedne hetu.",
            "PGS-India organic certification nishulk uplabdh.",
            "Jaivik fasal mandi mein 20% se 40% mehenge daam par bikti hai."
        ],
        "eligibility_criteria": ["Farmers group/cluster forming minimum 20 or 50 hectares."],
        "documents_required": ["Aadhaar Card", "Khasra-Khatauni", "Group Agreement", "Bank Passbook"],
        "apply_url": "https://pgsindia-ncof.gov.in/",
        "status_url": "https://pgsindia-ncof.gov.in/",
        "guidelines_pdf": "https://pgsindia-ncof.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "rashtriya-gokul-mission",
        "title": "Rashtriya Gokul Mission (Dairy Breed Improvement)",
        "hindi_title": "राष्ट्रीय गोकुल मिशन (देसी गाय संवर्धन एवं डेयरी सब्सिडी)",
        "tagline": "Desi Gaay (Gir, Sahiwal, Red Sindhi) Dairy Unit Lagane Par 50% Tak Ki Subsidy",
        "category": "farmer",
        "ministry": "Department of Animal Husbandry and Dairying",
        "launch_year": "2014 (Active 2026-2027)",
        "budget_allocation": "₹2,400 Crore",
        "badge": "50% Dairy Subsidy",
        "stipend": "50% Capital Subsidy up to ₹2 Crore for Breed Multiplication Farms & Dairy Units",
        "overview": "Uchha gunwatta wali desi dudharu gaay paalne, IVF embryo transfer aur modern dairy farm kholne par 50% tak ki bhaari subsidy.",
        "key_benefits": [
            "50% capital subsidy directly by Central Government.",
            "Sex-sorted semen dwara matra bachhiya paida hone ki 90% guarantee.",
            "Pashu kalyan bima aur free artificial insemination at doorstep."
        ],
        "eligibility_criteria": ["Farmers, dairy entrepreneurs, Cooperatives, FPOs."],
        "documents_required": ["Aadhaar & PAN Card", "Dairy Land Proof", "Bank Sanction Letter", "DPR"],
        "apply_url": "https://dahd.nic.in/",
        "status_url": "https://dahd.nic.in/",
        "guidelines_pdf": "https://dahd.nic.in/",
        "ministry_url": "https://dahd.nic.in/"
    },
    {
        "id": "mahila-samman-savings-certificate",
        "title": "Mahila Samman Savings Certificate (MSSC)",
        "hindi_title": "महिला सम्मान बचत पत्र (7.5% निश्चित ब्याज दर)",
        "tagline": "Mahilaon Aur Balikaon Hetu 2 Saal Ki Bachat Par 7.5% Ka Shuddh Sarkari Byaj",
        "category": "women",
        "ministry": "Ministry of Finance & Department of Posts",
        "launch_year": "2023 (Active 2026-2027)",
        "budget_allocation": "Small Savings Scheme",
        "badge": "7.5% Fixed Interest",
        "stipend": "7.5% Annual Compounded Guaranteed Return on Deposits up to ₹2,00,000 for 2 Years",
        "overview": "Desh ki kisi bhi umra ki mahila ya ladki ke naam par matra ₹1,000 se lekar ₹2 Lakh tak jama karke 2 saal mein 7.5% guaranteed byaj pane ki yojana.",
        "key_benefits": [
            "7.5% safe and sovereign government backed interest rate.",
            "1 saal baad aapatkaal mein 40% partial withdrawal ki suvidha.",
            "Desh ke sabhi Post Office aur Banks mein 2 minute mein khata open."
        ],
        "eligibility_criteria": ["Any woman or girl child (opened by guardian)."],
        "documents_required": ["Aadhaar Card", "PAN Card", "Passport Photo"],
        "apply_url": "https://www.indiapost.gov.in/",
        "status_url": "https://www.indiapost.gov.in/",
        "guidelines_pdf": "https://www.indiapost.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "swachh-bharat-mission-toilet",
        "title": "Swachh Bharat Mission (Gramin Toilet Incentive)",
        "hindi_title": "स्वच्छ भारत मिशन (शौचालय निर्माण ₹12,000 सहायता)",
        "tagline": "Ghar Me Pakka Shouchalaya Banane Hetu ₹12,000 Ki Direct DBT Aarthik Sahayata",
        "category": "energy",
        "ministry": "Department of Drinking Water and Sanitation, Ministry of Jal Shakti",
        "launch_year": "2014 (Phase 2 ODF Plus Active)",
        "budget_allocation": "₹1.40 Lakh Crore",
        "badge": "₹12,000 Toilet Grant",
        "stipend": "₹12,000 Direct Cash Incentive (Central ₹7,200 + State ₹4,800) into Beneficiary Bank Account",
        "overview": "Gaon ke jin garib parivaron ke ghar mein shouchalaya nahi hai, unhein do-gaddha pakka shouchalaya banane ke liye ₹12,000 ka anudan.",
        "key_benefits": [
            "₹12,000 direct bank transfer in applicant's bank account.",
            "Khule mein shauch se mukti aur mahilaon ki suraksha aur samman.",
            "Online SBM portal se self-registration aur geo-tagging se payment."
        ],
        "eligibility_criteria": ["Rural household without a functional toilet.", "Not previously benefited under SBM."],
        "documents_required": ["Aadhaar Card", "Bank Passbook with IFSC", "Under-construction Toilet Photo"],
        "apply_url": "https://sbm.gov.in/sbmphase2/",
        "status_url": "https://sbm.gov.in/sbmphase2/",
        "guidelines_pdf": "https://swachhbharatmission.ddws.gov.in/",
        "ministry_url": "https://jalshakti.gov.in/"
    },
    {
        "id": "ujala-led-scheme",
        "title": "UJALA Scheme (Unnat Jyoti by Affordable LEDs)",
        "hindi_title": "उजाला योजना (सस्ते एलईडी बल्ब एवं पंखे)",
        "tagline": "Bijli Bill Kam Karne Hetu 70 Se 80 Rupaye Me 9W LED Bulb Aur Subsidized Fans",
        "category": "energy",
        "ministry": "Ministry of Power & EESL",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "National Energy Efficiency Mission",
        "badge": "Subsidized LED Bulbs",
        "stipend": "High-Efficiency 9W LED Bulbs at ₹70 and 5-Star Ceiling Fans at Subsidized Govt Rates",
        "overview": "Desh bhar ke bijli upbhoktaon ko bijli ki khapat 80% tak kam karne ke liye saste daam par 3 saal ki warranty wale LED bulbs uplabdh karana.",
        "key_benefits": [
            "Peele bulb ki tulna mein 80% bijli ki bachat.",
            "Har mahine bijli bill mein seedhi bachat.",
            "3 saal ki comprehensive replacement warranty."
        ],
        "eligibility_criteria": ["All domestic residential electricity consumers."],
        "documents_required": ["Latest Electricity Bill", "Aadhaar Card / ID Proof"],
        "apply_url": "https://www.ujala.gov.in/",
        "status_url": "https://www.ujala.gov.in/",
        "guidelines_pdf": "https://www.ujala.gov.in/",
        "ministry_url": "https://powermin.gov.in/"
    },
    {
        "id": "pm-poshan-mid-day-meal",
        "title": "PM POSHAN Scheme (Pradhan Mantri Poshan Shakti Nirman)",
        "hindi_title": "पीएम पोषण योजना (मिड-डे मील गर्म पका भोजन)",
        "tagline": "Sarkari Schoolon Ke 12 Crore Bachhon Ko Rozana Nishulk Poshtik Garam Bhojan",
        "category": "student",
        "ministry": "Department of School Education and Literacy, Ministry of Education",
        "launch_year": "1995 (Revamped as PM POSHAN 2021-2026)",
        "budget_allocation": "₹12,800 Crore Annual",
        "badge": "Free Hot Nutritious Meal",
        "stipend": "100% Free Daily Hot Cooked Meal with Specified Calories & Protein for Class 1 to 8 Students",
        "overview": "Desh ke sabhi sarkari aur sarkari sahayata-prapt schoolon mein padhne wale bachhon ko dopahar ka swadisht poshtik bhojan aur poshan kit.",
        "key_benefits": [
            "Primary: 450 calories aur 12 gram protein; Upper Primary: 700 calories aur 20 gram protein.",
            "Kuposhan (malnutrition) se mukti aur school attendance mein bhatreen sudhar.",
            "Tithi Bhojan community celebration food sharing."
        ],
        "eligibility_criteria": ["Children studying in Classes 1 to 8 in Government, Local Body, and Govt-aided schools."],
        "documents_required": ["School Enrolment (Automatic free benefit)"],
        "apply_url": "https://pmposhan.education.gov.in/",
        "status_url": "https://pmposhan.education.gov.in/",
        "guidelines_pdf": "https://pmposhan.education.gov.in/",
        "ministry_url": "https://www.education.gov.in/"
    },
    {
        "id": "delhi-mukhyamantri-tirth-yatra",
        "title": "Delhi Mukhyamantri Tirth Yatra Yojana",
        "hindi_title": "मुख्यमंत्री तीर्थ यात्रा योजना (दिल्ली बुजुर्गों को फ्री तीर्थ यात्रा)",
        "tagline": "Delhi Ke 60+ Varsh Ke Buzurgon Ko Ayodhya, Rameshwaram, Dwarka Ki 100% Free Tirth Yatra",
        "category": "employment",
        "ministry": "Revenue Department, Govt of NCT of Delhi",
        "launch_year": "2018 (Continuous Active)",
        "budget_allocation": "State Budget Scheme",
        "badge": "100% Free Pilgrimage",
        "stipend": "100% Free AC Train Travel, AC Hotel Stay, Fooding, Local Sightseeing & ₹1 Lakh Travel Insurance",
        "overview": "Delhi ke varishth nagrikon ko Ayodhya Ram Mandir, Vaishno Devi, Rameshwaram, Shirdi aur Golden Temple ki poori nishulk yatra.",
        "key_benefits": [
            "AC train ticket, deluxe hotel accommodation aur shuddh khana 100% muft.",
            "70 saal se bade buzurgo ko ek yuva attendant le jane ki nishulk suvidha.",
            "Har yatri ke liye ₹1,00,000 ka travel accidental insurance."
        ],
        "eligibility_criteria": ["Delhi resident aged 60+ years.", "Not employed in government service or an income tax payer."],
        "documents_required": ["Delhi Voter ID Card", "Aadhaar Card", "Medical Fitness Certificate", "MLA Recommendation Form"],
        "apply_url": "https://edistrict.delhigovt.nic.in/",
        "status_url": "https://edistrict.delhigovt.nic.in/",
        "guidelines_pdf": "https://delhi.gov.in/",
        "ministry_url": "https://delhi.gov.in/"
    },
    {
        "id": "delhi-ladli-scheme",
        "title": "Delhi Ladli Scheme (Girl Child Financial Security)",
        "hindi_title": "दिल्ली लाड़ली योजना (बालिका वित्तीय सुरक्षा)",
        "tagline": "Beti Ke Janm Se 12th Pass Hone Tak Sarkar Dwara ₹35,000 Se ₹40,000 Tak Ka Sanchit Fund",
        "category": "women",
        "ministry": "Department of Women and Child Development, Delhi",
        "launch_year": "2008 (Continuous Active)",
        "budget_allocation": "State Budget Scheme",
        "badge": "Deposits up to ₹40,000",
        "stipend": "₹11,000 at Institutional Birth + ₹5,000 at Each School Admission Milestone (Class 1, 6, 9, 10, 12)",
        "overview": "Delhi mein beti ke janm aur schooling par SBILIFE dwara FD deposit jo beti ke 18 saal hone aur 10th/12th pass karne par byaj sahit milti hai.",
        "key_benefits": [
            "Janm par ₹11,000 aur har class promotion par ₹5,000 ki fixed deposit.",
            "18 saal hone par lagbhag ₹1,00,000 se adhik ki maturity rashi.",
            "Beti ki uchh shiksha ke liye surakshit fund."
        ],
        "eligibility_criteria": ["Born in Delhi with family living in Delhi for at least 3 years.", "Family annual income under ₹1.00 Lakh."],
        "documents_required": ["Birth Certificate of Girl Child", "Parents 3-Year Delhi Residence Proof", "Income Certificate", "School Admission Proof"],
        "apply_url": "https://edistrict.delhigovt.nic.in/",
        "status_url": "https://edistrict.delhigovt.nic.in/",
        "guidelines_pdf": "https://wcd.delhi.gov.in/",
        "ministry_url": "https://wcd.delhi.gov.in/"
    },
    {
        "id": "andhra-pradesh-rythu-bharosa",
        "title": "YSR Rythu Bharosa - PM KISAN (Andhra Pradesh)",
        "hindi_title": "वायएसआर रायथू भरोसा (आंध्र प्रदेश किसानों को ₹13,500)",
        "tagline": "Andhra Pradesh Ke Kisano Ko Saalana ₹13,500 (₹7,500 State + ₹6,000 PM Kisan) Direct Aid",
        "category": "farmer",
        "ministry": "Agriculture & Cooperation Department, Andhra Pradesh",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "₹7,000 Crore Annual",
        "badge": "₹13,500 / Year",
        "stipend": "₹13,500 per Farmer Household per Year Deposited Before Kharif, Rabi and Sankranti",
        "overview": "Andhra Pradesh ke sabhi bhu-dhari aur tenant kisano ko kheti ki tayari ke liye har saal teen kiston mein kul ₹13,500 ki direct sahayata.",
        "key_benefits": [
            "Fasal bone se pehle kisan ke khate mein seedhe kist transfer.",
            "Tenant farmers (batai-dar SC/ST/BC/Minority) ko poori ₹13,500 state fund se.",
            "Rythu Bharosa Kendras (RBK) par doorstep services."
        ],
        "eligibility_criteria": ["Andhra Pradesh farmer or recognized tenant cultivator.", "Valid land record / CCRC card."],
        "documents_required": ["Aadhaar Card", "Pattadar Passbook / CCRC Agreement", "Bank Passbook"],
        "apply_url": "https://ysrrythubharosa.ap.gov.in/",
        "status_url": "https://ysrrythubharosa.ap.gov.in/",
        "guidelines_pdf": "https://ysrrythubharosa.ap.gov.in/",
        "ministry_url": "https://agriculture.ap.gov.in/"
    },
    {
        "id": "andhra-jagananna-vidya-deevena",
        "title": "Jagananna Vidya Deevena (AP 100% College Fee Reimbursement)",
        "hindi_title": "जगनान्ना विद्या दीवेना (आंध्र प्रदेश शत-प्रतिशत फीस प्रतिपूर्ति)",
        "tagline": "Polytechnic, ITI, Engineering Aur Degree Chhatron Ki 100% Tuition Fees Sarkar Degi",
        "category": "student",
        "ministry": "Higher Education Department, Andhra Pradesh",
        "launch_year": "2020 (Continuous Active)",
        "budget_allocation": "₹3,500 Crore Annual",
        "badge": "100% Fee Reimbursement",
        "stipend": "100% Full Tuition Fee Reimbursed Directly into Mother's Bank Account Every Quarter",
        "overview": "Polytechnic, ITI, Engineering (B.Tech), Medicine, MBA aur Degree college ki lakho rupaye ki poori fees seedhe chhatra ki mata ke khate mein deposit.",
        "key_benefits": [
            "Complete tuition fee waiver credited quarterly.",
            "Vasathi Deevena yojana se hostel kharch hetu ₹20,000 extra alag se.",
            "Garib chhatron ke liye professional education poori tarah free."
        ],
        "eligibility_criteria": ["Andhra Pradesh domicile student.", "Enrolled in recognized college with minimum 75% attendance.", "Family annual income under ₹2.50 Lakh."],
        "documents_required": ["Aadhaar Card of Student & Mother", "Integrated Caste & Income Certificate", "College Fee Details", "Mother's Bank Passbook"],
        "apply_url": "https://jnanabhumi.ap.gov.in/",
        "status_url": "https://jnanabhumi.ap.gov.in/",
        "guidelines_pdf": "https://jnanabhumi.ap.gov.in/",
        "ministry_url": "https://jnanabhumi.ap.gov.in/"
    },
    {
        "id": "tamilnadu-kalaignar-magalir-urimai",
        "title": "Kalaignar Magalir Urimai Thittam (Tamil Nadu)",
        "hindi_title": "कलैग्नार मगलिर उरीमई थिट्टम (तमिलनाडु ₹1,000 प्रतिमाह)",
        "tagline": "Tamil Nadu Ki 1.15 Crore Mahilaon Ko Har Mahine ₹1,000 (Saalana ₹12,000) Ki Direct Pension",
        "category": "women",
        "ministry": "Special Programme Implementation Department, Tamil Nadu",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹13,700 Crore Annual Outlay",
        "badge": "₹1,000 / Month",
        "stipend": "₹1,000 Every Month (₹12,000 / Year) Credited on 15th of Every Month via DBT",
        "overview": "Tamil Nadu ki parivar ki mahila mukhiyaon ko unke gharelu shram aur aatmanirbharta hetu har mahine ₹1,000 ki universal rights entitlement rashi.",
        "key_benefits": [
            "Fixed ₹1,000 monthly financial rights transfer.",
            "Direct Benefit Transfer through Aadhaar payment system.",
            "Doorstep camps in all ration shops for seamless registration."
        ],
        "eligibility_criteria": ["Resident woman of Tamil Nadu aged 21+.", "Family annual income under ₹2.50 Lakh and electricity usage under 3,600 units/year."],
        "documents_required": ["Smart Ration Card", "Aadhaar Card", "Electricity Consumer Number", "Bank Passbook"],
        "apply_url": "https://kmut.tn.gov.in/",
        "status_url": "https://kmut.tn.gov.in/",
        "guidelines_pdf": "https://kmut.tn.gov.in/",
        "ministry_url": "https://tn.gov.in/"
    }
]

added2 = 0
for s in ROUND2_SCHEMES:
    if s["id"] not in existing_ids:
        schemes.append(s)
        existing_ids.add(s["id"])
        added2 += 1

print(f"[*] Round 2 Added: {added2} schemes. Grand Total: {len(schemes)}")

# Load deep data and update
deep_path = os.path.join(DATA_DIR, "schemes_deep_data.json")
with open(deep_path, "r", encoding="utf-8") as f:
    deep_data = json.load(f)

for s in schemes:
    sid = s["id"]
    if sid not in deep_data:
        deep_data[sid] = s

with open(os.path.join(DATA_DIR, "schemes_deep_data.json"), "w", encoding="utf-8") as f:
    json.dump(deep_data, f, indent=2, ensure_ascii=False)

with open(os.path.join(DATA_DIR, "schemes_master.json"), "w", encoding="utf-8") as f:
    json.dump(schemes, f, indent=2, ensure_ascii=False)

with open(os.path.join(DATA_DIR, "schemes.json"), "w", encoding="utf-8") as f:
    json.dump(schemes, f, indent=2, ensure_ascii=False)

# Update frontend/schemes_data.js
js_content = f"""/**
 * RozgarOne Official Sarkari Yojana & Government Schemes Database
 * Complete Central & State Government Welfare Directory (100+ Schemes)
 * Last Updated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
 */

window.ROZGAR_SCHEMES_DATA = {json.dumps(schemes, indent=4, ensure_ascii=False)};
"""
with open(os.path.join(FRONTEND_DIR, "schemes_data.js"), "w", encoding="utf-8") as f:
    f.write(js_content)
print(f"[OK] frontend/schemes_data.js updated with {len(schemes)} schemes!")

# Regenerate all dedicated HTML pages
import generate_schemes
total_pages = generate_schemes.generate_all_scheme_pages()
print(f"[SUCCESS] All {total_pages} individual scheme pages generated successfully in frontend/schemes/!")
