"""
Expands RozgarOne Government Schemes to 105+ verified Central & State Schemes.
Generates dedicated in-depth pages for each scheme with full details.
"""

import os
import json
import time

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# Load base 55 schemes
with open(os.path.join(DATA_DIR, "schemes.json"), "r", encoding="utf-8") as f:
    schemes = json.load(f)

existing_ids = {s["id"] for s in schemes}

ADDITIONAL_SCHEMES = [
    # --- State Schemes: Uttar Pradesh ---
    {
        "id": "up-kanya-sumangala-yojana",
        "title": "UP Mukhyamantri Kanya Sumangala Yojana",
        "hindi_title": "मुख्यमंत्री कन्या सुमंगला योजना (उत्तर प्रदेश)",
        "tagline": "Beti Ke Janm Se Graduation Tak 6 Kiston Me Kul ₹25,000 Ki Direct Sahayata",
        "category": "women",
        "ministry": "Women and Child Development Department, UP",
        "launch_year": "2019 (Enhanced to ₹25k from 2024)",
        "budget_allocation": "₹1,000 Crore",
        "badge": "₹25,000 in 6 Stages",
        "stipend": "₹25,000 Total Assistance in 6 Stages from Birth to College Admission",
        "overview": "UP mein beti ke janm, teekakaran, class 1, 6, 9 aur graduation mein admission par kul ₹25,000 ka anudan.",
        "key_benefits": [
            "Janm par ₹5,000 aur teekakaran par ₹2,000.",
            "Class 1, 6, 9 mein kul ₹11,000 schooling incentive.",
            "Graduation/Diploma mein admission par ₹7,000 ekmushth."
        ],
        "eligibility_criteria": ["UP resident with family income under ₹3 Lakh.", "Maximum two daughters per family."],
        "documents_required": ["Birth Certificate", "Parents Aadhaar Card", "UP Domicile", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://mksy.up.gov.in/",
        "status_url": "https://mksy.up.gov.in/",
        "guidelines_pdf": "https://mksy.up.gov.in/",
        "ministry_url": "https://mahilakalyan.up.nic.in/"
    },
    {
        "id": "up-shadi-anudan-yojana",
        "title": "UP Shadi Anudan Yojana (Daughter Marriage Grant)",
        "hindi_title": "यूपी शादी अनुदान योजना (पुत्री विवाह ₹51,000)",
        "tagline": "Garib Parivaron Ki Beti Ki Shaadi Hetu ₹51,000 Ki Direct Aarthik Sahayata",
        "category": "women",
        "ministry": "Social Welfare Department, Government of UP",
        "launch_year": "Continuous Active",
        "budget_allocation": "₹600+ Crore",
        "badge": "₹51,000 Cash Grant",
        "stipend": "₹51,000 Direct Bank Transfer for Daughter's Marriage",
        "overview": "BPL, SC, ST, OBC aur General garib parivaron ki beti ki shaadi ke kharch ke liye sarkar dwara ₹51,000 ka direct anudan.",
        "key_benefits": [
            "₹51,000 direct bank grant into applicant's account.",
            "Samuhik Vivah (mass wedding) mein gharelu samaan aur gifts alag se.",
            "Shaadi ke 90 din pehle ya 90 din baad tak aavedan suvidha."
        ],
        "eligibility_criteria": ["UP resident.", "Daughter age 18+ and groom age 21+.", "Rural family income under ₹46,080 / Urban under ₹56,460."],
        "documents_required": ["Daughter & Groom Age Proof", "Marriage Card / Certificate", "Income Certificate", "Aadhaar Card", "Bank Passbook"],
        "apply_url": "https://shadianudan.upsdc.gov.in/",
        "status_url": "https://shadianudan.upsdc.gov.in/",
        "guidelines_pdf": "https://shadianudan.upsdc.gov.in/",
        "ministry_url": "https://socialwelfareup.upsdc.gov.in/"
    },
    {
        "id": "up-pension-vridhavastha",
        "title": "UP Vridhavastha Pension Yojana (Old Age Pension)",
        "hindi_title": "उत्तर प्रदेश वृद्धावस्था पेंशन योजना (₹1,000 प्रतिमाह)",
        "tagline": "60 Varsh Ya Usse Adhik Aayu Ke Buzurgon Ko Har Mahine ₹1,000 Ki Monthly Pension",
        "category": "employment",
        "ministry": "Social Welfare Department, UP",
        "launch_year": "Continuous Active",
        "budget_allocation": "₹4,000+ Crore for 56 Lakh Seniors",
        "badge": "₹1,000 / Month",
        "stipend": "₹1,000 / Month (₹3,000 Quarterly Installment Directly to Bank)",
        "overview": "UP ke 60 saal se adhik aayu ke garib buzurgon ko aarthik sahayata hetu har mahine ₹1,000 (har 3 mahine par ₹3,000) pension.",
        "key_benefits": [
            "₹1,000 per month guaranteed lifelong pension.",
            "Aadhaar-seeded direct DBT payment directly into bank account.",
            "Ghar baithe SSPY portal se online application aur e-KYC."
        ],
        "eligibility_criteria": ["UP resident aged 60+ years.", "Rural annual income under ₹46,080 / Urban under ₹56,460.", "Not receiving any other pension."],
        "documents_required": ["Aadhaar Card", "Age Proof / Voter Card", "Income Certificate", "Bank Passbook", "Passport Photo"],
        "apply_url": "https://sspy-up.gov.in/",
        "status_url": "https://sspy-up.gov.in/",
        "guidelines_pdf": "https://sspy-up.gov.in/",
        "ministry_url": "https://socialwelfareup.upsdc.gov.in/"
    },
    {
        "id": "up-pension-divyangjan",
        "title": "UP Divyangjan Pension Yojana (Disability Pension)",
        "hindi_title": "उत्तर प्रदेश दिव्यांगजन पेंशन योजना (₹1,000 प्रतिमाह)",
        "tagline": "40% Ya Adhik Viklangta Wale Nagrikon Ko Ajeevan ₹1,000 Monthly Pension",
        "category": "employment",
        "ministry": "Divyangjan Empowerment Department, UP",
        "launch_year": "Continuous Active",
        "budget_allocation": "₹1,200 Crore",
        "badge": "₹1,000 / Month",
        "stipend": "₹1,000 / Month (₹3,000 Every 3 Months Directly to Bank Account)",
        "overview": "40% ya usse adhik kisi bhi prakar ki sharirik ya mansik viklangta wale UP ke nagrikon ko har mahine ₹1,000 pension.",
        "key_benefits": [
            "Guaranteed ₹1,000 monthly disability pension.",
            "Free motorized tricycles, hearing aids aur artificial limbs assistance.",
            "Zero application fee with online tracking on SSPY portal."
        ],
        "eligibility_criteria": ["UP resident with minimum 40% certified disability.", "Age 18+ and family annual income under ₹46,080 (rural) / ₹56,460 (urban)."],
        "documents_required": ["Disability Certificate (CMO issued / UDID Card)", "Aadhaar Card", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://sspy-up.gov.in/",
        "status_url": "https://sspy-up.gov.in/",
        "guidelines_pdf": "https://sspy-up.gov.in/",
        "ministry_url": "http://uphwo.gov.in/"
    },
    {
        "id": "up-pension-vidhwa-nirashrit",
        "title": "UP Nirashrit Mahila Pension (Widow Pension)",
        "hindi_title": "उत्तर प्रदेश निराश्रित महिला पेंशन योजना (विधवा पेंशन)",
        "tagline": "Pati Ki Maut Ke Baad Nirashrit Mahilaon Ko Ajeevan Har Mahine ₹1,000 Pension",
        "category": "women",
        "ministry": "Women and Child Development Department, UP",
        "launch_year": "Continuous Active",
        "budget_allocation": "₹3,000 Crore for 32 Lakh Widows",
        "badge": "₹1,000 / Month",
        "stipend": "₹1,000 / Month (₹3,000 Quarterly Installment via DBT)",
        "overview": "Pati ke nidhan ke baad aarthik sahare ke bina jeevan yaapan kar rahi mahilaon ko ajeevan ₹1,000 prati mahina pension.",
        "key_benefits": [
            "₹1,000 monthly lifelong support directly into bank account.",
            "Children education priority support under child welfare schemes.",
            "Online e-KYC and application directly on SSPY portal."
        ],
        "eligibility_criteria": ["Widowed woman resident of UP aged 18+.", "Family annual income under ₹2.00 Lakh."],
        "documents_required": ["Husband's Death Certificate", "Aadhaar Card", "Income Certificate", "Bank Passbook", "Passport Photo"],
        "apply_url": "https://sspy-up.gov.in/",
        "status_url": "https://sspy-up.gov.in/",
        "guidelines_pdf": "https://sspy-up.gov.in/",
        "ministry_url": "https://mahilakalyan.up.nic.in/"
    },
    {
        "id": "up-bc-sakhi-yojana",
        "title": "UP Banking Correspondent Sakhi (BC Sakhi)",
        "hindi_title": "यूपी बीसी सखी योजना (महिला बैंकिंग सखी)",
        "tagline": "Gramin Kshetron Me Doorstep Banking Hetu Mahilaon Ko 6 Mahine Tak ₹4,000/Month Stipend",
        "category": "employment",
        "ministry": "Department of Rural Development, Uttar Pradesh (UPSRLM)",
        "launch_year": "2020 (Continuous Active)",
        "budget_allocation": "₹430 Crore",
        "badge": "₹4,000/Mo + Commission",
        "stipend": "₹4,000 / Month Stipend for 6 Months + Lifetime Transaction Commission & Free Micro-ATM",
        "overview": "Gaon ke ghar-ghar jakar cash nikalne, jama karne aur pension transfer karne hetu mahilaon ko BC Sakhi banakar aatmanirbhar banana.",
        "key_benefits": [
            "Pehle 6 mahine tak ₹4,000 monthly fixed stipend.",
            "₹50,000 loan/grant for Micro-ATM and biometric device purchase.",
            "Har banking transaction par lifetime commission income."
        ],
        "eligibility_criteria": ["UP rural woman aged 18 to 50 years.", "Minimum 10th pass with basic smartphone and electronic device skills."],
        "documents_required": ["Aadhaar Card", "10th Marksheet", "Bank Passbook", "Resident Certificate", "Passport Photo"],
        "apply_url": "http://upsrlm.org/",
        "status_url": "http://upsrlm.org/",
        "guidelines_pdf": "http://upsrlm.org/",
        "ministry_url": "http://upsrlm.org/"
    },
    {
        "id": "up-gopalak-yojana",
        "title": "UP Mukhyamantri Gopalak Yojana (Dairy Loan)",
        "hindi_title": "मुख्यमंत्री गोपालक योजना (उत्तर प्रदेश डेयरी लोन)",
        "tagline": "10-12 Dudharu Pashuon Ki Dairy Shuru Karne Hetu ₹9 Lakh Tak Ka Sasta Loan Aur Subsidy",
        "category": "farmer",
        "ministry": "Animal Husbandry Department, Government of UP",
        "launch_year": "2020 (Continuous Active)",
        "budget_allocation": "State Dairy Mission",
        "badge": "Dairy Loan up to ₹9 Lakh",
        "stipend": "Up to ₹9,00,000 Bank Loan with ₹1,80,000 Government Subsidy (₹36,000/year for 5 years)",
        "overview": "Berozgar yuvaon aur pashupalako ko 10 se 12 dudharu gaay ya bhains ki dairy unit kholne ke liye ₹9 Lakh tak ka loan aur bhaari subsidy.",
        "key_benefits": [
            "Pehle 5 pashuon se shuruaat karke 10-12 pashu tak ka vistaar.",
            "Total ₹1.80 Lakh subsidy (₹36,000 har saal seedhe loan account mein).",
            "Nishulk veterinary doctor support aur teekakaran."
        ],
        "eligibility_criteria": ["UP resident aged 18+.", "Minimum 5 milk-producing cows/buffaloes to start; dairy farming land available."],
        "documents_required": ["Aadhaar Card", "Cattle Ownership Proof", "Land Document for Cattle Shed", "Bank Passbook", "Project DPR"],
        "apply_url": "http://animalhusb.upsdc.gov.in/",
        "status_url": "http://animalhusb.upsdc.gov.in/",
        "guidelines_pdf": "http://animalhusb.upsdc.gov.in/",
        "ministry_url": "http://animalhusb.upsdc.gov.in/"
    },

    # --- State Schemes: Bihar ---
    {
        "id": "bihar-kushal-yuva-program-kyp",
        "title": "Bihar Kushal Yuva Program (KYP Skill Training)",
        "hindi_title": "कुशल युवा कार्यक्रम (बिहार केवाईपी फ्री कंप्यूटर ट्रेनिंग)",
        "tagline": "10th/12th Pass Yuvaon Ko 240 Ghante Ki Muft Computer, IT Aur English Speaking Training",
        "category": "student",
        "ministry": "Bihar Skill Development Mission (BSDM), Govt of Bihar",
        "launch_year": "2016 (Continuous Active)",
        "budget_allocation": "Saat Nishchay Mission",
        "badge": "Free Computer Training",
        "stipend": "100% Free 3-Month IT & Soft Skills Training + Course Completion Certificate",
        "overview": "Bihar ke 15 se 28 varsh ke yuvaon ko computer gyan (BS-CIT), bhasha gyan (BS-CLS) aur vyavhar kushalata (BS-CSS) ki 3 mahine muft training.",
        "key_benefits": [
            "240 ghante ki world-class practical computer aur software training.",
            "MS Office, Internet, Cyber Security aur English communication skills.",
            "Govt certified certificate jo private aur govt jobs mein valuable hai."
        ],
        "eligibility_criteria": ["Bihar resident aged 15 to 28 years (relaxation for SC/ST/OBC).", "Minimum 10th or 12th pass."],
        "documents_required": ["Aadhaar Card", "10th/12th Marksheet", "Residence Certificate", "Bank Passbook"],
        "apply_url": "https://skillmissionbihar.org/",
        "status_url": "https://skillmissionbihar.org/",
        "guidelines_pdf": "https://skillmissionbihar.org/",
        "ministry_url": "https://skillmissionbihar.org/"
    },
    {
        "id": "bihar-vridhjan-pension-mvpy",
        "title": "Bihar Mukhyamantri Vridhjan Pension Yojana (MVPY)",
        "hindi_title": "मुख्यमंत्री वृद्धजन पेंशन योजना (बिहार)",
        "tagline": "60 Varsh Se Adhik Aayu Ke Sabhi Buzurgon Ko Ajeevan ₹400 Se ₹500 Ki Monthly Pension",
        "category": "employment",
        "ministry": "Social Welfare Department, Government of Bihar",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "₹1,800 Crore for 38 Lakh Seniors",
        "badge": "Universal Senior Pension",
        "stipend": "Age 60-79: ₹400 / Month | Age 80+: ₹500 / Month Direct DBT",
        "overview": "Bihar ke sabhi 60 saal se bade buzurgo ke liye universal pension yojana, jisme bina kisi BPL shart ke seedhe bank account mein pension aati hai.",
        "key_benefits": [
            "Universal coverage: BPL card ki koi zaroorat nahi, sirf umra 60+ honi chahiye.",
            "80 saal poore hone par pension badhakar ₹500 prati mahina.",
            "Aadhaar authentication se ghar baithe SSPMIS portal par status check."
        ],
        "eligibility_criteria": ["Bihar permanent resident aged 60+.", "Not receiving any central or state government retired pension."],
        "documents_required": ["Aadhaar Card", "Bank Passbook (DBT-active in Bihar)", "Voter ID / Age Proof", "Consent Form"],
        "apply_url": "https://www.sspmis.bihar.gov.in/",
        "status_url": "https://www.sspmis.bihar.gov.in/",
        "guidelines_pdf": "https://www.sspmis.bihar.gov.in/",
        "ministry_url": "https://state.bihar.gov.in/socialwelfare/"
    },
    {
        "id": "bihar-diesel-anudan-yojana",
        "title": "Bihar Diesel Anudan Yojana (Irrigation Subsidy)",
        "hindi_title": "बिहार डीजल अनुदान योजना (सिंचाई सब्सिडी)",
        "tagline": "Pani Ki Kami Hone Par Diesel Pump Se Sinchai Hetu ₹75/Litre Ki Direct Subsidy",
        "category": "farmer",
        "ministry": "Agriculture Department, Government of Bihar",
        "launch_year": "Annual Seasonal Scheme",
        "budget_allocation": "State Drought & Irrigation Fund",
        "badge": "₹75 / Litre Subsidy",
        "stipend": "₹75 per Litre Diesel Subsidy (₹750 per Acre per Irrigation, up to ₹2,250/Acre)",
        "overview": "Barish kam hone par khet mein diesel pump se sinchai karne wale kisano ko prati acre ₹750 prati sinchai (adhiktam 3 sinchai) ka cash anudan.",
        "key_benefits": [
            "₹75 prati litre diesel anudan seedhe kisan ke khate mein DBT dwara.",
            "Dhan, makka, dalhan, telhan aur sabji faslon ki bachat.",
            "Batai-dar (sharecropper) kisano ko bhi aavedan ka adhikar."
        ],
        "eligibility_criteria": ["Farmer residing in Bihar possessing agricultural land or sharecropper agreement."],
        "documents_required": ["Kisan Registration Number (DBT Bihar)", "Diesel Purchase Petrol Pump Receipt", "Land Khatauni / Khasra or Batai Form"],
        "apply_url": "https://dbtagriculture.bihar.gov.in/",
        "status_url": "https://dbtagriculture.bihar.gov.in/",
        "guidelines_pdf": "https://dbtagriculture.bihar.gov.in/",
        "ministry_url": "https://state.bihar.gov.in/krishi/"
    },
    {
        "id": "bihar-gram-parivahan-yojana",
        "title": "Bihar Mukhyamantri Gram Parivahan Yojana (MGPY)",
        "hindi_title": "मुख्यमंत्री ग्राम परिवहन योजना (बिहार 50% वाहन सब्सिडी)",
        "tagline": "Gaon Me Sawari Gadi (Auto/E-Rickshaw/4-Wheeler) Khareedne Par 50% (Max ₹1 Lakh) Subsidy",
        "category": "employment",
        "ministry": "Transport Department, Government of Bihar",
        "launch_year": "2018 (Continuous Active)",
        "budget_allocation": "State Transport Scheme",
        "badge": "50% Vehicle Subsidy",
        "stipend": "50% of Vehicle Cost (Maximum ₹1,00,000 Subsidy) for Commercial Passenger Vehicle",
        "overview": "Gaon ke berozgar yuvaon ko 4-seater se 10-seater tak commercial sawari gadi khareedkar rojgar shuru karne ke liye ₹1 Lakh tak ki subsidy.",
        "key_benefits": [
            "50% subsidy amount paid directly by transport department.",
            "Auto-rickshaw, E-rickshaw, Tata Magic ya commercial vehicle khareedne par labh.",
            "Panchayat star par berozgar SC/ST aur EBC yuvaon ko aatmanirbhar banana."
        ],
        "eligibility_criteria": ["Resident of Bihar living in rural panchayat.", "Belong to SC, ST, or EBC category.", "Age 21+ with valid driving license."],
        "documents_required": ["Aadhaar Card", "Commercial Driving License", "Caste Certificate", "Residence Certificate", "Bank Passbook"],
        "apply_url": "https://state.bihar.gov.in/transport/",
        "status_url": "https://state.bihar.gov.in/transport/",
        "guidelines_pdf": "https://state.bihar.gov.in/transport/",
        "ministry_url": "https://state.bihar.gov.in/transport/"
    },

    # --- State Schemes: Madhya Pradesh ---
    {
        "id": "mp-sambal-yojana-2",
        "title": "MP Sambal 2.0 Yojana (Jan Kalyan Sambal)",
        "hindi_title": "संबल 2.0 योजना (मध्य प्रदेश जनकल्याण संबल कार्ड)",
        "tagline": "Asangathit Shramikon Ko Maut Par ₹4 Lakh, Delivery Par ₹16,000 Aur Bijli Bill Mafi",
        "category": "employment",
        "ministry": "Labour Department, Government of Madhya Pradesh",
        "launch_year": "2018 (Sambal 2.0 Active 2026-2027)",
        "budget_allocation": "₹2,500 Crore",
        "badge": "Sambal Card Benefits",
        "stipend": "Accidental Death: ₹4,00,000 | Normal Death: ₹2,00,000 | Maternity: ₹16,000 | Antyeshti: ₹5,000",
        "overview": "MP ke asangathit kshetra ke lakho shramikon ke liye sabse lokpriya suraksha card jisme maut par bima, bachha hone par cash aur bijli chhoot milti hai.",
        "key_benefits": [
            "Hadse mein maut par ₹4 Lakh aur aam maut par ₹2 Lakh parivar ko.",
            "Prasuti Sahayata: Shramik mahila ko delivery par ₹16,000 direct bank mein.",
            "Bachhon ki college aur school fees ki poori sarkari mafi.",
            "Antyeshti (Antim Sanskar) sahayata: ₹5,000 turant cash."
        ],
        "eligibility_criteria": ["Resident of MP aged 18 to 60 years.", "Unorganised sector worker without EPFO/ESIC."],
        "documents_required": ["Samagra ID", "Aadhaar Card", "Bank Passbook", "Passport Photo"],
        "apply_url": "https://sambal.mp.gov.in/",
        "status_url": "https://sambal.mp.gov.in/",
        "guidelines_pdf": "https://sambal.mp.gov.in/",
        "ministry_url": "https://labour.mp.gov.in/"
    },
    {
        "id": "mp-free-scooty-yojana",
        "title": "MP Mukhyamantri Free Scooty Yojana (12th Toppers)",
        "hindi_title": "मुख्यमंत्री फ्री स्कूटी योजना (मध्य प्रदेश 12वीं टॉपर्स)",
        "tagline": "Higher Secondary 12th Board Toppers (Chhatra & Chhatraon) Ko Nishulk E-Scooty / Petrol Scooty",
        "category": "student",
        "ministry": "School Education Department, Government of MP",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹135 Crore Annually",
        "badge": "100% Free Scooty",
        "stipend": "100% Free Electric Scooty (or ₹90,000 Cash Deposit for Petrol/EV Scooty Purchase)",
        "overview": "MP Board 12th class mein har sarkari school ke topper ladke aur ladki ko college aane-jaane ke liye bilkul muft e-scooty pradan ki jaati hai.",
        "key_benefits": [
            "Top rankers ko TVS, Hero ya Ola EV scooty khareedne hetu seedhe ₹90,000-₹1,20,000 voucher.",
            "College aane-jaane ka conveyance aasan aur digital transport.",
            "Har government higher secondary school se 1 topper ladka aur 1 topper ladki ka selection."
        ],
        "eligibility_criteria": ["MP Government School 12th board topper.", "Top ranker in his/her school."],
        "documents_required": ["12th Board Marksheet", "Samagra ID", "Aadhaar Card", "School Verification Certificate", "Bank Passbook"],
        "apply_url": "https://educationportal.mp.gov.in/",
        "status_url": "https://educationportal.mp.gov.in/",
        "guidelines_pdf": "https://educationportal.mp.gov.in/",
        "ministry_url": "https://sedn.mp.gov.in/"
    },
    {
        "id": "mp-kanya-vivah-yojana",
        "title": "MP Mukhyamantri Kanya Vivah Yojana",
        "hindi_title": "मुख्यमंत्री कन्या विवाह योजना (मध्य प्रदेश ₹51,000)",
        "tagline": "Nirdhan Parivaron Ki Kanyaon Ki Shaadi Hetu ₹55,000 Ka Package (₹49,000 Direct Cheque)",
        "category": "women",
        "ministry": "Social Justice and Disabled Welfare, MP",
        "launch_year": "2006 (Enhanced to ₹55,000)",
        "budget_allocation": "State Budget Scheme",
        "badge": "₹55,000 Marriage Package",
        "stipend": "₹49,000 Direct Account Cheque to Bride + ₹6,000 Mass Wedding Organising Expense",
        "overview": "Nirdhan, zarooratmand aur vidhwa mahilaon ki betiyon ke samuhik vivah ke aayojan par sarkar dwara ₹49,000 cash sahayata rashi.",
        "key_benefits": [
            "₹49,000 direct bank transfer into bride's account.",
            "Samuhik vivah aayojan mein sabhi dharmo ke reeti-riwaj se aadar-sahit shaadi.",
            "Vidhwa, parityakta aur talaqshuda mahilaon ke punarvivah par bhi laagu."
        ],
        "eligibility_criteria": ["MP resident girl aged 18+ and groom aged 21+.", "Family living below poverty line or low income."],
        "documents_required": ["Samagra ID", "Aadhaar Card", "Age Proof Certificate", "BPL Card / Income Certificate", "Bank Passbook"],
        "apply_url": "https://socialjustice.mp.gov.in/",
        "status_url": "https://socialjustice.mp.gov.in/",
        "guidelines_pdf": "https://socialjustice.mp.gov.in/",
        "ministry_url": "https://socialjustice.mp.gov.in/"
    },

    # --- State Schemes: Rajasthan ---
    {
        "id": "rajasthan-chiranjeevi-ayushman",
        "title": "Mukhyamantri Ayushman Arogya Yojana (Chiranjeevi Rajasthan)",
        "hindi_title": "मुख्यमंत्री आयुष्मान आरोग्य योजना (राजस्थान ₹25 लाख तक फ्री इलाज)",
        "tagline": "Rajasthan Ke Sabhi Parivaron Ko Saalana ₹25 Lakh Tak Ka Nishulk Cashless Hospital Bima",
        "category": "health",
        "ministry": "Medical, Health and Family Welfare Department, Rajasthan",
        "launch_year": "2021 (Expanded & Active 2026-2027)",
        "budget_allocation": "₹3,000+ Crore",
        "badge": "₹25 Lakh Cashless Cover",
        "stipend": "Up to ₹25,00,000 Annual Cashless Treatment per Family in Govt & Private Hospitals",
        "overview": "Desh ka sabse bada rajya-stariya swasthya bima jisme Rajasthan ke sabhi Jan Aadhaar card dhari parivaron ko ₹25 Lakh tak ka free ilaj milta hai.",
        "key_benefits": [
            "₹25 Lakh tak ka cashless ilaj desh aur state ke top hospitals mein.",
            "Organ transplant, cancer chemo, heart bypass sabhi gambheer bimariyan shamil.",
            "Jan Aadhaar card dikhakar seedha admission bina ₹1 jama kiye."
        ],
        "eligibility_criteria": ["Resident of Rajasthan possessing valid Jan Aadhaar Card.", "NFSA, small farmers, contractual workers 100% free; others pay ₹850/year."],
        "documents_required": ["Jan Aadhaar Card", "Aadhaar Card", "Active Mobile Number"],
        "apply_url": "https://health.rajasthan.gov.in/",
        "status_url": "https://health.rajasthan.gov.in/",
        "guidelines_pdf": "https://health.rajasthan.gov.in/",
        "ministry_url": "https://health.rajasthan.gov.in/"
    },
    {
        "id": "rajasthan-palanhar-yojana",
        "title": "Rajasthan Palanhar Yojana (Orphan Child Care)",
        "hindi_title": "पालनहार योजना (राजस्थान ₹1,500 - ₹2,500 प्रतिमाह)",
        "tagline": "Anath Aur Asahay Bachhon Ke Palan-Poshan Hetu Har Mahine ₹1,500 Se ₹2,500 Ki Monthly Pension",
        "category": "women",
        "ministry": "Social Justice and Empowerment Department, Rajasthan",
        "launch_year": "2005 (Continuous Active)",
        "budget_allocation": "₹800 Crore",
        "badge": "₹1,500 - ₹2,500 / Month",
        "stipend": "Age 0-6: ₹1,500 / Month | Age 6-18: ₹2,500 / Month + ₹2,000 Annual Clothing Allowance",
        "overview": "Anath, vidhwa mata ke bachhon aur divyang mata-pita ke bachhon ko anathalay na bhejkar parivar mein hi palne hetu financial sahayata.",
        "key_benefits": [
            "6 saal tak ke bachhon ko ₹1,500 aur school jane wale bachhon ko ₹2,500 mahina.",
            "Kapde, joote aur stationary ke liye har saal ₹2,000 extra ekmushth.",
            "Bachhe ki padhai aur poshan bina kisi aarthik sankat ke jaari rehti hai."
        ],
        "eligibility_criteria": ["Orphan children, children of widowed mothers, or parents with HIV/Leprosy/Life imprisonment in Rajasthan."],
        "documents_required": ["Jan Aadhaar Card", "Death Certificate of Parents (for orphans)", "School Bonafide Certificate", "Palanhar Aadhaar & Bank Passbook"],
        "apply_url": "https://ssp.rajasthan.gov.in/",
        "status_url": "https://ssp.rajasthan.gov.in/",
        "guidelines_pdf": "https://sje.rajasthan.gov.in/",
        "ministry_url": "https://sje.rajasthan.gov.in/"
    },
    {
        "id": "rajasthan-kali-bai-scooty",
        "title": "Kali Bai Bheel Medhavi Chhatra Scooty Yojana (Rajasthan)",
        "hindi_title": "कालीबाई भील मेधावी छात्रा स्कूटी योजना (राजस्थान)",
        "tagline": "12th Board Me Uttam Ank Pane Wali Kanyaon Ko Free Petrol / Electric Scooty",
        "category": "student",
        "ministry": "Higher Education Department, Government of Rajasthan",
        "launch_year": "Continuous Active",
        "budget_allocation": "State Budget Scheme",
        "badge": "Free Scooty + Insurance",
        "stipend": "100% Free Brand-New Scooty + Helmet + 5-Year Comprehensive Insurance + 2-Litre Petrol",
        "overview": "Rajasthan ki SC, ST, OBC, General, EWS aur Alpasankhyak varg ki mehavi chhatraon ko college education protsahit karne hetu nishulk scooty.",
        "key_benefits": [
            "Brand-new brand scooty registration, 5 saal ka bima aur helmet free.",
            "School se college tak aane-jaane ki aazadi.",
            "Adhiktam ank lane wali 20,000+ chhatraon ko har saal vitran."
        ],
        "eligibility_criteria": ["Rajasthan domicile girl student.", "Passed 12th from RBSE with 65% or CBSE with 75%.", "Currently enrolled in regular degree college."],
        "documents_required": ["Jan Aadhaar Card", "12th Marksheet", "College Admission Fee Receipt", "Caste Certificate", "Income Certificate"],
        "apply_url": "https://hte.rajasthan.gov.in/",
        "status_url": "https://hte.rajasthan.gov.in/",
        "guidelines_pdf": "https://hte.rajasthan.gov.in/",
        "ministry_url": "https://hte.rajasthan.gov.in/"
    },

    # --- State Schemes: Maharashtra ---
    {
        "id": "maharashtra-yuva-karya-prashikshan",
        "title": "Mukhyamantri Yuva Karya Prashikshan Yojana (Maharashtra)",
        "hindi_title": "मुख्यमंत्री युवा कार्य प्रशिक्षण योजना (महाराष्ट्र ₹6k-₹10k स्टाइपेंड)",
        "tagline": "12th, ITI, Diploma Aur Graduate Yuvaon Ko 6 Mahine Ka Internship Stipend",
        "category": "employment",
        "ministry": "Skills, Employment, Entrepreneurship & Innovation, Maharashtra",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "₹5,500 Crore for 10 Lakh Youth",
        "badge": "₹6,000 - ₹10,000 / Month",
        "stipend": "12th Pass: ₹6,000/mo | ITI/Diploma: ₹8,000/mo | Graduate/PG: ₹10,000/mo Direct DBT",
        "overview": "Maharashtra ke berozgar yuvaon ko niji aur sarkari pratisthanon mein 6 mahine tak on-the-job internship aur direct monthly stipend.",
        "key_benefits": [
            "Direct government funded monthly stipend directly into Aadhaar bank account.",
            "6 mahine ka certified industrial work experience certificate.",
            "Private sector companies mein permanent job placement preference."
        ],
        "eligibility_criteria": ["Maharashtra resident aged 18 to 35 years.", "Minimum 12th pass, ITI, Diploma or Graduate."],
        "documents_required": ["Aadhaar Card", "Educational Certificates", "Maharashtra Domicile", "Bank Passbook"],
        "apply_url": "https://rojgar.mahaswayam.gov.in/",
        "status_url": "https://rojgar.mahaswayam.gov.in/",
        "guidelines_pdf": "https://mahaswayam.gov.in/",
        "ministry_url": "https://mahaswayam.gov.in/"
    },
    {
        "id": "maharashtra-sanjay-gandhi-niradhar",
        "title": "Sanjay Gandhi Niradhar Anudan Yojana (Maharashtra)",
        "hindi_title": "संजय गांधी निराधार अनुदान योजना (महाराष्ट्र ₹1,500 प्रतिमाह)",
        "tagline": "Vridh, Divyang, Vidhwa Aur Gambheer Rogiyon Ko Har Mahine ₹1,500 Ki Monthly Pension",
        "category": "employment",
        "ministry": "Social Justice and Special Assistance, Maharashtra",
        "launch_year": "Continuous Active",
        "budget_allocation": "₹4,200 Crore",
        "badge": "₹1,500 / Month",
        "stipend": "₹1,500 Every Month (₹18,000 / Year) Deposited Directly into Beneficiary Bank Account",
        "overview": "Bina sahare ke jeevan yaapan karne wale vridh, divyang, vidhwa aur cancer/TB rogiyon ko har mahine ₹1,500 anudan rashi.",
        "key_benefits": [
            "Fixed ₹1,500 monthly financial pension.",
            "Parivar mein 2 ya adhik aashrit hone par ₹2,400 prati mahina.",
            "Tehsil level par Sanction committee dwara direct approval."
        ],
        "eligibility_criteria": ["Maharashtra resident for 15+ years.", "Age 65+ (or disabled/widowed of any adult age).", "Family annual income under ₹50,000."],
        "documents_required": ["Aadhaar Card", "Age Proof", "Disability / Medical Certificate (if applicable)", "Income Certificate", "Bank Passbook"],
        "apply_url": "https://aaplesarkar.mahaonline.gov.in/",
        "status_url": "https://aaplesarkar.mahaonline.gov.in/",
        "guidelines_pdf": "https://sjsa.maharashtra.gov.in/",
        "ministry_url": "https://sjsa.maharashtra.gov.in/"
    },

    # --- State Schemes: Haryana ---
    {
        "id": "haryana-chirayu-ayushman",
        "title": "Chirayu Haryana Yojana (Extended Ayushman Card)",
        "hindi_title": "चिरायु हरियाणा योजना (₹5 लाख तक मुफ्त इलाज)",
        "tagline": "Haryana Ke ₹3 Lakh Tak Aay Wale Sabhi Parivaron Ko Saalana ₹5 Lakh Ka Free Cashless Ilaaj",
        "category": "health",
        "ministry": "Health Department, Government of Haryana",
        "launch_year": "2022 (Extended 2024-2026)",
        "budget_allocation": "State Health Budget",
        "badge": "₹5 Lakh Free Treatment",
        "stipend": "₹5,00,000 Cashless Health Treatment Coverage in Govt & Private Empanelled Hospitals",
        "overview": "Parivar Pehchan Patra (PPP) ke aadhar par ₹1.80L se ₹3.00L aay wale madhyam parivaron ko bhi Ayushman Chirayu Card pradan karne ki yojana.",
        "key_benefits": [
            "Desh aur Haryana ke top empanelled private hospitals mein cashless treatment.",
            "Family size ki koi limit nahi, sabhi sadasyon ko cover.",
            "PPP Parivar Pehchan Patra se automatic auto-generation."
        ],
        "eligibility_criteria": ["Haryana resident with verified Parivar Pehchan Patra (PPP).", "Family annual income verified up to ₹3.00 Lakh."],
        "documents_required": ["Parivar Pehchan Patra (PPP)", "Aadhaar Card"],
        "apply_url": "https://chirayuayushmanharyana.in/",
        "status_url": "https://chirayuayushmanharyana.in/",
        "guidelines_pdf": "https://haryanahealth.gov.in/",
        "ministry_url": "https://haryanahealth.gov.in/"
    },
    {
        "id": "haryana-saksham-yuva-scheme",
        "title": "Haryana Saksham Yuva Scheme (Berozgari Bhatta)",
        "hindi_title": "सक्षम युवा योजना (हरियाणा ₹9,000 मानदेय + बेरोजगारी भत्ता)",
        "tagline": "Graduate Aur Post-Graduate Yuvaon Ko Har Mahine ₹9,000 Tak Ka Bhatta Aur 100 Ghante Ka Kaam",
        "category": "employment",
        "ministry": "Employment Department, Haryana",
        "launch_year": "2016 (Continuous Active)",
        "budget_allocation": "State Budget Scheme",
        "badge": "Up to ₹9,000 / Month",
        "stipend": "Post-Graduate: ₹3,000 Allowance + ₹6,000 Honorarium (₹9,000/mo) | Graduate: ₹7,500/mo | 12th: ₹6,900/mo",
        "overview": "Haryana ke padhe-likhe berozgar yuvaon ko har mahine 100 ghante ka sarkari vibhagon mein kaam aur sammanjanak bhatta/stipend.",
        "key_benefits": [
            "PG ko ₹9,000; Graduate ko ₹7,500; 12th pass ko ₹6,900 prati mahina.",
            "Government offices mein 100 hours monthly honorary work experience.",
            "Max 3 saal tak aarthik sahayata jab tak permanent naukri na mile."
        ],
        "eligibility_criteria": ["Haryana resident aged 21 to 35 years.", "Passed 12th/Graduation/PG from recognized board/university in Haryana."],
        "documents_required": ["Parivar Pehchan Patra (PPP)", "Aadhaar Card", "Educational Marksheets", "Employment Registration ID", "Bank Passbook"],
        "apply_url": "https://hrex.gov.in/",
        "status_url": "https://hrex.gov.in/",
        "guidelines_pdf": "https://hrex.gov.in/",
        "ministry_url": "https://hrex.gov.in/"
    },

    # --- State Schemes: Karnataka, Delhi, Tamil Nadu, Andhra Pradesh ---
    {
        "id": "karnataka-gruha-lakshmi",
        "title": "Karnataka Gruha Lakshmi Scheme",
        "hindi_title": "गृह लक्ष्मी योजना (कर्नाटक ₹2,000 प्रतिमाह)",
        "tagline": "Parivar Ki Mahila Mukhiya Ko Har Mahine ₹2,000 Ki Direct DBT Financial Aid",
        "category": "women",
        "ministry": "Women and Child Development Department, Karnataka",
        "launch_year": "2023 (Continuous Active)",
        "budget_allocation": "₹32,000 Crore Annual",
        "badge": "₹2,000 / Month",
        "stipend": "₹2,000 Every Month (₹24,000 / Year) Directly into Female Head's Bank Account",
        "overview": "Karnataka ke 1.18 crore parivaron ki mahila mukhiya ko aarthik sahayata hetu har mahine ₹2,000 direct transfer.",
        "key_benefits": [
            "₹2,000 per month guaranteed cash support.",
            "Antyodaya, BPL aur APL ration cards ke aadhar par aasan aavedan.",
            "Seva Sindhu aur Karnataka One portal par free enrollment."
        ],
        "eligibility_criteria": ["Resident woman of Karnataka listed as family head in Ration Card.", "Not an income tax or GST payer."],
        "documents_required": ["Ration Card (BPL/APL/AAY)", "Aadhaar Card of Woman & Husband", "Bank Passbook"],
        "apply_url": "https://sevasindhu.karnataka.gov.in/",
        "status_url": "https://sevasindhu.karnataka.gov.in/",
        "guidelines_pdf": "https://sevasindhu.karnataka.gov.in/",
        "ministry_url": "https://dwcd.karnataka.gov.in/"
    },
    {
        "id": "karnataka-yuva-nidhi",
        "title": "Karnataka Yuva Nidhi Scheme (Unemployment Allowance)",
        "hindi_title": "युवा निधि योजना (कर्नाटक ₹3,000 प्रतिमाह बेरोजगारी भत्ता)",
        "tagline": "Berozgar Graduate Ko ₹3,000 Aur Diploma Pass Yuvaon Ko ₹1,500 Har Mahine",
        "category": "employment",
        "ministry": "Department of Skill Development, Entrepreneurship and Livelihood, Karnataka",
        "launch_year": "2024 (Continuous Active)",
        "budget_allocation": "State Budget Guarantee",
        "badge": "₹1,500 - ₹3,000 / Month",
        "stipend": "Graduates: ₹3,000 / Month | Diploma Holders: ₹1,500 / Month (For up to 2 Years)",
        "overview": "Karnataka ke un yuvaon ko berozgari bhatta jinhone graduation ya diploma paas kiya hai aur 6 mahine se naukri nahi mili.",
        "key_benefits": [
            "₹3,000 monthly for graduates; ₹1,500 monthly for diploma holders.",
            "2 saal tak ya naukri milne tak regular financial support.",
            "Free skill training courses to enhance employability."
        ],
        "eligibility_criteria": ["Karnataka domicile youth graduated/diploma passed.", "Unemployed for at least 180 days post-passing."],
        "documents_required": ["Aadhaar Card", "Degree/Diploma Passing Certificate", "Karnataka Domicile Proof", "Aadhaar-seeded Bank Passbook"],
        "apply_url": "https://sevasindhugs.karnataka.gov.in/",
        "status_url": "https://sevasindhugs.karnataka.gov.in/",
        "guidelines_pdf": "https://sevasindhugs.karnataka.gov.in/",
        "ministry_url": "https://skill.karnataka.gov.in/"
    },
    {
        "id": "tamilnadu-pudhumai-penn",
        "title": "Tamil Nadu Pudhumai Penn Scheme (Moovalur Ramamirtham)",
        "hindi_title": "पुधुमई पेन योजना (तमिलनाडु कॉलेज छात्राओं को ₹1,000 प्रतिमाह)",
        "tagline": "Sarkari School Se Padhkar College Jane Wali Betiyon Ko Har Mahine ₹1,000",
        "category": "student",
        "ministry": "Social Welfare and Women Empowerment, Tamil Nadu",
        "launch_year": "2022 (Continuous Active)",
        "budget_allocation": "₹1,000 Crore",
        "badge": "₹1,000 / Month",
        "stipend": "₹1,000 Every Month Directly into Girl Student's Bank Account Until Degree/Diploma Completion",
        "overview": "Tamil Nadu ke sarkari schoolon (Class 6-12) se padhne ke baad ITI, Polytechnic ya Degree college mein padhne wali ladkiyon ko ₹1,000 mahina.",
        "key_benefits": [
            "Monthly ₹1,000 cash allowance during entire 3-4 years college duration.",
            "College dropout rates ko zero karne mein kraantikari safalta.",
            "Higher education mein female enrolment ratio mein bhatreen vridhi."
        ],
        "eligibility_criteria": ["Girl student resident of Tamil Nadu.", "Studied Classes 6th to 12th in Tamil Nadu Government schools."],
        "documents_required": ["Aadhaar Card", "School Bonafide (Class 6-12)", "College ID Card & Fee Receipt", "Bank Passbook"],
        "apply_url": "https://www.penkalvi.tn.gov.in/",
        "status_url": "https://www.penkalvi.tn.gov.in/",
        "guidelines_pdf": "https://www.penkalvi.tn.gov.in/",
        "ministry_url": "https://sw.tn.gov.in/"
    },

    # --- National Central Social Security & Youth Schemes ---
    {
        "id": "stand-up-india-scheme",
        "title": "Stand-Up India Scheme (SC/ST & Women Entrepreneurs)",
        "hindi_title": "स्टैंड-अप इंडिया योजना (₹10 लाख से ₹1 करोड़ बैंक लोन)",
        "tagline": "Mahilaon Aur SC/ST Udhyamiyon Ko GreenField Business Hetu ₹10 Lakh Se ₹1 Crore Tak Ka Loan",
        "category": "employment",
        "ministry": "Ministry of Finance & SIDBI",
        "launch_year": "2016 (Extended to 2026-2027)",
        "budget_allocation": "Priority Sector Mission",
        "badge": "Loan: ₹10L - ₹1 Crore",
        "stipend": "Composite Bank Loan between ₹10,00,000 and ₹1,00,00,000 at Subsidized Interest Rates",
        "overview": "Desh ki har commercial bank branch se kam se kam ek SC/ST aur ek mahila udyami ko naya greenfield business lagane hetu loan.",
        "key_benefits": [
            "Composite loan (Term Loan + Working Capital) up to ₹1 Crore.",
            "Credit Guarantee Fund Scheme for Stand-Up India (CGSSI) backup.",
            "Repayable in 7 years with maximum 18 months moratorium period."
        ],
        "eligibility_criteria": ["SC/ST and/or Woman entrepreneur aged 18+.", "Greenfield project in manufacturing, services, or trading sector."],
        "documents_required": ["Aadhaar & PAN Card", "Caste Certificate (for SC/ST)", "Project Proposal & DPR", "Bank Passbook"],
        "apply_url": "https://www.standupmitra.in/",
        "status_url": "https://www.standupmitra.in/",
        "guidelines_pdf": "https://www.standupmitra.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },
    {
        "id": "pm-shram-yogi-maandhan",
        "title": "Pradhan Mantri Shram Yogi Maandhan (PM-SYM)",
        "hindi_title": "प्रधानमंत्री श्रम योगी मानधन योजना (₹3,000 मासिक पेंशन)",
        "tagline": "Asangathit Shramikon Ko 60 Saal Ki Umra Ke Baad Har Mahine ₹3,000 Ki Guaranteed Pension",
        "category": "employment",
        "ministry": "Ministry of Labour and Employment & LIC",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "Statutory Pension Fund",
        "badge": "₹3,000 / Month Pension",
        "stipend": "Guaranteed Monthly Pension of ₹3,00,000 with 50% Matching Contribution from Central Govt",
        "overview": "Driver, thele wale, kheti mazdoor ko 18 se 40 saal ki umra mein ₹55 se ₹200 jama karne par 60 saal baad har mahine ₹3,000 guaranteed pension.",
        "key_benefits": [
            "Equal 50% contribution: Jitna shramik jama karega, utna hi central government jama karegi.",
            "Life Insurance Corporation (LIC) dwara guaranteed monthly payout.",
            "Spouse family pension benefit up to 50% upon subscriber's demise."
        ],
        "eligibility_criteria": ["Unorganised worker aged 18 to 40 years.", "Monthly income ₹15,000 or below.", "Not an income tax payer and not covered under EPFO/ESIC/NPS."],
        "documents_required": ["Aadhaar Card", "Savings Bank Account / Jan Dhan Account Passbook"],
        "apply_url": "https://maandhan.in/",
        "status_url": "https://maandhan.in/",
        "guidelines_pdf": "https://maandhan.in/",
        "ministry_url": "https://labour.gov.in/"
    },
    {
        "id": "pm-kisan-maandhan-yojana",
        "title": "PM Kisan Maandhan Yojana (Farmers Old Age Pension)",
        "hindi_title": "पीएम किसान मानधन योजना (किसानों को ₹3,000 पेंशन)",
        "tagline": "Chote Aur Seemant Kisano Ko 60 Varsh Ki Umra Ke Baad Har Mahine ₹3,000 Ki Fixed Pension",
        "category": "farmer",
        "ministry": "Ministry of Agriculture and Farmers Welfare & LIC",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "Central Government Social Security",
        "badge": "₹3,000 Farmer Pension",
        "stipend": "Guaranteed Pension of ₹3,000 / Month Directly into Farmer's Account for Life",
        "overview": "Chote aur seemant kisano ko budhape mein aarthik aazadi dene ke liye ₹3,000 mahina pension yojana jisme aavedan PM-Kisan se seedha link hota hai.",
        "key_benefits": [
            "PM Kisan Samman Nidhi ke ₹2,000 kist se automatic contribution katne ki suvidha.",
            "50% matching contribution paid by Central Government.",
            "Kisan ki maut par patni ko 50% family pension."
        ],
        "eligibility_criteria": ["Small and marginal farmer owning up to 2 hectares cultivable land.", "Age 18 to 40 years."],
        "documents_required": ["Aadhaar Card", "Khatauni of Agricultural Land", "Savings Bank Account"],
        "apply_url": "https://maandhan.in/",
        "status_url": "https://maandhan.in/",
        "guidelines_pdf": "https://maandhan.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },
    {
        "id": "pm-edrive-scheme",
        "title": "PM E-DRIVE Scheme (Electric Vehicle Subsidy)",
        "hindi_title": "पीएम ई-ड्राइव योजना (इलेक्ट्रिक वाहन सब्सिडी)",
        "tagline": "Electric Two-Wheeler, Three-Wheeler Aur E-Buses Khareedne Par Bhaari Central Subsidy",
        "category": "energy",
        "ministry": "Ministry of Heavy Industries (MHI)",
        "launch_year": "2024 (Replaced FAME-II, Active 2024-2026)",
        "budget_allocation": "₹10,900 Crore",
        "badge": "EV Purchase Subsidy",
        "stipend": "Up to ₹10,000 Subsidy on Electric 2-Wheelers & up to ₹50,000 on Electric 3-Wheelers",
        "overview": "Pradushan kam karne aur saste electric vehicle ko badhava dene ke liye naye electric scooter/bike khareedne par on-the-spot price discount.",
        "key_benefits": [
            "Electric scooter khareedte samay showroom bill par hi direct cash discount.",
            "Aadhaar-authenticated EV voucher via mobile app.",
            "Nationwide public charging stations network installation."
        ],
        "eligibility_criteria": ["Indian citizen purchasing approved electric 2-wheeler or 3-wheeler."],
        "documents_required": ["Aadhaar Card", "Mobile Number for Aadhaar OTP verification at dealership"],
        "apply_url": "https://heavyindustries.gov.in/",
        "status_url": "https://heavyindustries.gov.in/",
        "guidelines_pdf": "https://heavyindustries.gov.in/",
        "ministry_url": "https://heavyindustries.gov.in/"
    },
    {
        "id": "national-apprenticeship-naps",
        "title": "National Apprenticeship Promotion Scheme (NAPS-2)",
        "hindi_title": "राष्ट्रीय शिक्षुता संवर्धन योजना (NAPS अप्रेंटिसशिप)",
        "tagline": "Companiyon Me Paid Apprenticeship Aur Sarkar Dwara Har Mahine ₹1,500 Direct Stipend Subsidy",
        "category": "student",
        "ministry": "Ministry of Skill Development and Entrepreneurship (MSDE)",
        "launch_year": "2016 (NAPS-2 Active 2026-2027)",
        "budget_allocation": "₹3,000 Crore",
        "badge": "Paid Apprenticeship",
        "stipend": "25% of Prescribed Stipend (Up to ₹1,500/Month) Paid Directly by Central Govt via DBT",
        "overview": "ITI, Diploma, Graduate aur 10th/12th pass yuvaon ko desh ke top udyogon mein training aur monthly ₹8,000 se ₹15,000 tak paid stipend dilwane ki yojana.",
        "key_benefits": [
            "Central Govt pays ₹1,500/month directly into apprentice's bank account.",
            "Company pays the remaining stipend (₹7,000 to ₹12,000).",
            "National Apprenticeship Certificate (NAC) valid across all government & private jobs."
        ],
        "eligibility_criteria": ["Indian citizen aged 14+ years (18+ for hazardous industries).", "Passed 5th, 8th, 10th, 12th, ITI, Diploma or Degree."],
        "documents_required": ["Aadhaar Card", "Educational Marksheet", "Bank Passbook (DBT-active)", "Passport Photo"],
        "apply_url": "https://www.apprenticeshipindia.gov.in/",
        "status_url": "https://www.apprenticeshipindia.gov.in/",
        "guidelines_pdf": "https://www.apprenticeshipindia.gov.in/",
        "ministry_url": "https://www.msde.gov.in/"
    },
    {
        "id": "national-career-service-ncs",
        "title": "National Career Service Portal (NCS Govt Jobs & Free CV)",
        "hindi_title": "राष्ट्रीय करियर सेवा पोर्टल (NCS सरकारी एवं प्राइवेट जॉब्स)",
        "tagline": "Desh Bhar Ki 10 Lakh Se Adhik Verified Sarkari Aur Private Jobs, Free Job Fairs Aur Career Counseling",
        "category": "employment",
        "ministry": "Ministry of Labour and Employment",
        "launch_year": "Continuous Active 2026-2027",
        "budget_allocation": "Mission Mode Project",
        "badge": "10 Lakh+ Active Jobs",
        "stipend": "100% Free Job Search, Online Free Resume Builder, Rozgar Mela & Career Counseling",
        "overview": "Bharat Sarkar ka sabse bada official online employment portal jahan 10th, 12th, ITI, Diploma aur Graduates ke liye 10 lakh+ jobs verified uplabdh hain.",
        "key_benefits": [
            "Free digital job matching across central/state government and top private employers.",
            "Free DigiLocker resume generation and soft-skill courses by Microsoft & TCS.",
            "Model Career Centers par free personalized career counseling."
        ],
        "eligibility_criteria": ["Open to all Indian job seekers aged 14+ years."],
        "documents_required": ["Aadhaar Card / PAN Card", "Educational Qualifications Proof"],
        "apply_url": "https://www.ncs.gov.in/",
        "status_url": "https://www.ncs.gov.in/",
        "guidelines_pdf": "https://www.ncs.gov.in/",
        "ministry_url": "https://labour.gov.in/"
    }
]

added_count = 0
for s in ADDITIONAL_SCHEMES:
    if s["id"] not in existing_ids:
        schemes.append(s)
        existing_ids.add(s["id"])
        added_count += 1

print(f"[*] Added {added_count} new state/central schemes. Total catalog size: {len(schemes)}")

# Load deep data and update
deep_path = os.path.join(DATA_DIR, "schemes_deep_data.json")
with open(deep_path, "r", encoding="utf-8") as f:
    deep_data = json.load(f)

for s in schemes:
    sid = s["id"]
    if sid not in deep_data:
        deep_data[sid] = s

# Write updated JSONs
with open(os.path.join(DATA_DIR, "schemes_deep_data.json"), "w", encoding="utf-8") as f:
    json.dump(deep_data, f, indent=2, ensure_ascii=False)

with open(os.path.join(DATA_DIR, "schemes_master.json"), "w", encoding="utf-8") as f:
    json.dump(schemes, f, indent=2, ensure_ascii=False)

with open(os.path.join(DATA_DIR, "schemes.json"), "w", encoding="utf-8") as f:
    json.dump(schemes, f, indent=2, ensure_ascii=False)

# Update frontend/schemes_data.js
js_content = f"""/**
 * RozgarOne Official Sarkari Yojana & Government Schemes Database
 * Complete Central & State Government Welfare Directory
 * Last Updated: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
 */

window.ROZGAR_SCHEMES_DATA = {json.dumps(schemes, indent=4, ensure_ascii=False)};
"""
with open(os.path.join(FRONTEND_DIR, "schemes_data.js"), "w", encoding="utf-8") as f:
    f.write(js_content)
print(f"[OK] Updated frontend/schemes_data.js with {len(schemes)} schemes!")

# Now regenerate all individual HTML pages
import generate_schemes
total_pages = generate_schemes.generate_all_scheme_pages()
print(f"[SUCCESS] All {total_pages} individual scheme pages generated successfully!")
