"""
Builds comprehensive deep details dataset for RozgarOne Government Schemes.
Contains full eligibility, financial amounts, documents, application steps, status checks, FAQs, and helplines.
"""

import json
import os

DEEP_SCHEMES = {
    "pm-internship-scheme": {
        "id": "pm-internship-scheme",
        "full_title": "Prime Minister's Internship Scheme 2026-2027 (PMIS)",
        "hindi_title": "प्रधानमंत्री इंटर्नशिप योजना 2026-2027",
        "tagline": "India's Top 500 Companies me 12 Mahine ki Paid Internship aur Monthly ₹5,000 Stipend",
        "ministry": "Ministry of Corporate Affairs (MCA), Government of India",
        "launch_year": "2024 (Active for 2026-2027)",
        "budget_allocation": "₹800 Crore for 1.25 Lakh Youth Internships",
        "category": "student",
        "badge": "Top 500 Companies",
        "stipend": "₹5,000 / Month + ₹6,000 One-Time Incidentals Grant",
        "overview": "PM Internship Scheme Bharat Sarkar ki ek aitihasik yojana hai jiske antargat desh ke 21 se 24 varsh ke yuvaon ko desh ki top 500 niji companiyon (jaise Reliance Industries, Tata Consultancy Services, Mahindra, HDFC Bank, Larsen & Toubro, Maruti Suzuki, ITC aadi) mein 12 mahine tak practical industrial training aur real-world work experience pradan kiya jata hai. Is yojana ka mukhya uddeshya yuvaon ki employability badhana aur unhein corporate career ke liye tayar karna hai.",
        "key_benefits": [
            "₹5,000 Monthly Direct Stipend: ₹4,500 Central Government DBT dwara aur ₹500 Company CSR fund dwara seedhe bank khate mein.",
            "₹6,000 One-Time Grant: Joining ke samay aakasmik kharchon (travel, books, formal dress) ke liye ekmushth sahayata rashi.",
            "12 Months Corporate Experience: India ki top fortune companies ke corporate office aur manufacturing plants mein live projects par kaam karne ka avasar.",
            "Official Certificate of Completion: 1 saal ki training safalta-poorvak poori karne par MCA aur participating company dwara verified certificate.",
            "PM Jeevan Jyoti Bima & Suraksha Bima Cover: Interns ko government dwara complimentary life aur accidental insurance coverage."
        ],
        "eligibility_criteria": [
            "Age Limit: Aavedak ki aayu 21 varsh se 24 varsh ke beech honi chahiye (aavedan ki antim tithi ke anusar).",
            "Educational Qualification: Candidate 10th pass, 12th pass, ITI holder, Polytechnic Diploma holder, ya regular/distance Graduate (BA, B.Sc, B.Com, BBA, BCA, B.Pharma) hona chahiye.",
            "Employment Condition: Candidate kisi bhi full-time naukri ya sarkari seva mein karyarat nahi hona chahiye.",
            "Income Limit: Candidate ke parivar ki kul vaarshik aay (family annual income) ₹8,00,000 se adhik nahi honi chahiye.",
            "Ineligibility Exclusions: IIT, IIM, IISER, NLU, CA, CMA, CS, MBBS, BDS ya post-graduate degree dharak is yojana ke patra nahi hain. Parivar mein koi aaykar-data (Income Tax Payee) nahi hona chahiye."
        ],
        "documents_required": [
            "Aadhaar Card (Mobile number aur active bank account se linked hona anivarya)",
            "Educational Marksheets (10th, 12th, ITI, Diploma ya Graduation Degree)",
            "Bank Passbook ya Cancelled Cheque (DBT-enabled NPCI mapped account)",
            "Category / Caste Certificate (SC / ST / OBC / EWS yadi laagu ho)",
            "Income Certificate (Parivar ka Aay Praman Patra)",
            "Passport Size Color Photograph & Scanned Signature"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Official Portal par Registration",
                "detail": "PM Internship Portal (pminternship.mca.gov.in) par jayein aur 'Register as Candidate' button par click karein. Apna Aadhaar number darj karke OTP verification poora karein."
            },
            {
                "step": "Step 2: Profile & Resume Creation",
                "detail": "Apni vyaktigat jankari, patrachar pata, shaikshik yogyata (marks aur passing year), aur skills portal ke auto-resume builder mein fill karein."
            },
            {
                "step": "Step 3: Company & Sector Selection",
                "detail": "Aap apni ruchi aur qualification ke anusar 5 alag-alag companies/sectors (IT, Banking, Automobile, Retail, Manufacturing) aur preferred district chunein."
            },
            {
                "step": "Step 4: Final Submission & Application Number",
                "detail": "Sabhi bhari hui jankari ka preview check karein aur application submit karein. Apna unique Candidate Registration Number aur slip download karke print karein."
            }
        ],
        "status_check_steps": [
            "Official portal pminternship.mca.gov.in/login par jayein.",
            "Apna registered Mobile Number ya Aadhaar Number aur Password/OTP darj karein.",
            "Dashboard mein 'My Applications' tab par click karein jahan Company Shortlisting, Offer Letter aur joining date dikhegi."
        ],
        "faqs": [
            {
                "q": "Kya PM Internship ke dauran kisi exam ya fee ki zaroorat hai?",
                "a": "Nahi! PM Internship Scheme poori tarah nishulk (100% Free) hai. Isme aavedan karne ke liye koi registration fee nahi lagti aur selection merit aur profile match ke aadhar par hota hai."
            },
            {
                "q": "Kya graduation final year wale aavedan kar sakte hain?",
                "a": "Ji haan, jinke paas passing marksheet ya provisional degree uplabdh hai ve patra hain."
            },
            {
                "q": "Stipend bank khate mein kaise aayega?",
                "a": "Stipend seedhe aapke Aadhaar-linked bank khate mein DBT (Direct Benefit Transfer) ke madhyam se har mahine transfer kiya jayega."
            }
        ],
        "helpline": {
            "phone": "1800-180-6227 (Toll-Free MCA)",
            "email": "pminternship-support@mca.gov.in",
            "hours": "Monday to Friday, 9:30 AM to 6:00 PM"
        },
        "apply_url": "https://pminternship.mca.gov.in/",
        "status_url": "https://pminternship.mca.gov.in/login",
        "guidelines_pdf": "https://pminternship.mca.gov.in/",
        "ministry_url": "https://www.mca.gov.in/"
    },

    "pm-kisan-samman-nidhi": {
        "id": "pm-kisan-samman-nidhi",
        "full_title": "Pradhan Mantri Kisan Samman Nidhi Yojana (PM-KISAN)",
        "hindi_title": "प्रधानमंत्री किसान सम्मान निधि योजना (19वीं किस्त)",
        "tagline": "Desh Ke Sabhi Kheti-Kisan Parivaron Ko Saalana ₹6,000 Ki Direct DBT Sahayata",
        "ministry": "Ministry of Agriculture & Farmers Welfare, Government of India",
        "launch_year": "2019 (Continuous Active)",
        "budget_allocation": "₹60,000+ Crore Annual Outlay",
        "category": "farmer",
        "badge": "₹6,000 / Year",
        "stipend": "₹2,000 Har 4 Mahine (Total ₹6,000 / Year DBT)",
        "overview": "PM Kisan Samman Nidhi Bharat Sarkar ki flagship kisan kalyan yojana hai jisme kheti-badi se jude sabhi chote aur seemant kisan parivaron ko beej, khad, keetnashak aur kheti ki zarooraton ko poora karne ke liye har saal ₹6,000 teen kiston (₹2,000 pratyek 4 mahine) mein seedhe bank khate mein bheje jaate hain.",
        "key_benefits": [
            "Saalana ₹6,000 Nishchit Aarthik Sahayata: Har char mahine par ₹2,000 ki kist seedhe DBT dwara.",
            "Seedhe Bank Khate Me Paisa: Kisi bicholiye ya dalal ke bina 100% transparent digital transfer.",
            "KCC (Kisan Credit Card) Se Seedha Link: PM Kisan labharthiyon ko matra 4% byaj dar par kisan loan aasani se prapt hota hai.",
            "Online e-KYC & Status Check: Ghar baithe mobile par OTP ya face authentication se e-KYC karne ki suvidha."
        ],
        "eligibility_criteria": [
            "Kheti Yogya Zameen: Aavedak kisan ke naam par kheti yogya zameen ka dastavez (Khatauni / Bhu-Abhilekh) hona anivarya hai.",
            "Aadhaar-Linked Bank Account: Kisan ka bank khata Aadhaar se linked aur NPCI DBT-enabled hona chahiye.",
            "Land Seeding Complete: State revenue portal par zameen ka verification (Land Seeding = Yes) hona anivarya hai.",
            "Exclusions: Koi bhi vartaman ya purv sanvidhanik pad dharak, minister, MP/MLA, mayor, sarkari karmi, ya mahina ₹10,000 se adhik pension pane wale iske patra nahi hain. Pichle varsh aaykar (Income Tax) bharne wale parivar bhi aapatra hain."
        ],
        "documents_required": [
            "Aadhaar Card (Anivarya)",
            "Zameen ki Khatauni / Revenue Record / Khasra-Khatauni",
            "Bank Passbook (Aadhaar linked)",
            "Active Mobile Number (OTP verification hetu)",
            "Voter ID / Domicile Certificate"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: New Farmer Registration",
                "detail": "pmkisan.gov.in portal par jayein aur 'New Farmer Registration' par click karein. Rural ya Urban Farmer chunein."
            },
            {
                "step": "Step 2: Aadhaar & State Details",
                "detail": "Apna Aadhaar number, mobile number aur rajya select karein. OTP enter karke captcha fill karein."
            },
            {
                "step": "Step 3: Land Ownership Details Entry",
                "detail": "Apna zila, tehsil, gaon, khata sankhya, khasra number aur area (hectare mein) enter karein aur khatauni upload karein."
            },
            {
                "step": "Step 4: Save & Verification",
                "detail": "Form save karein. Block/Tehsil level par verification ke baad aavedan approve hokar kist shuru ho jayegi."
            }
        ],
        "status_check_steps": [
            "pmkisan.gov.in par 'Know Your Status' option par click karein.",
            "Apna Registration Number ya Mobile Number darj karein.",
            "Captcha enter karke 'Get OTP' par click karein aur apna FTO processed, Land Seeding aur Kist ka status dekhein."
        ],
        "faqs": [
            {
                "q": "Agar meri kist ruki hui hai to kya karein?",
                "a": "Kist rukne ke 3 mukhya karan hote hain: 1) e-KYC pending, 2) Land Seeding No, 3) Aadhaar Bank Account not linked. Portal par 'Know Your Status' check karein aur pending point ko CSC center ya bank jakar theek karwayein."
            },
            {
                "q": "e-KYC kaise karein?",
                "a": "pmkisan.gov.in par 'e-KYC' option par click karein, Aadhaar number dalein aur Aadhaar registered mobile par aaya OTP enter karke 1 minute mein verify karein."
            }
        ],
        "helpline": {
            "phone": "155261 / 011-24300606 / 1800-115-526 (Toll-Free PM Kisan)",
            "email": "pmkisan-ict@gov.in",
            "hours": "24x7 IVR Support"
        },
        "apply_url": "https://pmkisan.gov.in/RegistrationFormNew.aspx",
        "status_url": "https://pmkisan.gov.in/BeneficiaryStatus_New.aspx",
        "guidelines_pdf": "https://pmkisan.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },

    "ayushman-bharat-pmjay": {
        "id": "ayushman-bharat-pmjay",
        "full_title": "Ayushman Bharat Pradhan Mantri Jan Arogya Yojana (PM-JAY)",
        "hindi_title": "आयुष्मान भारत योजना (आयुष्मान गोल्डन कार्ड)",
        "tagline": "Pratyek Parivar Ko Saalana ₹5 Lakh Tak Ka Nishulk Cashless Aspataal Ilaaj",
        "ministry": "National Health Authority (NHA) & Ministry of Health and Family Welfare",
        "launch_year": "2018 (Expanded to All 70+ Seniors in 2024-2026)",
        "budget_allocation": "₹7,500+ Crore Annual Budget",
        "category": "health",
        "badge": "₹5 Lakh Free Treatment",
        "stipend": "₹5,00,000 Per Family/Year Free Cashless Hospitalization",
        "overview": "Ayushman Bharat PM-JAY duniya ki sabse badi sarkari swasthya bima yojana hai jiske tahat desh ke 55 crore se adhik gareeb aur madhyam-vargiya nagrikon ko gambheer bimariyon (heart surgery, cancer, kidney transplant, knee replacement aadi) ke liye prati parivar har saal ₹5 Lakh tak ka cashless ilaj desh ke sabhi sarkari aur empanelled private aspataalon mein muft uplabdh karaya jata hai. Ab 70 varsh se adhik aayu ke sabhi varishth nagrikon ko bhi isme shamil kar liya gaya hai.",
        "key_benefits": [
            "₹5,00,000 Cashless Health Cover: Aspataal mein admit hone par dawai, surgery, ICU, aur check-up ka poora kharch sarkari.",
            "Sabhi Bimariyan Day-1 Se Covered: Pre-existing bimariyon ke liye koi waiting period nahi hota, pehle din se coverage.",
            "Portability Across India: Aap kisi bhi rajya ke sarkari ya bade private hospital mein apna Ayushman Card dikhakar ilaj kara sakte hain.",
            "Pre & Post Hospitalization: Aspataal mein bharti hone ke 3 din pehle aur discharge ke 15 din baad tak ki dawaiyon aur test ka kharch shamil.",
            "Senior Citizens 70+ Special Cover: 70 saal ya usse adhik aayu ke har buzurg ke liye ₹5 Lakh ka alag swasthya cover aay seema se mukt."
        ],
        "eligibility_criteria": [
            "SECC 2011 Database ya Ration Card (Antyodaya AAY / BPL / Patra Grihasthi) mein naam hona.",
            "70 Varsh se Adhik Aayu ke Sabhi Nagrik: Aay ki koi seema nahi, sirf Aadhaar Card ke aadhar par Ayushman Vay Vandana Card banega.",
            "Kachha ghar, bhoomiheen shramik, divyang sadasya, ya dehati kshetron ke garib parivar."
        ],
        "documents_required": [
            "Aadhaar Card (Sabhi sadasyon ka)",
            "Ration Card (NFSA Ration Card Jisme naam shamil ho)",
            "Active Mobile Number (OTP verification hetu)",
            "Voter ID Card ya Parivar Register Nakal"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Beneficiary Portal Login",
                "detail": "beneficiary.nha.gov.in par jayein. 'Beneficiary' select karein, apna mobile number dalein aur OTP enter karein."
            },
            {
                "step": "Step 2: Eligibility & Family Search",
                "detail": "Apna Rajya, Scheme (PMJAY), Zila chunein aur Search by 'Aadhaar Number' ya 'Family ID/Ration Card' select karke search karein."
            },
            {
                "step": "Step 3: e-KYC Completion",
                "detail": "Parivar ke sadasya ke aage 'e-KYC' par click karein. Aadhaar OTP ya Face Auth se live photo capture karein."
            },
            {
                "step": "Step 4: Card Download",
                "detail": "e-KYC approve hote hi 'Download Card' par click karke colorful PVC/PDF Ayushman Card print karein."
            }
        ],
        "status_check_steps": [
            "beneficiary.nha.gov.in par login karein aur apna Aadhaar number enter karke search karein.",
            "Yadi card 'Approved' dikhta hai to turant download karein; yadi 'Pending' hai to 24-48 ghante me generate ho jata hai."
        ],
        "faqs": [
            {
                "q": "Kya Ayushman Card se private hospital mein bhi ilaj hota hai?",
                "a": "Haan, NHA dwara empanelled sabhi private hospitals mein Ayushman Mitra desk par card dikhane par poora ilaj cashless hota hai."
            },
            {
                "q": "Kya 70 saal se bade buzurgo ke liye aay ki shart hai?",
                "a": "Nahi, 70 saal ya usse adhik aayu ke har nagrik ke liye parivar ki aay chahe kitni bhi ho, Ayushman Card 100% banta hai."
            }
        ],
        "helpline": {
            "phone": "14555 / 1800-111-565 (Toll-Free Ayushman NHA)",
            "email": "pmjay@nha.gov.in",
            "hours": "24x7 Toll-Free Support"
        },
        "apply_url": "https://beneficiary.nha.gov.in/",
        "status_url": "https://beneficiary.nha.gov.in/",
        "guidelines_pdf": "https://pmjay.gov.in/",
        "ministry_url": "https://nha.gov.in/"
    },

    "pm-surya-ghar-muft-bijli": {
        "id": "pm-surya-ghar-muft-bijli",
        "full_title": "PM Surya Ghar: Muft Bijli Yojana (Rooftop Solar)",
        "hindi_title": "पीएम सूर्य घर मुफ्त बिजली योजना (रूफटॉप सोलर)",
        "tagline": "Har Mahine 300 Unit Tak Muft Bijli Aur ₹78,000 Tak Ki Direct Sarkari Subsidy",
        "ministry": "Ministry of New and Renewable Energy (MNRE), Government of India",
        "launch_year": "2024 (Active 2026-2027)",
        "budget_allocation": "₹75,021 Crore for 1 Crore Households",
        "category": "energy",
        "badge": "300 Units Free Electricity",
        "stipend": "Up to ₹78,000 Direct Subsidy for Solar Plant Installation",
        "overview": "PM Surya Ghar Muft Bijli Yojana ka lakshya desh ke 1 crore garib aur madhyam-vargiya parivaron ke gharon ki chhat par rooftop solar panel lagwakar unhein har mahine 300 unit tak bijli muft pradan karna hai. Is yojana mein kendra sarkar dwara 1 kW se 3 kW tak ke solar plant par direct ₹78,000 tak ki bank subsidy milti hai aur bachi hui bijli ko DISCOM ko bechkar har mahine extra aamdani bhi hoti hai.",
        "key_benefits": [
            "₹78,000 Direct Bank Subsidy: 1 kW par ₹30,000, 2 kW par ₹60,000 aur 3 kW ya usse adhik par ₹78,000 fixed central subsidy.",
            "300 Unit Free Power: Har mahine residential electricity bill zero (₹0) ho jata hai.",
            "Subsidized Low-Interest Bank Loan: Matra 7% byaj dar par collateral-free bank loan bina kisi mortgage ke uplabdh.",
            "Net Metering Income: Solar panel se bani atirikt bijli grid mein export hoti hai jiska paisa electricity bill me credit hota hai.",
            "25 Saal Ki Warranty: Solar panels par 25 saal tak muft clean energy milne ki guarantee."
        ],
        "eligibility_criteria": [
            "Bharat ka nagrik hona aur residential property (apne ghar ki chhat) par adhikar hona.",
            "Active Residential Electricity Connection: Aavedak ke naam par valid bijli connection hona anivarya hai.",
            "Pehle se kisi anya rooftop solar subsidy ka labh na liya ho."
        ],
        "documents_required": [
            "Electricity Bill (Pichle 6 mahine ka latest bijli bill jisme CA/Consumer No. ho)",
            "Aadhaar Card (Bijli bill se match karta hua naam)",
            "Bank Passbook / Cancelled Cheque (Subsidy credit hetu)",
            "Chhat (Rooftop) ki photo",
            "Passport Size Photo & Mobile Number"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Consumer Registration",
                "detail": "pmsuryaghar.gov.in portal par jayein, apna Rajya, Electricity Distribution Company (DISCOM), aur Consumer Account Number darj karein."
            },
            {
                "step": "Step 2: Technical Feasibility Approval",
                "detail": "Apni chhat ka area aur required solar capacity (1 kW, 2 kW ya 3 kW) enter karein. DISCOM dwara online feasibility approve hogi."
            },
            {
                "step": "Step 3: Installation by Registered Vendor",
                "detail": "Portal par listed verified vendor se solar plant install karwayein aur net-metering lagwayein."
            },
            {
                "step": "Step 4: Subsidy Claim Submission",
                "detail": "Plant inspection ke baad Commissioning Certificate generate hoga. Apna bank account details portal par dalein aur 30 dino ke andar subsidy bank khate mein credit ho jayegi."
            }
        ],
        "status_check_steps": [
            "pmsuryaghar.gov.in portal par Consumer Login karein.",
            "Application Status tab mein application submission se lekar subsidy release tak ka step-by-step track dekhein."
        ],
        "faqs": [
            {
                "q": "Kitne kW ka solar plant lagwana chahiye?",
                "a": "Yadi aapka mahina bijli bill ₹1,500-₹2,500 hai to 2 kW ka plant upyukt hai. ₹3,000 se adhik bill par 3 kW ka plant lagwana chahiye jisme maximum ₹78,000 subsidy milti hai."
            },
            {
                "q": "Kya loan lene par subsidy milti hai?",
                "a": "Ji haan! Portal par hi State Bank of India, PNB, Canara Bank aadi dwara 7% saste byaj par solar loan milta hai aur subsidy aane par loan amount kam ho jata hai."
            }
        ],
        "helpline": {
            "phone": "15555 / 1800-180-3333 (National Portal Helpline)",
            "email": "support-pmsuryaghar@gov.in",
            "hours": "Monday to Saturday, 9:00 AM to 6:00 PM"
        },
        "apply_url": "https://pmsuryaghar.gov.in/consumerRegistration",
        "status_url": "https://pmsuryaghar.gov.in/consumerLogin",
        "guidelines_pdf": "https://pmsuryaghar.gov.in/",
        "ministry_url": "https://mnre.gov.in/"
    },

    "national-scholarship-portal": {
        "id": "national-scholarship-portal",
        "full_title": "National Scholarship Portal (NSP 2026-2027)",
        "hindi_title": "राष्ट्रीय छात्रवृत्ति पोर्टल (NSP स्कॉलरशिप 2026-2027)",
        "tagline": "Kendriya Mantralayon Dwara Pre-Matric, Post-Matric Aur Higher Education Scholarships",
        "ministry": "Ministry of Electronics and Information Technology (MeitY) & MoE",
        "launch_year": "Central Scheme (Annual)",
        "budget_allocation": "₹4,000+ Crore for 1.4 Crore Students",
        "category": "student",
        "badge": "Central Scholarships",
        "stipend": "₹10,000 se ₹75,000 Annual Direct Tuition & Maintenance Allowance",
        "overview": "National Scholarship Portal (NSP) desh ke lakho mehavi aur aarthik roop se kamzor chhatra-chhatraon ke liye Bharat Sarkar ka ekmatra common digital platform hai jahan Central Sector Scholarship, Ishan Uday, Pragati Scholarship, SC/ST/OBC Post-Matric Scholarships aur Minority Scholarships ke liye seedha ek hi portal se aavedan kiya jata hai.",
        "key_benefits": [
            "Full Fee Reimbursement + Annual Stipend: Padhai ki tuition fee aur maintenance allowance seedhe bank account mein DBT dwara.",
            "Direct Central Government Tracking: Kisi college ya agency mein bhatakne ki zaroorat nahi, sabhi verification digital.",
            "Technical & Professional Courses Coverage: Engineering (B.Tech), Medical (MBBS), Management (MBA), Polytechnic aur General Degree sabhi shamil.",
            "Single Window Clearance: Ek OTR (One Time Registration) se multiple scholarship schemes ke liye eligibility test."
        ],
        "eligibility_criteria": [
            "Pichli class/board exam mein kam se kam 50% ya 60% anko ke sath pass hona.",
            "Parivar ki kul vaarshik aay (Family Income) ₹2.50 Lakh se ₹8.00 Lakh ke beech (scheme ke anuroop).",
            "Recognized school, college, polytechnic ya university mein niyamit (regular) chhatra hona.",
            "Ek samay mein kisi anya sarkari scholarship ka labh na le rahe hon."
        ],
        "documents_required": [
            "Aadhaar Card (Student ka)",
            "Shaikshik Dastavez (Pichli class ki marksheet & passing certificate)",
            "Current Year Fee Receipt / Bonafide Student Certificate",
            "Aay Praman Patra (Income Certificate)",
            "Jati Praman Patra (Caste Certificate SC/ST/OBC hetu)",
            "Student ke naam par Bank Passbook (NPCI DBT-linked)"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: OTR (One Time Registration)",
                "detail": "scholarships.gov.in par jayein aur 'NSP OTR' mobile app ya web portal se Aadhaar Face Auth/OTP ke sath registration karein."
            },
            {
                "step": "Step 2: Scheme Application Form",
                "detail": "Apne 14-digit OTR number se login karein aur 'Apply for Scholarship' tab par jakar course aur college select karein."
            },
            {
                "step": "Step 3: Document Upload & Institute Verification",
                "detail": "Marksheet, fee receipt aur bonafide certificate upload karein. Form submit karne par college Nodal Officer verify karega."
            },
            {
                "step": "Step 4: Ministry Sanction & DBT Payment",
                "detail": "Institute aur District verification ke baad scholarship rashi seedhe PFMS dwara bank khate mein aati hai."
            }
        ],
        "status_check_steps": [
            "scholarships.gov.in par 'Track Application Status' par click karein.",
            "Apna OTR Number dalein aur application ka current stage (Institute, District, PFMS Payment) check karein."
        ],
        "faqs": [
            {
                "q": "Kya NSP par aavedan karne ke liye OTR anivarya hai?",
                "a": "Haan! Ab sabhi scholarships ke liye NSP OTR anivarya kar diya gaya hai, bina OTR ke form accept nahi hota."
            },
            {
                "q": "Paisa kis bank account mein aayega?",
                "a": "Paisa kewal us bank khate mein aayega jo student ke Aadhaar number se NPCI mapping dwara linked ho."
            }
        ],
        "helpline": {
            "phone": "0120-6619540 (NSP Helpdesk)",
            "email": "helpdesk@nsp.gov.in",
            "hours": "24x7 Customer Support"
        },
        "apply_url": "https://scholarships.gov.in/",
        "status_url": "https://scholarships.gov.in/",
        "guidelines_pdf": "https://scholarships.gov.in/",
        "ministry_url": "https://www.education.gov.in/"
    },

    "pm-awas-yojana": {
        "id": "pm-awas-yojana",
        "full_title": "Pradhan Mantri Awas Yojana (PMAY Gramin & Urban 2.0)",
        "hindi_title": "प्रधानमंत्री आवास योजना (ग्रामीण एवं शहरी 2.0)",
        "tagline": "Gareeb Aur Madhyam Vargiya Parivaron Ko Pakka Ghar Banane Hetu ₹1.20 Lakh se ₹2.50 Lakh Tak Ka Anudan",
        "ministry": "Ministry of Rural Development & Ministry of Housing and Urban Affairs",
        "launch_year": "2015 (PMAY-U 2.0 Extended 2024-2029)",
        "budget_allocation": "₹3.60 Lakh Crore for 3 Crore Additional Houses",
        "category": "energy",
        "badge": "Pakka Makan",
        "stipend": "₹1,20,000 (Plain) / ₹1,30,000 (Hilly) + MGNREGA Mazdoori",
        "overview": "Pradhan Mantri Awas Yojana desh ke sabhi be-ghar, kachhe makanon mein rehne wale garib aur madhyam-vargiya parivaron ko buniyadi suvidhaon (shouchalaya, nal se jal, bijli aur rasoi gas) se yukt pakka makan uplabdh karane ki sabse badi awasiya yojana hai. PMAY-Gramin mein seedhe bank khate mein ₹1.20 Lakh se ₹1.30 Lakh ka cash anudan milta hai, jabki PMAY-Urban 2.0 mein home loan par ₹2.50 Lakh tak ki interest subsidy pradan ki jaati hai.",
        "key_benefits": [
            "Gramin Kshetron Me ₹1,20,000 Direct Cash: Makan nirman ke liye 3 kiston mein seedhe labharthi ke bank khate mein transfer.",
            "Pahadi / Durgam Kshetron Me ₹1,30,000: North-East aur Pahadi ilaqon ke aavedakon ke liye atirikt sahayata rashi.",
            "90-95 Dino Ki MGNREGA Mazdoori: Makan banate samay aavedak ko lagbhag ₹20,000 tak ki majdoori rashi alag se milti hai.",
            "Swachh Bharat Shouchalaya Anudan: Toilet nirman hetu ₹12,000 ki atirikt rashi.",
            "Urban 2.0 Interest Subsidy: Shehri aavedakon ko saste home loan par ₹2.50 Lakh tak ki byaj chhoot."
        ],
        "eligibility_criteria": [
            "Desh ke kisi bhi hisse mein pehle se koi pakka makan nahi hona chahiye.",
            "Parivar mein koi niyamit sarkari karmchari ya aaykar-data nahi hona chahiye.",
            "Bhoomiheen, kachhe makan, kacchi deewar ya tirpal ke niche rehne wale parivar.",
            "SECC 2011 Survey ya Awas Plus 2024-2026 nayi suchi mein naam darj hona."
        ],
        "documents_required": [
            "Aadhaar Card (Pati aur patni dono ka)",
            "Bank Passbook (Aadhaar linked)",
            "MGNREGA Job Card (Yadi uplabdh ho)",
            "Zameen ka swamitwa dastavez / Gram Pradhan praman patra",
            "Kachhe makan ki photo"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Gramin List & Awas Plus Survey",
                "detail": "Gram Panchayat Sachiv / Block Development Officer (BDO) ke paas jakar Awas Plus Survey mein apna naam register karwayein."
            },
            {
                "step": "Step 2: Geo-Tagging Verification",
                "detail": "Block official aapke purane kachhe ghar ki photo (Geo-tagging) khinchega aur document verify karega."
            },
            {
                "step": "Step 3: Sanction Order & First Installment",
                "detail": "Awas sanction hone par pehli kist (₹40,000) plinth level ke nirman hetu bank khate mein aayegi."
            },
            {
                "step": "Step 4: Second & Third Installments",
                "detail": "Deewar aur chhat padne par agali kistein nirman ki tasveer upload hone ke baad release hongi."
            }
        ],
        "status_check_steps": [
            "pmayg.nic.in par jayein aur 'Stakeholders' -> 'IAY/PMAYG Beneficiary' par click karein.",
            "Apna Registration Number darj karein aur aavedan ka approval aur kiston ki payment details dekhein."
        ],
        "faqs": [
            {
                "q": "Kya PMAY ke paise lautane padte hain?",
                "a": "Nahi! PMAY-Gramin ke tahat milne wali ₹1,20,000 ki rashi 100% sarkari anudan (Grant) hai, ise wapas nahi lautana hota."
            },
            {
                "q": "List me naam kaise dekhein?",
                "a": "pmayg.nic.in par 'Reports' section mein jakar State, District, Block aur Panchayat select karke Beneficiary List dekhi ja sakti hai."
            }
        ],
        "helpline": {
            "phone": "1800-11-6446 (PMAY-G) / 1800-11-3377 (PMAY-U)",
            "email": "support-pmayg@gov.in",
            "hours": "Monday to Saturday, 9:00 AM to 5:30 PM"
        },
        "apply_url": "https://pmayg.nic.in/",
        "status_url": "https://rhreporting.nic.in/netiay/BenURI/Beneficiary.aspx",
        "guidelines_pdf": "https://pmayg.nic.in/",
        "ministry_url": "https://rural.nic.in/"
    },

    "pm-vishwakarma-yojana": {
        "id": "pm-vishwakarma-yojana",
        "full_title": "PM Vishwakarma Kaushal Samman Yojana",
        "hindi_title": "पीएम विश्वकर्मा योजना (कारीगर एवं शिल्पकार सम्मान)",
        "tagline": "18 Paramparik Karigaron Ko Free Training, ₹15,000 Tool Kit Aur ₹3 Lakh Tak Ka Sasta Loan",
        "ministry": "Ministry of Micro, Small and Medium Enterprises (MSME)",
        "launch_year": "2023 (Active 2026-2027)",
        "budget_allocation": "₹13,000 Crore",
        "category": "employment",
        "badge": "Karigar Kalyan",
        "stipend": "₹15,000 Free Toolkit + ₹500/Day Training Allowance + ₹3 Lakh Loan @ 5%",
        "overview": "PM Vishwakarma Yojana desh ke 18 paramparik vyavsayon se jude karigaron, shilpkarron aur dastkaron (jaise Badhai, Lohar, Sunar, Kumhar, Mochi, Rajmistri, Darzi, Dhobi, Naai, Murti-kar aadi) ko aarthik sahayata, modern equipment, skill training aur business badhane ke liye matra 5% byaj dar par collateral-free loan pradan karti hai.",
        "key_benefits": [
            "Official PM Vishwakarma Certificate & ID Card: Rashtriya star par pramanit pehchan patra.",
            "₹15,000 Free Toolkit Incentive: Modern machinery aur auzar khareedne ke liye ₹15,000 ka e-voucher / grant.",
            "5-7 Dino Ki Free Skill Training: Training ke dauran har din ₹500 ka daily allowance stipend.",
            "₹3,00,000 Tak Ka Collateral-Free Loan: Pehli bar mein ₹1 Lakh aur samay par chukane par ₹2 Lakh ka loan matra 5% saste byaj dar par (bina kisi guarantee ke).",
            "Digital Transaction Incentives: Digital payment lene par har transaction par cash incentive."
        ],
        "eligibility_criteria": [
            "Aavedak ki aayu 18 varsh ya usse adhik honi chahiye.",
            "18 Paramparik Trades (Badhai, Lohar, Sunar, Kumhar, Rajmistri, Darzi, Mochi, Naai, Dhobi aadi) mein hath se kaam karne wala karigar hona chahiye.",
            "Parivar mein koi sarkari karmchari nahi hona chahiye.",
            "Pichle 5 salon mein PMEGP ya Mudra se koi defaulter loan na ho."
        ],
        "documents_required": [
            "Aadhaar Card (Mobile linked)",
            "Bank Passbook",
            "Trade / Kaam ka Praman (Self-declaration)",
            "Ration Card",
            "Passport Size Photo"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: CSC Center Par Biometric Registration",
                "detail": "Kareebi CSC (Common Service Center) par jayein aur pmvishwakarma.gov.in portal par Aadhaar biometric se aavedan karein."
            },
            {
                "step": "Step 2: 3-Stage Verification",
                "detail": "Gram Panchayat/Urban Local Body, District Implementation Committee aur Screening Committee aavedan ko approve karegi."
            },
            {
                "step": "Step 3: Basic Skill Training & Toolkit",
                "detail": "Approve hone par 5 din ki basic training hogi aur ₹15,000 ka toolkit e-voucher milega."
            },
            {
                "step": "Step 4: Collateral-Free Loan Disbursal",
                "detail": "Bank dwara ₹1,00,000 ka pehla loan 18 mahine ke liye 5% byaj par approve kiya jayega."
            }
        ],
        "status_check_steps": [
            "pmvishwakarma.gov.in par login karein aur apna Aadhaar number dalein.",
            "Application status aur digital ID card download karein."
        ],
        "faqs": [
            {
                "q": "Kaun se 18 vyavsay isme aate hain?",
                "a": "Badhai (Carpenter), Naav banane wale, Lohar, Hathoda/Toolkit maker, Tala banane wale, Sunar, Kumhar, Murtikar, Mochi, Rajmistri, Tokri/Chatai banane wale, Gudiya/Khilone banane wale, Naai, Mala banane wale, Dhobi, Darzi, Machhli jaal banane wale shamil hain."
            }
        ],
        "helpline": {
            "phone": "1800-267-7777 / 011-23061500 (MSME PM Vishwakarma)",
            "email": "pmvishwakarma-msme@gov.in",
            "hours": "Monday to Friday, 9:00 AM to 5:30 PM"
        },
        "apply_url": "https://pmvishwakarma.gov.in/",
        "status_url": "https://pmvishwakarma.gov.in/",
        "guidelines_pdf": "https://pmvishwakarma.gov.in/",
        "ministry_url": "https://msme.gov.in/"
    },

    "up-free-tablet-smartphone": {
        "id": "up-free-tablet-smartphone",
        "full_title": "UP Free Smartphone & Tablet Yojana 2026-2027 (DigiShakti Portal)",
        "hindi_title": "यूपी फ्री स्मार्टफोन एवं टैबलेट योजना (डिजीशक्ति)",
        "tagline": "Uttar Pradesh Ke Yuva Chhatron Ko Technical Education Aur Rojgar Hetu Free Devices",
        "ministry": "Department of IT and Electronics, Government of Uttar Pradesh",
        "launch_year": "2021 (Extended for 2026-2027)",
        "budget_allocation": "₹4,000 Crore for 25 Lakh Students",
        "category": "student",
        "badge": "Free Device",
        "stipend": "100% Free Samsung / Acer / Lava Tablet / 5G Smartphone",
        "overview": "Uttar Pradesh Sarkar ki DigiShakti yojana ke antargat rajya ke technical, professional aur higher education courses (jaise ITI, Polytechnic, B.Tech, MBBS, B.Sc, BA, B.Com, MA, M.Sc, M.Com, B.Ed, D.El.Ed) mein adhyayanrat final year aur pre-final year chhatra-chhatraon ko digital padhai, online study material aur rozgar ki tayari ke liye bilkul muft smartphone ya tablet distribute kiya jata hai.",
        "key_benefits": [
            "100% Nishulk Brand-New Tablet / 5G Smartphone: Samsung, Acer, Lava ya Celkon brand ka certified device.",
            "Pre-Loaded Educational Content & Career Apps: Sarkari bhartiyon, syllabus, skill portals aur e-books ki pre-installed suvidha.",
            "Free Mobile Data / Internet Vouchers: Padhaai ke dauran digital classes lene ke liye sahayata.",
            "No Registration Fee: College dwara direct enrolment, student ko kisi portal par koi payment nahi karni hoti."
        ],
        "eligibility_criteria": [
            "Uttar Pradesh ka mool niwasi hona anivarya hai.",
            "UP ke kisi recognized college, university, polytechnic ya ITI mein niyamit (regular) enrolled student hona.",
            "Final year ya Pre-final year mein hona (Graduation, Post-Graduation, Diploma, ITI, Nursing aadi).",
            "Parivar ki kul vaarshik aay ₹2,00,000 se adhik nahi honi chahiye.",
            "Pehle se is yojana ke tahat device prapt na kiya ho."
        ],
        "documents_required": [
            "Aadhaar Card",
            "College ID Card & Current Session Fee Receipt",
            "High School & Intermediate Marksheets",
            "Niwas Praman Patra (UP Domicile)",
            "Aay Praman Patra (Income Certificate)",
            "Passport Size Photograph"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: College Level Data Upload",
                "detail": "Student ko kisi bahar ke cyber cafe se form nahi bharna hota. Aapka college/university DigiShakti portal par aapka data seedhe upload karta hai."
            },
            {
                "step": "Step 2: Verification by University & District Nodal Officer",
                "detail": "College Nodal Officer data ko verify karke Zila Pradhikari (DM/ADM) committee ko forward karta hai."
            },
            {
                "step": "Step 3: SMS Notification to Student",
                "detail": "Aapke registered mobile number par DigiShakti se SMS aata hai jisme distribution date aur college ka naam hota hai."
            },
            {
                "step": "Step 4: Device Distribution & Signature",
                "detail": "Distribution camp mein apna College ID aur Aadhaar card dikhakar device prapt karein."
            }
        ],
        "status_check_steps": [
            "digishakti.up.gov.in portal par 'Student Corner' par jayein.",
            "Apni University/Board, Enrollment Number aur Captcha enter karke check karein ki data college se mapped hai ya nahi."
        ],
        "faqs": [
            {
                "q": "Kya iska form online alag se bharna padta hai?",
                "a": "Nahi! Iska aavedan kewal college dwara hota hai. Kisi bhi fake website ya agent ko form bharne ke paise na dein."
            }
        ],
        "helpline": {
            "phone": "0522-2304706 / 1800-180-0300 (DigiShakti UP)",
            "email": "digishakti@up.gov.in",
            "hours": "Monday to Saturday, 10:00 AM to 5:00 PM"
        },
        "apply_url": "https://digishakti.up.gov.in/",
        "status_url": "https://digishakti.up.gov.in/",
        "guidelines_pdf": "https://digishakti.up.gov.in/",
        "ministry_url": "https://itdc.up.nic.in/"
    },

    "pm-kaushal-vikas-pmkvy": {
        "id": "pm-kaushal-vikas-pmkvy",
        "full_title": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY 4.0)",
        "hindi_title": "प्रधानमंत्री कौशल विकास योजना 4.0",
        "tagline": "Industry 4.0, AI, Robotics Aur 40+ Sectors Me Muft Skill Training Aur Certified Job Placement",
        "ministry": "Ministry of Skill Development and Entrepreneurship (MSDE) & NSDC",
        "launch_year": "2015 (PMKVY 4.0 Active 2024-2027)",
        "budget_allocation": "₹12,000 Crore",
        "category": "employment",
        "badge": "Skill Training",
        "stipend": "Free Course + ₹8,000 Govt Incentive & Certified Placement Support",
        "overview": "PMKVY 4.0 Bharat Sarkar ki yuva kalyan yojana hai jisme school/college dropouts aur be-rozgar yuvaon ko Industry 4.0, Artificial Intelligence, Drone Technology, Coding, Robotics, Healthcare, Solar Energy aur Retail jaise 40 se adhik kshetro mein nishulk vocational training, government certificate aur rozgar ke avasar pradan kiye jaate hain.",
        "key_benefits": [
            "100% Free Government Skill Certification: NSDC aur Skill India dwara verified manak certificate.",
            "Daily Stipend & Post-Training Incentive: Training poori karne aur assessment pass karne par ₹8,000 tak ka aarthik labh.",
            "Rozgar Mela & Direct Placements: Desh ki top national companies mein job placement drives.",
            "Apprenticeship Opportunities: Sarkaari aur niji sansthanon mein paid apprenticeship lagwane mein sahayata."
        ],
        "eligibility_criteria": [
            "Age Limit: 15 se 45 varsh ke beech.",
            "Shaikshik Yogyata: 8th pass, 10th pass, 12th pass ya college dropouts.",
            "Bharat ka nagrik hona aur valid Aadhaar card dharak hona."
        ],
        "documents_required": [
            "Aadhaar Card",
            "Voter ID / Domicile Certificate",
            "Bank Passbook (DBT enabled)",
            "Educational Marksheets (8th/10th/12th)",
            "Passport Size Photograph"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Skill India Digital (SID) Registration",
                "detail": "skillindiadigital.gov.in par jayein aur mobile number se register karein."
            },
            {
                "step": "Step 2: Course & Center Selection",
                "detail": "Apne zila aur interest ke anusar course aur nazdeeki PMKK (Pradhan Mantri Kaushal Kendra) select karein."
            },
            {
                "step": "Step 3: Training & Practical Classes",
                "detail": "Center par jakar 3 se 6 mahine ki regular practical aur soft skills training poori karein."
            },
            {
                "step": "Step 4: Assessment & Certificate",
                "detail": "Third-party assessment test pass karein aur apna digital verifiable certificate download karein."
            }
        ],
        "status_check_steps": [
            "skillindiadigital.gov.in par Candidate Dashboard login karein.",
            "Apna batch schedule, attendance aur certificate status dekhein."
        ],
        "faqs": [
            {
                "q": "Kya training ke paise lagte hain?",
                "a": "Nahi! PMKVY ke sabhi courses 100% muft hain, poori fees sarkar deti hai."
            }
        ],
        "helpline": {
            "phone": "088000-55555 / 1800-123-9626 (Skill India NSDC)",
            "email": "pmkvy@nsdcindia.org",
            "hours": "Monday to Saturday, 9:00 AM to 6:00 PM"
        },
        "apply_url": "https://www.skillindiadigital.gov.in/",
        "status_url": "https://www.skillindiadigital.gov.in/",
        "guidelines_pdf": "https://www.pmkvyofficial.org/",
        "ministry_url": "https://www.msde.gov.in/"
    },

    "e-shram-card": {
        "id": "e-shram-card",
        "full_title": "e-Shram Card Portal & National Database of Unorganised Workers (NDUW)",
        "hindi_title": "ई-श्रम कार्ड योजना (असंगठित कर्मकार कल्याण)",
        "tagline": "Desh Ke 30 Crore Asangathit Shramikon Ko ₹2 Lakh Ka Bima Aur Samajik Suraksha Labh",
        "ministry": "Ministry of Labour and Employment, Government of India",
        "launch_year": "2021 (Continuous Active)",
        "budget_allocation": "Centrally Sponsored Scheme",
        "category": "employment",
        "badge": "Shramik Suraksha",
        "stipend": "₹2 Lakh Free Accidental Insurance + Direct Government Welfare Scheme Priority",
        "overview": "e-Shram Portal Bharat Sarkar dwara asangathit kshetra ke shramikon (jaise Nirman Mazdoor, Thele-Rehdi wale, Auto/Cab Drivers, Delivery Boys, Gharelu Kamgaar, Chote Dukaandar, Kheti Mazdoor aadi) ke liye launch kiya gaya ek rashtriya data portal hai. Isme shramikon ko 12-digit UAN Card milta hai jisse unhein durghatna bima aur aapatkaal mein direct DBT financial help milti hai.",
        "key_benefits": [
            "₹2,00,000 Tak Ka Accidental Insurance Cover: Hadse mein maut ya poori viklangta par ₹2 Lakh aur aashik viklangta par ₹1 Lakh.",
            "12-Digit Universal Account Number (UAN): Desh bhar mein manya shramik pehchan patra jo lifetime valid rehta hai.",
            "Aapatkalin Aarthik Sahayata (DBT): Kisi bhi aapda ya lockdown jaisi sthiti mein seedhe bank khate mein financial aid.",
            "Sarkari Yojnaon Ki Pehli Priority: Ration card, Ayushman card, PM Awas aur pension schemes mein seedha link."
        ],
        "eligibility_criteria": [
            "Age Limit: 16 varsh se 59 varsh ke beech honi chahiye.",
            "Asangathit Kshetra (Unorganised Sector) mein kaam karne wala shramik hona chahiye.",
            "EPFO ya ESIC ka niyamit sadasya nahi hona chahiye.",
            "Aaykar (Income Tax) data nahi hona chahiye."
        ],
        "documents_required": [
            "Aadhaar Card (Mobile linked)",
            "Bank Account Passbook (Aadhaar mapped)",
            "Active Mobile Number",
            "Nominee Details (Naam, aayu aur rishta)"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Self Registration",
                "detail": "eshram.gov.in portal par jayein aur 'Register on e-Shram' par click karein. Aadhaar linked mobile dalein aur OTP enter karein."
            },
            {
                "step": "Step 2: Personal & Address Details",
                "detail": "Apna sthayi pata, vartaman pata aur marital status enter karein."
            },
            {
                "step": "Step 3: Occupation & Bank Details",
                "detail": "Apna vyavsay (Primary Occupation, jaise Carpenter, Driver, Electrician aadi) select karein aur bank account details fill karein."
            },
            {
                "step": "Step 4: Download e-Shram Card",
                "detail": "Preview confirm karein aur apna photo-yukt 12-digit UAN Card turant print/download karein."
            }
        ],
        "status_check_steps": [
            "eshram.gov.in par 'Already Registered? Update' par click karein.",
            "Aadhaar number dalein aur apna updated card download karein ya profile update karein."
        ],
        "faqs": [
            {
                "q": "Kya e-Shram card banwane par har mahine ₹1,000 aate hain?",
                "a": "Nahi, yeh aam bhram hai. e-Shram card durghatna bima aur aapatkalin sahayata ke liye hai, niyamit pension ke liye Maandhan yojana mein enroll hona hota hai."
            }
        ],
        "helpline": {
            "phone": "14434 (Toll-Free National e-Shram)",
            "email": "helpdesk-eshram@gov.in",
            "hours": "24x7 Support"
        },
        "apply_url": "https://register.eshram.gov.in/",
        "status_url": "https://register.eshram.gov.in/",
        "guidelines_pdf": "https://eshram.gov.in/",
        "ministry_url": "https://labour.gov.in/"
    },

    "sukanya-samriddhi-yojana": {
        "id": "sukanya-samriddhi-yojana",
        "full_title": "Sukanya Samriddhi Yojana (SSY High-Interest Scheme)",
        "hindi_title": "सुकन्या समृद्धि योजना (बेटी बचाओ, बेटी पढ़ाओ)",
        "tagline": "Beti Ki Uchh Shiksha Aur Shaadi Hetu 8.2% Uchh Byaj Dar Aur Section 80C Tax Chhoot",
        "ministry": "Ministry of Finance & Department of Posts (India Post)",
        "launch_year": "2015 (Current Rate 8.2% Active 2026-2027)",
        "budget_allocation": "Central Government Small Savings Scheme",
        "category": "women",
        "badge": "8.2% Tax-Free Interest",
        "stipend": "8.2% Annual Compounded Tax-Free Returns (Highest Small Savings Rate)",
        "overview": "Sukanya Samriddhi Yojana betiyon ke ujjwal bhavishya, unki uchh shiksha (Higher Studies) aur shaadi ke aarthik bojh ko door karne ke liye kendra sarkar ki sabse lokpriya bachat yojana hai. Isme 10 varsh se kam aayu ki beti ke naam par matra ₹250 se khata khola ja sakta hai aur sarkar dwara sabhi small savings schemes mein sabse adhik 8.2% ka byaj diya jata hai jo poori tarah tax-free hota hai.",
        "key_benefits": [
            "8.2% Compounded High Return: Kisi bhi bank FD ya RD se kaafi behtar surakshit sarkari byaj dar.",
            "Triple Tax Exemption (EEE Status): Deposit ki gayi rashi, kamaya gaya byaj aur maturity amount sabhi income tax se 100% mukt.",
            "Matra ₹250 Se Shuruaat: Ek financial year mein minimum ₹250 aur maximum ₹1,50,000 tak jama kar sakte hain.",
            "Higher Education Partial Withdrawal: Beti ke 18 saal ka hone par college admission ke liye 50% rashi nikalne ki suvidha.",
            "Account Transfer Anywhere: Desh ke kisi bhi Post Office ya Authorized Commercial Bank mein khata bina kisi charges ke transfer ho sakta hai."
        ],
        "eligibility_criteria": [
            "Beti ki aayu khata kholte samay 10 varsh ya usse kam honi chahiye.",
            "Ek parivar mein adhiktam 2 betiyon ke naam par hi khata khola ja sakta hai (Judwa betiyon ke case mein 3).",
            "Mata ya Pita (Guardian) dwara beti ke naam par sanchalit kiya jata hai."
        ],
        "documents_required": [
            "Beti ka Janm Praman Patra (Birth Certificate - Anivarya)",
            "Parents / Guardian ka Aadhaar Card & PAN Card",
            "Niwas Praman Patra (Electricity Bill / Passport / Voter ID)",
            "Passport Size Photograph (Beti aur Guardian)"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Form Collection",
                "detail": "Kareebi Post Office ya Bank (SBI, PNB, BoB, Canara aadi) jakar Sukanya Samriddhi Account Opening Form lein ya online download karein."
            },
            {
                "step": "Step 2: Document Attachment",
                "detail": "Form mein beti ki details bharein aur sath mein beti ka Birth Certificate aur parents ka Aadhaar/PAN attach karein."
            },
            {
                "step": "Step 3: Initial Deposit",
                "detail": "Minimum ₹250 cash ya cheque se jama karein. Aapko turant SSY Passbook mil jayegi."
            },
            {
                "step": "Step 4: Online Net Banking / IPPB Linking",
                "detail": "Account ko India Post Payments Bank (IPPB) ya bank net banking se link karke har mahine ghar baithe paise transfer karein."
            }
        ],
        "status_check_steps": [
            "Apne bank mobile app ya IPPB app mein account balance aur earned interest real-time check karein."
        ],
        "faqs": [
            {
                "q": "Paisa kab tak jama karna hota hai?",
                "a": "Khata khulne ki tarikh se kewal 15 varsh tak hi rashi jama karni hoti hai, jabki khata 21 varsh poore hone par mature hota hai aur bache hue 6 salon mein bhi byaj milta rehta hai."
            }
        ],
        "helpline": {
            "phone": "1800-266-6868 (India Post Toll-Free)",
            "email": "ssy-support@indiapost.gov.in",
            "hours": "9:00 AM to 6:00 PM"
        },
        "apply_url": "https://www.indiapost.gov.in/Financial/Pages/Content/Sukanya-Samriddhi-Account.aspx",
        "status_url": "https://www.indiapost.gov.in/",
        "guidelines_pdf": "https://www.indiapost.gov.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },

    "atal-pension-yojana": {
        "id": "atal-pension-yojana",
        "full_title": "Atal Pension Yojana (APY Guaranteed Pension)",
        "hindi_title": "अटल पेंशन योजना (गारंटीड मासिक पेंशन)",
        "tagline": "60 Varsh Ki Aayu Ke Baad ₹1,000 Se ₹5,000 Tak Ki Nishchit Monthly Sarkari Pension",
        "ministry": "Pension Fund Regulatory and Development Authority (PFRDA) & MoF",
        "launch_year": "2015 (Continuous Active)",
        "budget_allocation": "Statutory Pension Scheme",
        "category": "employment",
        "badge": "Lifelong Pension",
        "stipend": "₹1,000 / ₹2,000 / ₹3,000 / ₹4,000 / ₹5,000 Guaranteed Monthly Pension",
        "overview": "Atal Pension Yojana (APY) desh ke asangathit kshetra ke sabhi nagrikon ko budhape mein aarthik suraksha pradan karne ke liye kendra sarkar dwara chalai gayi guaranteed pension yojana hai. Isme 18 se 40 varsh ki aayu mein choti si bachat (jaise matra ₹42 se ₹210 mahina) jama karke 60 saal ki aayu poori hone par ajeevan ₹1,000 se lekar ₹5,000 tak ki nishchit sarkari pension milti hai.",
        "key_benefits": [
            "Guaranteed Monthly Pension: 60 saal ki umra ke baad har mahine ₹1,000 se ₹5,000 tak ki pakki pension.",
            "Spouse Pension Security: Labharthi ki maut ke baad uske pati ya patni ko wahi poori pension ajeevan milti rehti hai.",
            "Nominee Ko Bada Return Corpus: Pati aur patni dono ke nidhan ke baad jama hua lagbhag ₹8.5 Lakh tak ka corpus nominee ko de diya jata hai.",
            "Income Tax Benefit: Section 80CCD(1B) ke tahat ₹50,000 tak ki atirikt tax deduction chhoot milti hai.",
            "Auto-Debit Facility: Bank khate se mahine-dar-mahine automatic choti rashi debit hone ki aasan suvidha."
        ],
        "eligibility_criteria": [
            "Aavedak ki aayu 18 varsh se 40 varsh ke beech honi chahiye.",
            "Kissi bhi commercial bank ya post office mein savings account hona anivarya hai.",
            "Aavedak aaykar data (Income Tax Payee) nahi hona chahiye (October 2022 ke naye niyam ke anusar)."
        ],
        "documents_required": [
            "Aadhaar Card",
            "Bank Account Passbook (Auto-debit mandate hetu)",
            "Nominee ki jankari (Naam, aayu, rishta aur Aadhaar)",
            "Active Mobile Number"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Bank Portal ya Branch",
                "detail": "Jis bank mein aapka savings khata hai, uske net banking / mobile app (SBI YONO, PNB One, BoB World aadi) mein login karein ya branch jayein."
            },
            {
                "step": "Step 2: APY Registration Form",
                "detail": "'Social Security Schemes' tab mein jakar Atal Pension Yojana select karein aur desired pension amount (₹1,000 se ₹5,000) chunein."
            },
            {
                "step": "Step 3: Auto-Debit Confirmation",
                "detail": "Monthly contribution amount confirm karein aur nominee details enter karein."
            },
            {
                "step": "Step 4: PRAN Generation",
                "detail": "Form submit hote hi Permanent Retirement Account Number (PRAN) generate ho jayega aur acknowledgement mil jayegi."
            }
        ],
        "status_check_steps": [
            "npscra.nsdl.co.in par 'APY e-PRAN' option par jayein, apna PRAN aur Bank Account Number dalein aur statement check karein."
        ],
        "faqs": [
            {
                "q": "18 saal ki umra mein ₹5,000 pension pane ke liye kitna jama karna hoga?",
                "a": "Matra ₹210 prati mahina! Umra badhne ke sath contribution badhta hai, isliye jitni kam umra mein shuru karein utna zyada fayda hota hai."
            }
        ],
        "helpline": {
            "phone": "1800-110-069 (PFRDA APY Toll-Free)",
            "email": "cra@nsdl.co.in",
            "hours": "24x7 IVR / Helpdesk"
        },
        "apply_url": "https://www.npscra.nsdl.co.in/nsdl/scheme-details/Atal-Pension-Yojana.php",
        "status_url": "https://www.npscra.nsdl.co.in/",
        "guidelines_pdf": "https://www.npscra.nsdl.co.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },

    "pm-fasal-bima-yojana": {
        "id": "pm-fasal-bima-yojana",
        "full_title": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "hindi_title": "प्रधानमंत्री फसल बीमा योजना (फसल सुरक्षा कवच)",
        "tagline": "Prakritik Aapda, Sookha, Baadh Aur Keet-Rog Se Fasal Nuksan Par 100% Compensation",
        "ministry": "Ministry of Agriculture and Farmers Welfare, Government of India",
        "launch_year": "2016 (Continuous Active)",
        "budget_allocation": "₹15,000+ Crore Annual Claim Settlement",
        "category": "farmer",
        "badge": "Crop Insurance",
        "stipend": "Full Crop Damage Insurance Claim Amount Directly to Bank Account",
        "overview": "Pradhan Mantri Fasal Bima Yojana (PMFBY) desh ke kisano ko prakritik aapdaon (jaise sookha, baadh, ole padna, bina mausam barish, chakrawat aur keet-rog) se fasal ke nuksan par aarthik suraksha pradan karti hai. Isme kisan ko matra 1.5% se 2% ka mamooli premium dena hota hai jabki baki ka poora premium kendra aur rajya sarkar milkar deti hai.",
        "key_benefits": [
            "Sabse Kam Premium Dar: Kharif fasal par matra 2%, Rabi fasal par 1.5% aur bagwani (commercial crops) par matra 5% premium.",
            "Comprehensive Risk Coverage: Fasal bone se lekar katai ke 14 din baad tak hone wale nuksan ka bima.",
            "Local Calamities Compensation: Ole padne ya jala-bhorav hone par 72 ghante ke andar direct survey aur claim.",
            "Direct Benefit Transfer (DBT): Claim ki rashi seedhe kisan ke bank khate mein aati hai."
        ],
        "eligibility_criteria": [
            "Sabhi kisan (chahe unke paas KCC loan ho ya bina loan wale kisan hon) patra hain.",
            "Sharecroppers (batai-dar) aur patte-dar kisan bhi iska labh le sakte hain.",
            "Notified kshetra mein notified fasal boyi gayi ho."
        ],
        "documents_required": [
            "Aadhaar Card",
            "Bank Passbook (Aadhaar linked)",
            "Zameen ki Khatauni / Khasra-Khatauni",
            "Sowing Certificate (Fasal boyi praman patra / Patwari report)",
            "Batai-dar hone par Rent Agreement"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Farmer Registration",
                "detail": "pmfby.gov.in portal par jayein aur 'Farmer Corner' par click karein. Guest Farmer ke roop mein login karein."
            },
            {
                "step": "Step 2: Crop & Land Details Entry",
                "detail": "Apna rajya, zila, tehsil, khasra number aur fasal (dhan, gehu, sarson aadi) select karein."
            },
            {
                "step": "Step 3: Premium Payment",
                "detail": "Calculated mamooli premium amount (jaise ₹300-₹500) online debit card/UPI se pay karein."
            },
            {
                "step": "Step 4: Insurance Policy Receipt",
                "detail": "Policy receipt download karein jisme Insurance Company ka naam aur policy number hota hai."
            }
        ],
        "status_check_steps": [
            "pmfby.gov.in par 'Application Status' par click karein, Application/Receipt Number dalein aur check karein."
        ],
        "faqs": [
            {
                "q": "Nuksan hone par kitne samay mein suchit karna hota hai?",
                "a": "Prakritik aapda aane ke 72 ghante ke andar portal par, Crop Insurance App par ya toll-free number 14447 par inform karna anivarya hota hai."
            }
        ],
        "helpline": {
            "phone": "14447 (National PMFBY Kisan Helpline)",
            "email": "help.agri-insurance@gov.in",
            "hours": "24x7 All Language Support"
        },
        "apply_url": "https://pmfby.gov.in/",
        "status_url": "https://pmfby.gov.in/",
        "guidelines_pdf": "https://pmfby.gov.in/",
        "ministry_url": "https://agricoop.nic.in/"
    },

    "pm-mudra-yojana": {
        "id": "pm-mudra-yojana",
        "full_title": "Pradhan Mantri MUDRA Yojana (PMMY)",
        "hindi_title": "प्रधानमंत्री मुद्रा योजना (स्वरोजगार एवं व्यापार ऋण)",
        "tagline": "Naye Vyapar Ya Vyapar Vistaar Hetu Bina Guarantee Ke ₹20 Lakh Tak Ka Collateral-Free Business Loan",
        "ministry": "Ministry of Finance & Small Industries Development Bank of India (SIDBI)",
        "launch_year": "2015 (Limit Increased to ₹20 Lakh in 2024-2026)",
        "budget_allocation": "₹4.5+ Lakh Crore Annual Disbursal",
        "category": "employment",
        "badge": "Loan up to ₹20 Lakh",
        "stipend": "Collateral-Free Loan: Shishu (₹50k), Kishore (₹5L), Tarun (₹10L), Tarun Plus (₹20L)",
        "overview": "Pradhan Mantri MUDRA Yojana (PMMY) desh ke micro aur small business enterprises, chote dukaandaron, vyapariyon, manufacturing units, service providers aur naya startup shuru karne wale yuvaon ko bina kisi guarantee (collateral-free) ke aasan sharton par bank loan uplabdh karati hai. Naye niyam ke anusar ab mudra loan ki limit badhakar ₹20 Lakh tak kar di gayi hai.",
        "key_benefits": [
            "Bina Kisi Guarantee Ke Loan: Kisi zameen, property ya FD ko girvi rakhne ki zaroorat nahi hoti.",
            "4 Aasan Categories: Shishu (Up to ₹50,000), Kishore (₹50,000 to ₹5 Lakh), Tarun (₹5 Lakh to ₹10 Lakh), aur Tarun Plus (₹10 Lakh to ₹20 Lakh).",
            "Mudra Debit Card: Overdraft suvidha ke sath Mudra Card milta hai jisse vyapari cash nikaal sakte hain aur zaroorat ke anusar byaj lagta hai.",
            "Zero Processing Fee: Shishu aur Kishore category ke loans par koi processing fee nahi lagti.",
            "Mahila Udhyamiyo Ko Vishesh Chhoot: Women entrepreneurs ke liye byaj dar mein 0.25% ki atirikt chhoot."
        ],
        "eligibility_criteria": [
            "Bharat ka nagrik hona aur aayu 18 varsh ya usse adhik hona.",
            "Vyapar, dukan, manufacturing, transport, service, agriculture-allied (doodh, poultry) ka naya startup ya chalta hua vyapar hona.",
            "Kissi bhi bank ya financial institution se pehle se defaulter nahi hona chahiye."
        ],
        "documents_required": [
            "Aadhaar Card & PAN Card",
            "Vyapar ka Praman (Udyam Aadhar / GST Number / Trade License)",
            "Pichle 6 mahine ka Bank Statement",
            "Project Report / Business Quotation (Kitna loan chahiye aur kya samaan khareedna hai)",
            "Passport Size Photograph"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Udyamimitra Portal Registration",
                "detail": "udyamimitra.in ya janSamarth portal (jansamarth.in) par jayein aur 'Apply for Mudra Loan' select karein."
            },
            {
                "step": "Step 2: Business & Personal Details",
                "detail": "Apni vyaktigat jankari, vyapar ka naam, category (Shishu/Kishore/Tarun) aur required loan amount bharein."
            },
            {
                "step": "Step 3: Document Upload & Bank Selection",
                "detail": "Aadhaar, PAN aur bank statement upload karein aur preferred bank branch select karein."
            },
            {
                "step": "Step 4: Verification & In-Principle Approval",
                "detail": "Portal se Digital In-Principle Approval letter milta hai jise lekar branch mein documents verify karwayein aur loan paayein."
            }
        ],
        "status_check_steps": [
            "jansamarth.in ya udyamimitra.in par login karein aur Application Tracker check karein."
        ],
        "faqs": [
            {
                "q": "Kya naya business shuru karne ke liye bhi Mudra loan milta hai?",
                "a": "Haan! Naye vyapar ke liye 'Shishu' ya 'Kishore' category mein project quotation ke aadhar par aasan loan milta hai."
            }
        ],
        "helpline": {
            "phone": "1800-180-1111 / 1800-11-0001 (National Mudra Helpline)",
            "email": "help@mudra.org.in",
            "hours": "Monday to Saturday, 9:30 AM to 5:30 PM"
        },
        "apply_url": "https://www.jansamarth.in/",
        "status_url": "https://www.mudra.org.in/",
        "guidelines_pdf": "https://www.mudra.org.in/",
        "ministry_url": "https://financialservices.gov.in/"
    },

    "pm-ujjwala-yojana-2": {
        "id": "pm-ujjwala-yojana-2",
        "full_title": "Pradhan Mantri Ujjwala Yojana 2.0 (Free LPG Connection)",
        "hindi_title": "प्रधानमंत्री उज्ज्वला योजना 2.0 (मुफ्त गैस कनेक्शन)",
        "tagline": "Desh Ki Garib Mahilaon Ko Nishulk Gas Connection, Pehla Bhara Hua Cylinder Aur Chulha",
        "ministry": "Ministry of Petroleum and Natural Gas (MoPNG)",
        "launch_year": "2016 (Ujjwala 2.0 Active 2026-2027)",
        "budget_allocation": "Centrally Sponsored Scheme",
        "category": "women",
        "badge": "Free LPG Connection",
        "stipend": "100% Free Gas Cylinder + Hotplate Stove + ₹300 Direct Cylinder Subsidy",
        "overview": "Pradhan Mantri Ujjwala Yojana 2.0 desh ki garib mahilaon ko dhuen-mukt swasth jeevan pradan karne ke liye kendra sarkar ki yojana hai jisme garib parivaron ki mahilaon ke naam par bilkul muft LPG connection diya jata hai. Isme connection charge, suraksha deposit, pehla bhara hua cylinder aur gas chulha (hotplate) sabhi sarkar dwara nishulk diya jata hai aur har cylinder refill par ₹300 ki direct DBT subsidy milti hai.",
        "key_benefits": [
            "100% Free LPG Connection: Security deposit aur pipeline fitting ka ₹1 bhi nahi lagta.",
            "Pehla Bhara Hua Cylinder Free: First refill cylinder 14.2 kg bilkul muft.",
            "Nishulk Double Burner Gas Chulha: ISI-mark gas stove muft diya jata hai.",
            "Har Cylinder Refill Par ₹300 Subsidy: Labharthiyon ke bank khate mein har cylinder par ₹300 ki direct central subsidy transfer hoti hai.",
            "Pravasi Shramikon Ko Ration Card Ki Shart Se Chhoot: Migrant workers bina ration card ke matra self-declaration se connection le sakte hain."
        ],
        "eligibility_criteria": [
            "Aavedak kewal vyask mahila (Adult Woman, aayu 18+) honi chahiye.",
            "Ghar mein kisi anya sadasya ke naam par pehle se koi LPG connection nahi hona chahiye.",
            "SC, ST, Pradhan Mantri Awas Yojana Gramin labharthi, Antyodaya Anna Yojana (AAY), ya BPL parivar se taluk rakhti hon."
        ],
        "documents_required": [
            "Aadhaar Card (Aavedak mahila ka aur sabhi adult family members ka)",
            "Ration Card (Jisme parivar ke sadasyon ke naam darj hon)",
            "Bank Passbook (DBT-enabled bank account jisme subsidy aayegi)",
            "Passport Size Photograph"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Agency Selection & Online Application",
                "detail": "pmuy.gov.in portal par jayein aur Indane, Bharat Gas ya HP Gas mein se kisi ek agency ko select karein."
            },
            {
                "step": "Step 2: KYC & Details Entry",
                "detail": "Apna Aadhaar number dalein aur parivar ke sadasyon ki jankari, bank account aur mobile number enter karein."
            },
            {
                "step": "Step 3: Document Verification by Distributor",
                "detail": "Application number lekar kareebi gas agency distributor ke paas jayein aur documents physically verify karwayein."
            },
            {
                "step": "Step 4: Free Cylinder & Stove Handover",
                "detail": "Verification hote hi agency se free bhara hua cylinder, regulator aur gas stove deliver ho jayega."
            }
        ],
        "status_check_steps": [
            "pmuy.gov.in portal par 'Check Status' par click karke Application Reference Number darj karein."
        ],
        "faqs": [
            {
                "q": "Kya rented house mein rehne wale bhi Ujjwala 2.0 ka labh le sakte hain?",
                "a": "Haan! Ujjwala 2.0 mein pravasi aur kiraye par rehne wale parivaron ke liye address proof ke roop mein self-declaration manaya gaya hai."
            }
        ],
        "helpline": {
            "phone": "1800-266-6696 / 1906 (24x7 LPG Emergency & Ujjwala Helpline)",
            "email": "feedback-pmuy@gov.in",
            "hours": "24x7 Emergency & Customer Support"
        },
        "apply_url": "https://www.pmuy.gov.in/ujjwala2.html",
        "status_url": "https://www.pmuy.gov.in/",
        "guidelines_pdf": "https://www.pmuy.gov.in/",
        "ministry_url": "https://mopng.gov.in/"
    },

    "up-saksham-scholarship": {
        "id": "up-saksham-scholarship",
        "full_title": "UP Scholarship & Fee Reimbursement Online Portal (Saksham UP)",
        "hindi_title": "यूपी स्कॉलरशिप एवं शुल्क प्रतिपूर्ति पोर्टल (सक्षम)",
        "tagline": "Uttar Pradesh Ke 9th, 10th, 11th, 12th, ITI, Polytechnic, UG Aur PG Chhatron Ko Poori Fees Vapasi",
        "ministry": "Social Welfare Department, Government of Uttar Pradesh",
        "launch_year": "State Scheme (Annual Session 2026-2027)",
        "budget_allocation": "₹4,500+ Crore for 50 Lakh Students",
        "category": "student",
        "badge": "UP State Scholarship",
        "stipend": "100% Course Fee Reimbursement + Annual Maintenance Allowance up to ₹50,000",
        "overview": "Uttar Pradesh Sarkar ki Saksham Scholarship scheme rajya ke sabhi varg (General, OBC, SC, ST aur Minority) ke garib aur madhyam-vargiya chhatra-chhatraon ke liye hai jo Pre-Matric (9th-10th), Post-Matric Inter (11th-12th) aur Post-Matric Other Than Inter (Polytechnic, ITI, B.Tech, Diploma, BA, B.Sc, B.Com, B.Ed, MBBS aadi) mein padhai kar rahe hain. Isme college ki poori tuition fees sarkar dwara wapas ki jaati hai aur annual scholarship di jaati hai.",
        "key_benefits": [
            "100% College Tuition Fee Reimbursement: B.Tech, Medical ya Degree college ki lakho rupaye ki fee wapas.",
            "Pre-Matric & Post-Matric Allowance: Monthly maintenance stipend jo seedhe bank account mein DBT dwara aati hai.",
            "DigiLocker & Aadhaar Auto-Verification: Dastavez fake hone ka khatra nahi, digital authentication.",
            "Renewal Candidate Aasan Portal: Dusre ya teesre varsh ke students ke liye matra 2 minute mein renewal submission."
        ],
        "eligibility_criteria": [
            "Uttar Pradesh ka mool niwasi (Domicile) hona anivarya hai.",
            "Shaikshik Yogyata: UP Board, CBSE, ICSE ya recognized university ke regular enrolled student hon.",
            "Family Income Limits: SC/ST ke liye vaarshik aay ₹2,50,000 tak; General, OBC aur Minority ke liye ₹2,00,000 tak.",
            "Pichli class mein pass hona anivarya hai."
        ],
        "documents_required": [
            "Aadhaar Card (Aadhaar authentication anivarya)",
            "DigiLocker account",
            "Aay Praman Patra (Income Certificate with online verification code)",
            "Jati Praman Patra (Caste Certificate)",
            "Niwas Praman Patra (Domicile Certificate)",
            "Current Year College Fee Receipt & Student ID",
            "Pichli Class ki Marksheet",
            "Bank Passbook (NPCI mapped Aadhaar DBT-active)"
        ],
        "step_by_step_apply": [
            {
                "step": "Step 1: Student Registration",
                "detail": "scholarship.up.gov.in portal par jayein, 'Student Corner' -> 'Registration' par click karein aur apna course category chunein."
            },
            {
                "step": "Step 2: DigiLocker Verification & Form Fill",
                "detail": "DigiLocker se login karke Aadhaar data fetch karein. Apni fee receipt, high school roll number aur income certificate details enter karein."
            },
            {
                "step": "Step 3: College Level Hardcopy Submission",
                "detail": "Final submit karne ke baad 'Sanstha Hetu Print' nikaalein aur sabhi documents ke sath college mein jama karein."
            },
            {
                "step": "Step 4: District Social Welfare Approval & Payment",
                "detail": "Institute forward karega, fir District Welfare Officer verify karega aur PFMS ke madhyam se rashi account mein bhej di jayegi."
            }
        ],
        "status_check_steps": [
            "scholarship.up.gov.in par 'Status' menu mein jakar Application Year chunein, Registration Number aur DOB enter karein."
        ],
        "faqs": [
            {
                "q": "Scholarship ka paisa kis mahine mein aata hai?",
                "a": "UP Scholarship ka paisa aamtaur par 26 January aur 31 March ke beech DBT ke madhyam se bank khate mein transfer hota hai."
            }
        ],
        "helpline": {
            "phone": "Toll-Free: 14417 / SC Helpline: 9627444444 / OBC: 1800-180-5131",
            "email": "upscholarshiphelp@gmail.com",
            "hours": "Monday to Friday, 10:00 AM to 5:00 PM"
        },
        "apply_url": "https://scholarship.up.gov.in/",
        "status_url": "https://scholarship.up.gov.in/",
        "guidelines_pdf": "https://scholarship.up.gov.in/",
        "ministry_url": "https://socialwelfareup.upsdc.gov.in/"
    }
}

with open(os.path.join("data", "schemes_deep_data.json"), "w", encoding="utf-8") as f:
    json.dump(DEEP_SCHEMES, f, indent=2, ensure_ascii=False)

print(f"[OK] Generated data/schemes_deep_data.json with {len(DEEP_SCHEMES)} exhaustive deep schemes.")
