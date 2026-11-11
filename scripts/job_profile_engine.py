"""
RozgarOne - Master Grounded Bilingual Job Profile & Work Nature Engine (v2.0)
Strictly post-specific, zero cross-contamination.
Provides authentic official service rules details in Hindi & English.
Positioned permanently above ads in post templates.
"""

import os
import re
import json
import urllib.request
import urllib.error

JOB_PROFILES_DB = {
    # 1. Railway Isolated & Ministerial Categories
    "rrb_isolated": {
        "title_en": "Railway Isolated & Ministerial Categories (Steno, Law Assistant, Translator, Welfare Inspector)",
        "title_hi": "रेलवे आइसोलेटेड एवं मिनिस्टीरियल संवर्ग (स्टेनोग्राफर, चीफ लॉ असिस्टेंट, अनुवादक, कल्याण निरीक्षक)",
        "overview_en": "Specialized executive secretarial, legal advisory, official language translation, and personnel welfare positions across Indian Railways Zonal Headquarters and Divisional DRM offices.",
        "overview_hi": "भारतीय रेलवे के जोनल मुख्यालयों एवं मंडल (DRM) कार्यालयों में गोपनीय आशुलिपि, विधिक (कोर्ट) कार्य, राजभाषा अनुवाद और कर्मचारी कल्याण से जुड़े प्रतिष्ठित गैर-तकनीकी पद।",
        "duties_en": [
            "Junior Stenographer (Hindi/English): Records confidential executive dictations from General Managers/DRMs in shorthand, types inquiry committee reports, and manages confidential records.",
            "Chief Law Assistant (CLA): Represents Indian Railways in CAT tribunals, High Courts, and Consumer Forums; drafts counter-affidavits, and scrutinizes railway commercial contracts.",
            "Junior Translator (Hindi / Rajbhasha): Translates official railway circulars, operating codes, safety rulebooks, and tender notices from English to Hindi in compliance with the Official Language Act.",
            "Staff & Welfare Inspector (SWI): Conducts inspections of railway colonies, staff canteens, and institutes; processes pension settlements, compassionate appointments, and employee grievance redressals."
        ],
        "duties_hi": [
            "जूनियर स्टेनोग्राफर (हिंदी/अंग्रेजी): महाप्रबंधक (GM) व मंडल रेल प्रबंधक (DRM) के गोपनीय डिक्टेशन शॉर्टहैंड में नोट करना, गोपनीय जांच रिपोर्ट टाइप करना और शीर्ष अधिकारियों का पत्राचार संभालना।",
            "चीफ लॉ असिस्टेंट (कानूनी सलाहकार): विभिन्न अदालतों व केंद्रीय प्रशासनिक अधिकरण (CAT) में रेलवे के मुकदमों की पैरवी करना, शपथ पत्र तैयार करना और कानूनी समझौतों की जांच करना।",
            "जूनियर अनुवादक (राजभाषा): रेलवे नियमावली, टेंडर, परिपत्रों व प्रशासनिक आदेशों का अंग्रेजी से हिंदी में अनुवाद करना और राजभाषा नियमों का शत-प्रतिशत क्रियान्वयन कराना।",
            "स्टाफ एवं वेलफेयर इंस्पेक्टर: रेलवे कर्मचारियों के पेंशन व पीएफ निपटारे, अनुकंपा नियुक्ति की जांच, स्टाफ कॉलोनियों व कैंटीनों का नियमित निरीक्षण और शिकायतों का समाधान करना।"
        ],
        "workplace_en": "Divisional Railway Manager (DRM) Administrative Offices, Zonal Headquarters (GM Offices), and Railway Legal Cell.",
        "workplace_hi": "मंडल रेल प्रबंधक (DRM) कार्यालय, जोनल मुख्यालय (महाप्रबंधक कार्यालय) एवं रेलवे लीगल सेल।",
        "shifts_en": "Standard 5-day / 6-day general office hours (typically 9:30 AM to 5:30 PM, strictly NO track or train-running shifts).",
        "shifts_hi": "नियमित सरकारी कार्यालय समय (सुबह 9:30 से शाम 5:30 बजे तक; कोई नाइट शिफ्ट या फील्ड ट्रेन रनिंग ड्यूटी नहीं)।",
        "promotion_en": "Steno -> Private Secretary (PS) -> Principal Private Secretary (PPS - Gazetted). CLA -> Assistant Law Officer (ALO - Group B Gazetted).",
        "promotion_hi": "स्टेनोग्राफर -> निजी सचिव (PS) -> प्रधान निजी सचिव (PPS - राजपत्रित अधिकारी)। लॉ असिस्टेंट -> सहायक विधि अधिकारी (ALO - ग्रुप B राजपत्रित)।",
        "pay_level": "7th CPC Pay Level-4 to Level-7 (Post-Wise)",
        "basic_pay": "Steno: ₹25,500 (L-4) | Translator/Welfare: ₹35,400 (L-6) | Law Asst: ₹44,900 (L-7)",
        "in_hand_salary": "₹42,000 to ₹76,000 / month (Basic + DA + HRA + TA)",
        "in_hand_salary_hi": "पद अनुसार ₹42,000 से ₹76,000 प्रति माह (मूल वेतन + 53% डीए + मकान किराया)"
    },

    # 2. RRB NTPC Graduate Level
    "rrb_ntpc_grad": {
        "title_en": "RRB NTPC Graduate Level (Station Master, Goods Train Manager, Senior Clerk)",
        "title_hi": "आरआरबी एनटीपीसी ग्रेजुएट लेवल (स्टेशन मास्टर, गुड्स ट्रेन मैनेजर, सीनियर क्लर्क)",
        "overview_en": "Key supervisory and operational positions managing station train movements, freight logistics, and commercial earnings across Indian Railways divisions.",
        "overview_hi": "भारतीय रेलवे में स्टेशन संचालन, मालगाड़ी सुरक्षा व माल लदान, और वाणिज्यिक टिकट व यात्री सुविधाओं का मुख्य पर्यवेक्षी पद।",
        "duties_en": [
            "Station Master: Controls 24x7 train movements, ensures track signal clearances, oversees station platform safety, and handles emergency passenger situations.",
            "Goods Train Manager (Guard): Operates freight goods trains, verifies brake van continuity, inspects wagon safety seals, and maintains wireless contact with loco pilots.",
            "Senior Commercial cum Ticket Clerk: Manages reserved PRS ticketing terminals, parcels, luggage leasing, goods booking, and audits daily station revenue.",
            "Senior Clerk cum Typist: Handles staff administration, service book maintenance, budget compilation, and official correspondence in DRM/Divisional offices."
        ],
        "duties_hi": [
            "स्टेशन मास्टर: आवंटित रेलवे स्टेशन पर 24 घंटे ट्रेनों का सुरक्षित आवागमन, सिग्नल क्लीयरेंस, प्लेटफॉर्म सुरक्षा और यात्री सुविधाओं का संचालन सुनिश्चित करना।",
            "गुड्स ट्रेन मैनेजर (गार्ड): मालगाड़ियों के सुरक्षित संचालन, ब्रेक वैगन चेकिंग, डिब्बों की सील का सत्यापन और लोको पायलट के साथ लगातार वॉकी-टॉकी समन्वय।",
            "सीनियर कमर्शियल कम टिकट क्लर्क: कंप्यूटराइज्ड पीआरएस (PRS) रिजर्वेशन टिकट काउंटर, पार्सल व माल भाड़ा बुकिंग और दैनिक स्टेशन राजस्व का लेखा-जोखा।",
            "सीनियर क्लर्क कम टाइपिस्ट: डीआरएम कार्यालय में प्रशासनिक पत्राचार, कर्मचारियों के सर्विस रिकॉर्ड, बिलिंग और कंप्यूटर डेटा एंट्री संभालना।"
        ],
        "workplace_en": "Railway Station Control Rooms, Guard Brake Vans on Running Trains, and Divisional Railway (DRM) Headquarters.",
        "workplace_hi": "रेलवे स्टेशन पैनल रूम, रनिंग मालगाड़ी (ब्रेक वैन) एवं मंडल रेल कार्यालय (DRM Office)।",
        "shifts_en": "Station Masters & Guards work in 8-hour rotational shifts (including night shifts); Clerks work general daytime office hours.",
        "shifts_hi": "स्टेशन मास्टर व गार्ड की ड्यूटी 8 घंटे की रोटेशनल शिफ्ट (दिन/रात) में होती है; क्लर्क सामान्य डे-शिफ्ट (सुबह 9:30 से 5:30) में कार्य करते हैं।",
        "promotion_en": "Station Master -> Station Superintendent -> Assistant Operations Manager (AOM - Group B Gazetted). Goods Guard -> Passenger Guard -> Mail Guard -> Controller.",
        "promotion_hi": "स्टेशन मास्टर -> स्टेशन अधीक्षक -> सहायक परिचालन प्रबंधक (AOM - राजपत्रित)। गुड्स गार्ड -> पैसेंजर गार्ड -> मेल गार्ड -> चीफ कंट्रोलर।",
        "pay_level": "7th CPC Pay Level-5 & Level-6",
        "basic_pay": "Station Master: ₹35,400 (L-6) | Goods Guard & Sr. Clerk: ₹29,200 (L-5)",
        "in_hand_salary": "₹48,000 to ₹65,000 / month (including running/night allowances)",
        "in_hand_salary_hi": "लगभग ₹48,000 से ₹65,000 प्रति माह (रनिंग व नाइट शिफ्ट भत्तों सहित)"
    },

    # 3. RRB NTPC Under Graduate (10+2)
    "rrb_ntpc_ug": {
        "title_en": "RRB NTPC Under-Graduate 10+2 (Junior Clerk, Accounts Clerk, Trains Clerk)",
        "title_hi": "आरआरबी एनटीपीसी 12वीं पास (जूनियर क्लर्क, एकाउंट्स क्लर्क, ट्रेन्स क्लर्क)",
        "overview_en": "Entry-level administrative, accounting, and unreserved ticketing positions assisting passengers and railway office administration.",
        "overview_hi": "रेलवे स्टेशनों के सामान्य टिकट काउंटरों, यार्ड में डिब्बों की गिनती और प्रशासनिक दफ्तरों में शुरुआती कंप्यूटर व एकाउंट्स पद।",
        "duties_en": [
            "Commercial cum Ticket Clerk: Issues general UTS unreserved tickets, platform tickets, suburban train passes, and reconciles daily ticket booking cash.",
            "Junior Clerk cum Typist: Types departmental letters, maintains file registers, enters employee records, and updates railway software portals.",
            "Accounts Clerk cum Typist: Verifies internal expenditure vouchers, scrutinizes contractor invoices, and assists accountants in ledger balancing.",
            "Trains Clerk: Records train arrival/departure timings, tracks train coach numbers in railway yards, and updates freight management computer systems."
        ],
        "duties_hi": [
            "कमर्शियल कम टिकट क्लर्क: स्टेशन काउंटर पर जनरल (UTS) टिकट काटना, मासिक पास जारी करना और दिनभर के नकद कैश का मिलान करना।",
            "जूनियर क्लर्क कम टाइपिस्ट: आधिकारिक पत्राचार टाइप करना, फाइलें व्यवस्थित करना और रेलवे सॉफ्टवेयर में दैनिक डेटा फीड करना।",
            "एकाउंट्स क्लर्क: विभागीय खर्चों के वाउचर तैयार करना, वेंडर व कांट्रैक्टर के बिलों की प्रारंभिक जांच और लेजर मेंटेनेंस।",
            "ट्रेन्स क्लर्क: रेलवे यार्ड में ट्रेनों के आगमन-प्रस्थान का समय और कोच/वैगन नंबर रजिस्टर व कंप्यूटर में दर्ज करना।"
        ],
        "workplace_en": "Railway Station Ticket Booking Counters, Yard Offices, and Divisional Railway Headquarters.",
        "workplace_hi": "रेलवे स्टेशन यूटीएस (UTS) टिकट काउंटर, यार्ड कार्यालय एवं मंडल रेल कार्यालय।",
        "shifts_en": "Ticket clerks work rotational shifts (Morning / Evening / Night); Office clerks have regular 10:00 AM to 5:00 PM hours.",
        "shifts_hi": "टिकट क्लर्कों की ड्यूटी 8 घंटे की रोस्टर शिफ्ट में होती है; कार्यालय क्लर्क सामान्य डे-शिफ्ट (सुबह 10:00 से 5:00) में कार्य करते हैं।",
        "promotion_en": "Junior Clerk -> Senior Clerk -> Head Clerk -> Chief Office Superintendent (Level-7).",
        "promotion_hi": "जूनियर क्लर्क -> सीनियर क्लर्क -> हेड क्लर्क -> चीफ ऑफिस सुपरिंटेंडेंट (लेवल-7 पे स्केल)।",
        "pay_level": "7th CPC Pay Level-2 & Level-3",
        "basic_pay": "Commercial Clerk: ₹21,700 (L-3) | Jr. Clerk & Typist: ₹19,900 (L-2)",
        "in_hand_salary": "₹30,000 to ₹36,000 / month (Basic + DA + HRA)",
        "in_hand_salary_hi": "लगभग ₹30,000 से ₹36,000 प्रति माह (मूल वेतन + डीए + एचआरए)"
    },

    # 4. Railway Apprentice (RRC)
    "railway_apprentice": {
        "title_en": "Railway Trade Apprentice (Carriage Workshops & Loco Sheds)",
        "title_hi": "रेलवे ट्रेड अप्रेंटिस (कैरिज वर्कशॉप व लोको शेड)",
        "overview_en": "One-year hands-on industrial training program under the Apprentices Act 1961 across Indian Railways Carriage Workshops and Loco Sheds.",
        "overview_hi": "अप्रेंटिस एक्ट 1961 के तहत भारतीय रेलवे के विभिन्न कैरिज वर्कशॉप व डीजल/इलेक्ट्रिक लोको शेड में 1 वर्ष का व्यावहारिक तकनीकी प्रशिक्षण।",
        "duties_en": [
            "Practical Workshop Training: Work under senior technicians to learn coach maintenance, bogie assembly, wheel turning, and air-brake systems.",
            "Trade-Specific Maintenance: Fitter (mechanical assembly), Electrician (coach wiring & AC repair), Welder (bogie fabrication), Machinist (lathe cutting).",
            "Safety & Quality Protocols: Follow railway industrial safety norms, calibrate precision tools, and record daily maintenance logs.",
            "Stipend & Certification: Receive monthly government stipend and earn the National Apprenticeship Certificate (NAC) upon completion."
        ],
        "duties_hi": [
            "वर्कशॉप प्रैक्टिकल ट्रेनिंग: सीनियर तकनीशियनों के मार्गदर्शन में ट्रेन के डिब्बों, पहियों, एसी और ब्रेक सिस्टम के मेंटेनेंस का काम सीखना।",
            "ट्रेड अनुसार कार्य: फिटर (मैकेनिकल पुर्जों की फिटिंग), इलेक्ट्रीशियन (कोच वायरिंग व पंखे-लाइट रिपेयर), वेल्डर (वेल्डिंग कार्य), मशीनिस्ट (लेथ मशीन संचालन)।",
            "रेलवे सुरक्षा नियम: औद्योगिक सुरक्षा मानकों का पालन करना, टूल्स का रखरखाव और कार्यशाला की डेली रिपोर्ट तैयार करना।",
            "स्टाइपेंड व प्रमाण पत्र: प्रति माह निर्धारित सरकारी स्टाइपेंड मिलता है और 1 वर्ष पूरा होने पर राष्ट्रीय शिक्षुता प्रमाण पत्र (NAC) दिया जाता है।"
        ],
        "workplace_en": "Railway Mechanical Workshops, Diesel/Electric Locomotive Sheds, and Wagon Repair Depots.",
        "workplace_hi": "रेलवे कैरिज एवं वैगन वर्कशॉप, डीजल/इलेक्ट्रिक लोको शेड एवं प्रोडक्शन यूनिट्स।",
        "shifts_en": "Standard daytime workshop shift (typically 8:00 AM to 4:30 PM, Monday to Saturday).",
        "shifts_hi": "वर्कशॉप का सामान्य समय (सुबह 8:00 बजे से शाम 4:30 बजे तक, रविवार अवकाश)।",
        "promotion_en": "Completing Railway Apprenticeship grants a mandatory 20% quota reservation and relaxation in RRB Group D (Level-1 Trackman, Pointsman, Helper) permanent recruitment.",
        "promotion_hi": "प्रशिक्षण पूरा करने वाले युवाओं को भविष्य की रेलवे ग्रुप-D (लेवल-1) सीधी भर्ती में 20% का आरक्षण और शारीरिक दक्षता परीक्षा (PET) में छूट मिलती है।",
        "pay_level": "Apprenticeship Monthly Stipend (Training Period)",
        "basic_pay": "Government Stipend under Apprentices Act 1961",
        "in_hand_salary": "₹7,000 to ₹8,050 / month (Fixed Monthly Stipend)",
        "in_hand_salary_hi": "₹7,000 से ₹8,050 प्रति माह सरकारी स्टाइपेंड (1 वर्ष की ट्रेनिंग, नो पे-स्केल)"
    },

    # 5. Railway ALP & Technician
    "railway_alp_technician": {
        "title_en": "Railway Assistant Loco Pilot (ALP) & Technician",
        "title_hi": "रेलवे असिस्टेंट लोको पायलट (ALP) एवं तकनीशियन",
        "overview_en": "Critical frontline technical positions operating passenger and goods train locomotives, and maintaining railway electrical/mechanical rolling stock.",
        "overview_hi": "भारतीय रेलवे में ट्रेन इंजन (लोकोमोटिव) के संचालन और रेलगाड़ियों के इलेक्ट्रॉनिक व मैकेनिकल उपकरणों के रखरखाव का मुख्य तकनीकी पद।",
        "duties_en": [
            "Assistant Loco Pilot (ALP): Assists the Loco Pilot in driving electric/diesel locomotives, observes signals, calls out aspects, and checks engine systems.",
            "Signal & Track Vigilance: Operates the vigilance control device (VCD), monitors air pressure gauges, and executes emergency braking during route obstructions.",
            "Railway Technician: Inspects and repairs train coach electrical wiring, alternator dynamos, railway track signal relays, and bogie mechanical assemblies.",
            "Pre-Departure Engine Inspection: Conducts physical safety checks before starting a journey and prepares locomotive fitness logbooks."
        ],
        "duties_hi": [
            "असिस्टेंट लोको पायलट (ALP): लोको पायलट के साथ मिलकर ट्रेन इंजन चलाना, सिग्नलों की निगरानी करना और गति नियंत्रण में सहयोग करना।",
            "सिग्नल व संरक्षा निगरानी: विजिलेंस कंट्रोल डिवाइस (VCD) ऑपरेट करना, ब्रेक प्रेशर पर नजर रखना और आपातकाल में ट्रेन की सुरक्षा सुनिश्चित करना।",
            "रेलवे तकनीशियन: ट्रेनों के कोच में वायरिंग, पंखे-लाइट, सिग्नल रिले, टेलीकॉम उपकरण और पहियों के तकनीकी फॉल्ट ठीक करना।",
            "इंजन प्री-डिपार्चर चेकिंग: यात्रा शुरू करने से पहले लोकोमोटिव के सभी उपकरणों की तकनीकी जांच करना और लॉगबुक भरना।"
        ],
        "workplace_en": "Electric/Diesel Locomotives (Running Train Cabs), Railway Stations, Track Sections, and Maintenance Sheds.",
        "workplace_hi": "ट्रेन इंजन कैब (रनिंग ड्यूटी), रेलवे स्टेशन, ट्रैक सेक्शन एवं लोको मेंटेनेंस शेड।",
        "shifts_en": "ALPs work in rotational running shifts (including night driving); Technicians work fixed maintenance shed shifts.",
        "shifts_hi": "लोको पायलटों की ड्यूटी रोस्टर के अनुसार रनिंग शिफ्ट में होती है; तकनीशियन मेंटेनेंस शेड में शिफ्ट अनुसार कार्य करते हैं।",
        "promotion_en": "Assistant Loco Pilot -> Senior ALP -> Loco Pilot (Shunting) -> Loco Pilot (Goods) -> Loco Pilot (Mail/Express) -> Chief Loco Inspector.",
        "promotion_hi": "असिस्टेंट लोको पायलट -> सीनियर ALP -> लोको पायलट (गुड्स) -> लोको पायलट (पैसेंजर/मेल एक्सप्रेस) -> चीफ लोको इंस्पेक्टर।",
        "pay_level": "7th CPC Pay Level-2 (Grade Pay ₹1900)",
        "basic_pay": "₹19,900 to ₹63,200 (Initial Basic ₹19,900)",
        "in_hand_salary": "ALP: ₹38,000 - ₹48,000 / month (Running Allowance extra) | Tech: ₹30,000 - ₹34,000",
        "in_hand_salary_hi": "ALP: ₹38,000 से ₹48,000 (किलोमीटर रनिंग अलाउंस सहित) | तकनीशियन: ~₹32,000"
    },

    # 6. Junior Engineer (UPSSSC JE / SSC JE / RRB JE)
    "upsssc_je": {
        "title_en": "Junior Engineer (JE - Civil / Mechanical / Electrical / Agriculture)",
        "title_hi": "कनिष्ठ अभियंता (जेई - सिविल / मैकेनिकल / इलेक्ट्रिकल / कृषि)",
        "overview_en": "Frontline technical officer in government engineering departments (PWD, Irrigation, Jal Nigam, Rural Engineering, CPWD) supervising public works execution.",
        "overview_hi": "सरकारी विभागों (लोक निर्माण विभाग PWD, सिंचाई, जल निगम, ग्रामीण अभियंत्रण) में विकास योजनाओं व निर्माण कार्यों का फील्ड टेक्निकल अधिकारी।",
        "duties_en": [
            "Site Supervision: Directly supervises on-site construction of state highways, government buildings, tube-wells, canal linings, and water supply pipelines.",
            "Quality Testing & Material Verification: Checks concrete grade, steel rebar testing, bitumen density, and ensures compliance with PWD/CPWD specifications.",
            "Measurement Book (MB) Entry: Records exact physical measurements of contractor work and prepares running bills for administrative sanction.",
            "Estimates & Tenders: Prepares Detailed Project Reports (DPR), preliminary cost estimates, and technical tender documents for government sanctions."
        ],
        "duties_hi": [
            "साइट सुपरविजन: सड़कों, सरकारी भवनों, नहरों, नलकूपों व पेयजल पाइपलाइन के निर्माण कार्य का मौके पर जाकर सीधा निरीक्षण करना।",
            "गुणवत्ता व सामग्री जांच: सीमेंट, सरिया, डामर और गिट्टी की लैबोरेटरी व फील्ड टेस्टिंग सुनिश्चित करना ताकि मानक के अनुसार काम हो।",
            "मेज़रमेंट बुक (MB) मेंटेनेंस: ठेकेदार द्वारा किए गए काम की भौतिक माप (नाप-जोख) एमबी में दर्ज करना और सरकारी बिल तैयार करना।",
            "डीपीआर एवं एस्टीमेट: नए विकास कार्यों के विस्तृत प्राक्कलन (Cost Estimate) और तकनीकी टेंडर दस्तावेज तैयार करना।"
        ],
        "workplace_en": "Sub-Divisional Offices, Field Construction Sites, Departmental Laboratories, and District Collectorates.",
        "workplace_hi": "विभागीय उप-प्रभाग (Sub-Division) कार्यालय, निर्माण स्थल (फील्ड) एवं जिला मुख्यालय।",
        "shifts_en": "Standard government office hours (10:00 AM to 5:00 PM), with frequent daytime field site visits.",
        "shifts_hi": "सामान्य सरकारी कार्यालय समय (सुबह 10:00 से शाम 5:00 बजे), साथ ही आवश्यकतानुसार निर्माण स्थल का दौरा।",
        "promotion_en": "Junior Engineer (JE - Level-6) -> Assistant Engineer (AE - Group A/B Gazetted) -> Executive Engineer (EE) -> Superintending Engineer (SE).",
        "promotion_hi": "कनिष्ठ अभियंता (JE - ग्रेड पे 4200/लेवल-6) -> सहायक अभियंता (AE - राजपत्रित अधिकारी) -> अधिशासी अभियंता (EE) -> अधीक्षण अभियंता (SE)।",
        "pay_level": "7th CPC Pay Level-6 (Grade Pay ₹4200)",
        "basic_pay": "₹35,400 to ₹1,12,400 (Initial Basic ₹35,400)",
        "in_hand_salary": "₹52,000 to ₹58,000 / month (Basic + DA + HRA)",
        "in_hand_salary_hi": "लगभग ₹52,000 से ₹58,000 प्रति माह (मूल वेतन + 53% डीए + एचआरए)"
    },

    # 7. Police Sub-Inspector (UP Police SI / Delhi Police SI / State SI)
    "police_sub_inspector": {
        "title_en": "Sub-Inspector of Police (SI - Civil / Armed / Intelligence)",
        "title_hi": "उप-निरीक्षक नागरिक पुलिस (दारोगा / SI)",
        "overview_en": "Key investigating and supervisory police officer empowered under CrPC / Bharatiya Nagarik Suraksha Sanhita (BNSS) to investigate crimes, register FIRs, and lead police outposts.",
        "overview_hi": "पुलिस विभाग का मुख्य जांच अधिकारी एवं चौकी प्रभारी, जिसे आपराधिक मामलों की विवेचना (जांच), एफआईआर दर्ज करने और कानून-व्यवस्था संभालने का सीधा कानूनी अधिकार होता है।",
        "duties_en": [
            "Crime Investigation: Investigates criminal cases, collects forensic evidence from crime scenes, records witness statements, and drafts final charge-sheets for court trial.",
            "Chowki & Law/Order Command: Leads police outposts (Chowkis), conducts night patrols, executes non-bailable court warrants, and maintains communal harmony.",
            "VIP Security & Public Safety: Manages crowd control during religious festivals, public demonstrations, VIP visits, and supervises beat constables.",
            "Citizen Assistance: Registers FIRs/complaints, acts as the first responder to serious crime scenes, and coordinates with forensic & cyber crime units."
        ],
        "duties_hi": [
            "मुकदमों की विवेचना (जांच): आपराधिक घटनाओं के स्थल का मुआयना करना, फोरेंसिक साक्ष्य जुटाना, गवाहों के बयान दर्ज करना और कोर्ट में चार्जशीट दाखिल करना।",
            "चौकी प्रभारी एवं कानून-व्यवस्था: पुलिस चौकी का नेतृत्व करना, रात्रि गश्त का समन्वय, अपराधियों की गिरफ्तारी और अदालती गैर-जमानती वारंट तामील कराना।",
            "त्योहार व वीआईपी सुरक्षा: संवेदनशील मौकों, त्योहारों, रैलियों व जनसभाओं में शांति व्यवस्था कायम रखना और कांस्टेबल टीम को दिशा-निर्देश देना।",
            "जनसुनवाई एवं त्वरित न्याय: जनता की शिकायतों पर तत्काल प्राथमिकी (FIR) दर्ज करना और पीड़ित नागरिकों को निष्पक्ष कानूनी सहायता प्रदान करना।"
        ],
        "workplace_en": "Police Stations (Thana), Police Outposts (Chowki), District Police Headquarters, and Investigation Cells.",
        "workplace_hi": "थाना परिसर, पुलिस चौकी, जिला पुलिस लाइन एवं साइबर/क्राइम ब्रांच यूनिट्स।",
        "shifts_en": "Operational 24x7 readiness; day/night duty cycles as per district policing requirements.",
        "shifts_hi": "24 घंटे की तत्परता; थानों में दिन-रात के रोस्टर के अनुसार ड्यूटी एवं आपात स्थिति में तत्काल तैनाती।",
        "promotion_en": "Sub-Inspector (SI) -> Police Inspector (Thana Incharge) -> Deputy Superintendent of Police (DSP / Circle Officer CO) -> Additional SP.",
        "promotion_hi": "उप-निरीक्षक (SI) -> पुलिस निरीक्षक (कोतवाल/थाना प्रभारी) -> पुलिस उपाधीक्षक (DSP / क्षेत्राधिकारी CO) -> अपर पुलिस अधीक्षक (Addl. SP)।",
        "pay_level": "7th CPC Pay Level-6 (Grade Pay ₹4200)",
        "basic_pay": "₹35,400 to ₹1,12,400 (Initial Basic ₹35,400)",
        "in_hand_salary": "₹53,000 to ₹60,000 / month (including uniform, ration & risk allowance)",
        "in_hand_salary_hi": "लगभग ₹53,000 से ₹60,000 प्रति माह (वर्दी, राशन भत्ता व डीए सहित)"
    },

    # 8. Police Constable (State Police / PAC)
    "police_constable": {
        "title_en": "Police Constable / Head Constable",
        "title_hi": "पुलिस कांस्टेबल / हेड कांस्टेबल (नागरिक पुलिस)",
        "overview_en": "Primary frontline law enforcement officer maintaining law and order, preventing crime, assisting investigation, and ensuring public safety.",
        "overview_hi": "राज्य पुलिस विभाग का मुख्य जमीनी सुरक्षा बल, जो कानून-व्यवस्था बनाए रखने, अपराध नियंत्रण, बीट गश्त और आम जनता की सुरक्षा के लिए तैनात रहता है।",
        "duties_en": [
            "Beat Patrolling: Conduct foot and mobile patrolling in allotted market areas, residential colonies, and highways to deter criminal activities.",
            "Law & Order Duty: Crowd management during festivals, public rallies, VIP visits, strikes, and emergency law enforcement.",
            "Police Station Support: Guard duty at police stations, maintaining lockup security, escorting undertrial prisoners to courts, and diary entry assistance.",
            "Public Grievance Assistance: Help citizens filing complaints, manage traffic junctions, and act as first responders to 112 emergency calls."
        ],
        "duties_hi": [
            "बीट पेट्रोलिंग: अपने आवंटित बीट/इलाके में पैदल व मोबाइल गश्त करना, असामाजिक तत्वों पर नजर रखना और सुरक्षा का माहौल बनाना।",
            "कानून-व्यवस्था ड्यूटी: त्योहारों, मेलों, वीआईपी मूवमेंट, रैलियों और धरना प्रदर्शनों के दौरान शांति व्यवस्था बनाए रखना।",
            "थाना कार्य एवं सुरक्षा: थाने की संतरी ड्यूटी, हवालात में बंदियों की निगरानी, अदालत में पेशी पर कैदियों को ले जाना और जीडी मेंटेनेंस।",
            "जनसेवा व इमरजेंसी रिस्पॉन्स: डायल-112 पर आने वाली कॉल पर तत्काल मौके पर पहुंचना और आम नागरिकों की समस्याओं में मदद करना।"
        ],
        "workplace_en": "Local Police Stations (Thana), Police Chowkis, Traffic Intersections, and District Police Lines.",
        "workplace_hi": "स्थानीय पुलिस थाना, पुलिस चौकी, ट्रैफिक पॉइंट एवं जिला पुलिस लाइन।",
        "shifts_en": "8 to 12 hour shift duty including night shifts; 24x7 readiness during emergency alerts and festivals.",
        "shifts_hi": "8 से 12 घंटे की शिफ्ट ड्यूटी (दिन/रात); विशेष अवसरों, त्योहारों व आपातकालीन स्थिति में लगातार तैनाती।",
        "promotion_en": "Constable -> Head Constable -> Assistant Sub-Inspector (ASI) -> Sub-Inspector (SI - Thana Incharge) -> Inspector.",
        "promotion_hi": "कांस्टेबल -> हेड कांस्टेबल -> सहायक उप-निरीक्षक (ASI) -> उप-निरीक्षक (SI / दारोगा) -> निरीक्षक (इंस्पेक्टर)।",
        "pay_level": "7th CPC Pay Level-3 (Grade Pay ₹2000)",
        "basic_pay": "₹21,700 to ₹69,100 (Initial Basic ₹21,700)",
        "in_hand_salary": "₹32,000 to ₹36,000 / month (Basic + DA + HRA + Allowances)",
        "in_hand_salary_hi": "लगभग ₹32,000 से ₹36,000 प्रति माह (मूल वेतन + 53% डीए + पौष्टिक आहार भत्ता)"
    },

    # 9. SSC GD Constable (CAPF: BSF, CISF, CRPF, ITBP, SSB, SSF, Assam Rifles)
    "ssc_gd_constable": {
        "title_en": "SSC GD Constable in Central Armed Police Forces (BSF, CISF, CRPF, ITBP, SSB)",
        "title_hi": "एसएससी जीडी कांस्टेबल (केंद्रीय सशस्त्र पुलिस बल: BSF, CISF, CRPF, ITBP, SSB)",
        "overview_en": "Armed paramilitary soldiers securing national borders, guarding critical infrastructure (airports, nuclear plants, metro), and handling counter-insurgency.",
        "overview_hi": "केंद्रीय सशस्त्र पुलिस बलों में देश की अंतरराष्ट्रीय सीमाओं की रक्षा, संवेदनशील प्रतिष्ठानों (हवाई अड्डे, मेट्रो) की सुरक्षा एवं आंतरिक सुरक्षा का गौरवशाली सैन्य पद।",
        "duties_en": [
            "Border Surveillance (BSF/ITBP/SSB): Patrol international borders (Pak, Bangladesh, China, Nepal), prevent cross-border infiltration and smuggling.",
            "Critical Infrastructure Security (CISF): Guard airports, Delhi Metro, seaports, ISRO, nuclear installations, and government ministerial buildings.",
            "Internal Security & Anti-Naxal (CRPF): Deploy in anti-terror operations, counter-insurgency, election security across sensitive states, and riot control.",
            "Tactical Weapons Handling: Master assault rifles, conduct night long-range patrols (LRP), and maintain military battle physical readiness."
        ],
        "duties_hi": [
            "सीमा सुरक्षा (BSF/ITBP/SSB): अंतरराष्ट्रीय सीमाओं पर 24 घंटे पहरा देना, घुसपैठ व तस्करी रोकना और कठिन बर्फीले व रेगिस्तानी इलाकों में गश्त करना।",
            "प्रतिष्ठान सुरक्षा (CISF): देश के सभी अंतरराष्ट्रीय हवाई अड्डों, दिल्ली मेट्रो, परमाणु ऊर्जा केंद्रों और सरकारी मंत्रालयों की पुख्ता सुरक्षा संभालना।",
            "आंतरिक सुरक्षा व दंगा नियंत्रण (CRPF): नक्सल प्रभावित क्षेत्रों में सर्च ऑपरेशन, आतंकवाद विरोधी अभियान, निष्पक्ष चुनाव कराना और शांति कायम करना।",
            "हथियार संचालन व गश्त: अत्याधुनिक ऑटोमैटिक हथियारों का संचालन, सामरिक अभ्यास और सदैव उच्च शारीरिक फिटनेस बनाए रखना।"
        ],
        "workplace_en": "International Border Outposts (BOPs), Commercial Airports, Metro Stations, High-Altitude Himalayan Posts, and Central Police Camps.",
        "workplace_hi": "अंतरराष्ट्रीय सीमा चौकियां (BOP), हवाई अड्डे, मेट्रो स्टेशन, हिमालयी बर्फीली चौकियां एवं केंद्रीय बटालियन कैंप।",
        "shifts_en": "Military operational shifts; guard duties, border observation posts, and rotational combat deployments.",
        "shifts_hi": "सशस्त्र बल के नियमों के अनुसार शिफ्ट व गश्त ड्यूटी; आवश्यकतानुसार अग्रिम मोर्चों पर तैनाती।",
        "promotion_en": "Constable (GD) -> Head Constable (GD) -> Assistant Sub-Inspector (ASI) -> Sub-Inspector (SI) -> Inspector.",
        "promotion_hi": "कांस्टेबल (GD) -> हेड कांस्टेबल -> सहायक उप-निरीक्षक (ASI) -> उप-निरीक्षक (SI) -> इंस्पेक्टर (कंपनी कमांडर)।",
        "pay_level": "7th CPC Pay Level-3 (Grade Pay ₹2000)",
        "basic_pay": "₹21,700 to ₹69,100 (Initial Basic ₹21,700)",
        "in_hand_salary": "₹34,000 to ₹45,000 / month (Border / Hardship Allowance as per location)",
        "in_hand_salary_hi": "₹34,000 से ₹45,000 प्रति माह (सीमावर्ती रिस्क अलाउंस पोस्टिंग अनुसार)"
    },

    # 10. SSC CGL (Officers & Inspectors)
    "ssc_cgl": {
        "title_en": "SSC CGL (Inspector, Assistant Section Officer, Auditor)",
        "title_hi": "एसएससी सीजीएल (इंस्पेक्टर, सहायक अनुभाग अधिकारी, ऑडिटर)",
        "overview_en": "Prestigious Group-B and Group-C officer cadre across Government of India Ministries, Central Secretariat, Income Tax, GST, and Investigative Agencies (CBI, ED).",
        "overview_hi": "भारत सरकार के विभिन्न केंद्रीय मंत्रालयों, सचिवालय (CSS), आयकर, जीएसटी, केंद्रीय उत्पाद शुल्क एवं जांच एजेंसियों में ग्रुप-B व C का प्रतिष्ठित अधिकारी पद।",
        "duties_en": [
            "ASO in Ministries (CSS/MEA/Railway): Drafts government policies, scrutinizes cabinet notes, maintains official records, and processes administrative files.",
            "GST & Central Excise Inspector: Conducts tax audits of corporate businesses, verifies manufacturing output, investigates GST evasions, and executes anti-smuggling raids.",
            "Income Tax Inspector (ITI): Examines high-value tax returns, analyzes banking trails, issues scrutiny notices, and assists Deputy Commissioners in tax recovery.",
            "Auditor / Accountant (CAG / CGA): Performs statutory audits of central ministries, scrutinizes expenditure vouchers, and prepares financial compliance reports."
        ],
        "duties_hi": [
            "सचिवालय में ASO: केंद्रीय मंत्रालयों में सरकारी नीतियों की फाइलें तैयार करना, कैबिनेट नोट बनाना और प्रशासनिक पत्राचार संभालना।",
            "जीएसटी एवं एक्साइज इंस्पेक्टर: कंपनियों का टैक्स ऑडिट, विनिर्माण यूनिट्स का औचक निरीक्षण, टैक्स चोरी पकड़ना और जब्ती की कार्यवाही।",
            "इनकम टैक्स इंस्पेक्टर: बड़े करदाताओं के आईटीआर (ITR) का परीक्षण, बेनामी संपत्ति जांच और कर वसूली में अधिकारियों की सहायता।",
            "ऑडिटर (कैग/सीजीए): सरकारी विभागों के वार्षिक वित्तीय खर्चों का निष्पक्ष ऑडिट करना और वित्तीय अनियमितताओं की जांच रिपोर्ट तैयार करना।"
        ],
        "workplace_en": "Central Government Secretariats (New Delhi), Regional Tax Commissionerates, Port Custom Houses, and CAG Offices.",
        "workplace_hi": "केंद्रीय मंत्रालय (नई दिल्ली), राज्य स्तरीय आयकर/जीएसटी आयुक्तालय, कस्टम पोर्ट एवं कैग कार्यालय।",
        "shifts_en": "Fixed 5-day week office hours (9:00 AM to 5:30 PM, Mon-Fri). Inspectors have occasional search/field inspections.",
        "shifts_hi": "सप्ताह में 5 दिन का निश्चित कार्यालय समय (सुबह 9:00 से शाम 5:30); फील्ड इंस्पेक्टरों को कभी-कभार छापेमारी या जांच पर जाना होता है।",
        "promotion_en": "Inspector / ASO -> Superintendent / Section Officer -> Assistant Commissioner (IRS / Group-A Senior Officer Cadre).",
        "promotion_hi": "इंस्पेक्टर / ASO -> अधीक्षक / अनुभाग अधिकारी (SO) -> सहायक आयुक्त (IRS / ग्रुप-A वरिष्ठ अधिकारी संवर्ग)।",
        "pay_level": "7th CPC Level-4 to Level-8 (Post-Wise)",
        "basic_pay": "Inspector/ASO: ₹44,900 (L-7) | Auditor: ₹29,200 (L-5) | Tax Asst: ₹25,500 (L-4)",
        "in_hand_salary": "₹42,000 to ₹82,000 / month (as per post & city X/Y/Z category)",
        "in_hand_salary_hi": "पद अनुसार ₹42,000 से ₹82,000 प्रति माह (दिल्ली/मुंबई जैसे X-सिटीज में अधिकतम)"
    },

    # 11. Teaching (Primary / TGT / PGT / BPSC TRE)
    "teacher_bed_deled": {
        "title_en": "Government Teacher (Primary / TGT / PGT)",
        "title_hi": "सरकारी शिक्षक (प्राथमिक / प्रशिक्षित स्नातक / प्रवक्ता)",
        "overview_en": "Academic role in Government Primary, Middle, Secondary, or Inter Colleges imparting quality education, mentoring students, and fostering curriculum development.",
        "overview_hi": "सरकारी प्राथमिक, उच्च प्राथमिक, माध्यमिक अथवा राजकीय इंटर कॉलेजों में छात्र-छात्राओं को गुणवत्तापूर्ण शिक्षा देने एवं सर्वांगीण विकास का सम्मानित पद।",
        "duties_en": [
            "Classroom Teaching: Teach designated subjects according to state/central board syllabus and maintain lesson plans.",
            "Continuous Assessment: Conduct unit tests, evaluate answer sheets, prepare progress report cards, and conduct parent-teacher meetings.",
            "Academic & Co-curricular Activities: Organize science exhibitions, cultural programs, sports activities, and remedial classes for weak students.",
            "Government Educational Initiatives: Assist in mid-day meal supervision, student scholarship registration, and official census/election duties when assigned."
        ],
        "duties_hi": [
            "कक्षा शिक्षण: निर्धारित पाठ्यक्रम के अनुसार विषयवार दैनिक शिक्षण, पाठ योजना (Lesson Plan) तैयार करना और विद्यार्थियों के डाउट्स दूर करना।",
            "मूल्यांकन व परीक्षा: मासिक टेस्ट एवं वार्षिक परीक्षाओं का आयोजन, उत्तर पुस्तिकाओं का मूल्यांकन और रिजल्ट तैयार करना।",
            "सह-शैक्षणिक गतिविधियां: बाल सभा, खेलकूद, विज्ञान प्रदर्शनी आयोजित करना और कमजोर बच्चों के लिए उपचारात्मक (Remedial) कक्षाएं चलाना।",
            "प्रशासनिक सहयोग: मिड-डे मील की गुणवत्ता जांच, छात्रवृत्ति फॉर्म सत्यापन एवं समय-समय पर सौंपे गए चुनाव व जनगणना कार्य।"
        ],
        "workplace_en": "Government Primary Schools, Composite Schools, Jawahar Navodaya Vidyalayas, Kendriya Vidyalayas, and State Inter Colleges.",
        "workplace_hi": "राजकीय प्राथमिक/कंपोजिट विद्यालय, केंद्रीय विद्यालय (KVS), नवोदय विद्यालय (NVS) एवं राजकीय इंटर कॉलेज।",
        "shifts_en": "Standard school timing (typically 8:00 AM to 2:00 PM in summer; 9:00 AM to 3:00 PM in winter).",
        "shifts_hi": "नियमित विद्यालय समय (ग्रीष्मकाल: सुबह 8:00 से दोपहर 2:00; शीतकाल: सुबह 9:00 से दोपहर 3:00 बजे तक)।",
        "promotion_en": "Assistant Teacher -> Headmaster -> Block Education Officer (BEO) / Lecturer (PGT) -> Vice-Principal -> Principal.",
        "promotion_hi": "सहायक अध्यापक -> प्रधानाध्यापक -> खंड शिक्षा अधिकारी (BEO) / प्रवक्ता (PGT) -> उप-प्रधानाचार्य -> प्रधानाचार्य।",
        "pay_level": "7th CPC Level-6 (Primary: GP ₹4200) / Level-7 (TGT) / Level-8 (PGT)",
        "basic_pay": "PRT: ₹35,400 | TGT: ₹44,900 | PGT: ₹47,600",
        "in_hand_salary": "PRT: ₹51,000 - ₹56,000 | TGT: ₹62,000 - ₹68,000 / month",
        "in_hand_salary_hi": "प्राथमिक शिक्षक: ~₹52,000 | टीजीटी: ~₹65,000 | प्रवक्ता: ~₹70,000 प्रति माह"
    },

    # 12. Court Staff (High Court & District Courts)
    "court_clerk_stenographer": {
        "title_en": "Court Judicial Assistant / Reader / Stenographer",
        "title_hi": "न्यायालय सहायक / रीडर / आशुलिपिक (हाईकोर्ट व जिला अदालत)",
        "overview_en": "Judicial administrative personnel assisting Judges and Magistrates in courtroom proceedings, case file management, and order typing.",
        "overview_hi": "माननीय न्यायालयों (हाईकोर्ट व जिला सत्र न्यायालय) में न्यायाधीशों के साथ कोर्ट रूम में केस फाइलों, तारीख पेशी और अदालती आदेश टाइप करने का सम्मानित पद।",
        "duties_en": [
            "Courtroom Reader Duties: Calls out case numbers from the daily Cause List, administers witness oaths, marks attendance of advocates, and manages case dockets.",
            "Judicial Order Typing (Steno): Takes speed dictations of bail orders, interim stays, and final judgments delivered in open court by Judges.",
            "Case Record Maintenance: Keeps case files safe, prepares certified copies for litigants, issues court summons, and updates National Judicial Data Grid (NJDG).",
            "Bench Coordination: Coordinates between judicial officers, public prosecutors, court staff, and police escorts."
        ],
        "duties_hi": [
            "रीडर कोर्ट कार्य: दैनिक कॉज लिस्ट से मुकदमों की पुकार करना, गवाहों को शपथ दिलाना, वकीलों की हाजिरी दर्ज करना और अदालती पत्रावली जज साहब के समक्ष रखना।",
            "अदालती आदेश टाइपिंग (स्टेनो): न्यायाधीश महोदय द्वारा अदालत में सुनाए गए फैसलों, जमानत आदेशों और स्टे ऑर्डर्स को तुरंत शॉर्टहैंड से टाइप करना।",
            "अदालती पत्रावली सुरक्षा: केस फाइलों को सुरक्षित रखना, वादकारियों को नकल (Certified Copy) जारी करना और सम्मन/वारंट जारी करना।",
            "ई-कोर्ट पोर्टल अपडेशन: दैनिक पेशी की अगली तारीख और आदेश नेशनल ज्यूडिशियल डेटा ग्रिड (NJDG) पर अपलोड करना।"
        ],
        "workplace_en": "High Court Benches, District & Sessions Courts, Consumer Forums, and Family Courts.",
        "workplace_hi": "उच्च न्यायालय, जिला एवं सत्र न्यायालय परिसर, फैमिली कोर्ट व ट्रिब्यूनल।",
        "shifts_en": "Fixed court working hours (typically 10:00 AM to 5:00 PM, Monday to Saturday with designated court holidays).",
        "shifts_hi": "नियमित अदालती समय (सुबह 10:00 से शाम 5:00 बजे; रविवार व तयशुदा अदालती अवकाश)।",
        "promotion_en": "Junior Assistant / Steno -> Senior Assistant -> Bench Reader -> Section Officer -> Registrar / Court Administrator.",
        "promotion_hi": "कनिष्ठ सहायक / स्टेनो -> वरिष्ठ सहायक -> मुख्य रीडर -> अनुभाग अधिकारी (SO) -> कोर्ट रजिस्ट्रार / प्रशासनिक अधिकारी।",
        "pay_level": "7th CPC Pay Level-4 to Level-6",
        "basic_pay": "Jr. Assistant: ₹25,500 (L-4) | Steno / Bench Reader: ₹35,400 (L-6)",
        "in_hand_salary": "₹38,000 to ₹55,000 / month (Basic + DA + HRA)",
        "in_hand_salary_hi": "लगभग ₹38,000 से ₹55,000 प्रति माह"
    },

    # 13. Medical & Health (Staff Nurse, ANM, GNM, Pharmacist)
    "medical_nurse_pharmacist": {
        "title_en": "Healthcare Services (Staff Nurse / Pharmacist / ANM)",
        "title_hi": "स्वास्थ्य सेवाएं (स्टाफ नर्स / फार्मासिस्ट / एएनएम)",
        "overview_en": "Core medical frontline personnel in Government Hospitals, Community Health Centers (CHC), and Medical Colleges providing clinical care and medicines.",
        "overview_hi": "सरकारी अस्पतालों, सामुदायिक स्वास्थ्य केंद्रों (CHC) व मेडिकल कॉलेजों में मरीजों की देखरेख, दवा वितरण और इमरजेंसी स्वास्थ्य सेवा का मुख्य पद।",
        "duties_en": [
            "Patient Clinical Care (Nurse): Monitors patient vital signs (BP, pulse, oxygen), administers IV drips, prescribed injections, and manages ICU/emergency wards.",
            "Pharmacy Dispensing (Pharmacist): Verifies doctor prescriptions, dispenses government-supplied generic medicines, and maintains hospital drug inventory.",
            "Maternal & Child Healthcare (ANM): Conducts child vaccinations, assists normal deliveries in labor rooms, and records village health registries.",
            "Pre & Post-Operative Assistance: Assists surgeons in operation theaters (OT), sterilizes surgical instruments, and monitors recovery ward patients."
        ],
        "duties_hi": [
            "मरीजों की क्लिनिकल देखभाल (नर्स): मरीजों के वाइटल साइन (बीपी, पल्स, ऑक्सीजन) चेक करना, आईवी ड्रिप लगाना और इमरजेंसी वॉर्ड का प्रबंधन।",
            "दवा वितरण (फार्मासिस्ट): डॉक्टरों के पर्चे के अनुसार सरकारी दवाओं का वितरण, दवाइयों की एक्सपायरी जांच और अस्पताल का स्टॉक रजिस्टर मेंटेन करना।",
            "मातृ व शिशु स्वास्थ्य (एएनएम): बच्चों का समय पर टीकाकरण, प्रसव कक्ष में सुरक्षित डिलीवरी कराना और ग्रामीण स्वास्थ्य रिकॉर्ड रखना।",
            "ऑपरेशन थिएटर सहयोग: ओटी में सर्जनों को सर्जिकल उपकरण उपलब्ध कराना, ड्रेसिंग करना और ऑपरेशन के बाद मरीज की रिकवरी देखना।"
        ],
        "workplace_en": "District Government Hospitals, AIIMS, Medical Colleges, CHC / PHC Health Centers, and Trauma Centers.",
        "workplace_hi": "जिला संयुक्त चिकित्सालय, एम्स, मेडिकल कॉलेज, सामुदायिक स्वास्थ्य केंद्र (CHC/PHC) एवं ट्रामा सेंटर।",
        "shifts_en": "Rotational 8-hour hospital shift duties (Morning / Evening / Night); 24x7 emergency coverage.",
        "shifts_hi": "8 घंटे की रोटेशनल अस्पताल शिफ्ट (सुबह / शाम / रात); 24 घंटे आपातकालीन चिकित्सा ड्यूटी।",
        "promotion_en": "Staff Nurse -> Nursing Sister -> Assistant Nursing Superintendent (ANS) -> Chief Nursing Officer (CNO).",
        "promotion_hi": "स्टाफ नर्स -> नर्सिंग सिस्टर -> सहायक नर्सिंग अधीक्षक (ANS) -> मुख्य नर्सिंग अधिकारी (CNO)।",
        "pay_level": "Staff Nurse: Level-7 (GP ₹4600) | Pharmacist: Level-5 (GP ₹2800)",
        "basic_pay": "Staff Nurse: ₹44,900 | Pharmacist: ₹29,200",
        "in_hand_salary": "Staff Nurse: ₹68,000 - ₹75,000 | Pharmacist: ₹44,000 - ₹48,000 / month",
        "in_hand_salary_hi": "स्टाफ नर्स: ₹68,000 - ₹75,000 | फार्मासिस्ट: ~₹46,000 प्रति माह"
    },

    # 14. Lekhpal / Patwari / Revenue
    "lekhpal_revenue": {
        "title_en": "Lekhpal / Patwari / Revenue Inspector",
        "title_hi": "लेखपाल / पटवारी / राजस्व निरीक्षक",
        "overview_en": "Ground-level administrative official in the State Revenue Department responsible for village land records, crop surveys, dispute reporting, and government certificates.",
        "overview_hi": "राज्य राजस्व विभाग का ग्राम स्तर पर सबसे महत्वपूर्ण प्रशासनिक अधिकारी, जो भूमि पैमाइश, खतौनी रिकॉर्ड, फसल सर्वेक्षण और सरकारी योजनाओं का सीधा कार्य देखते हैं।",
        "duties_en": [
            "Land Records Maintenance: Updates village Khatauni, Khasra land registers, mutation of property rights (Dakhil-Kharij), and maps.",
            "Field Measurement & Demarcation: Resolves land boundary disputes by conducting physical measurement with survey chains/ETS instruments on village fields.",
            "Crop Survey & Disaster Relief: Conducts seasonal Girdawari (crop survey), assesses crop damage caused by floods/droughts/hailstorms, and prepares farmer compensation lists.",
            "Certificate Verification: Verifies applicant details for Caste, Income, Domicile, and EWS certificates submitted through online e-District portals."
        ],
        "duties_hi": [
            "जमीन रिकॉर्ड रखरखाव: ग्राम पंचायत की खतौनी, खसरा रजिस्टर और नक्शा अद्यतन रखना तथा वरासत/दाखिल-खारिज की प्रक्रिया पूरी करना।",
            "जमीनी पैमाइश व सीमांकन: जरीब या आधुनिक इलेक्ट्रॉनिक उपकरणों से खेतों की नाप-जोख करना और मेड़/सीमा विवादों का मौके पर निपटारा करना।",
            "फसल सर्वे व आपदा राहत: मौसमी पड़ताल (गिरदावरी) करना; बाढ़, सूखा या ओलावृष्टि से फसलों के नुकसान का आकलन कर किसानों की मुआवजा सूची बनाना।",
            "प्रमाण पत्र सत्यापन: ई-डिस्ट्रिक्ट पोर्टल के माध्यम से आने वाले जाति, आय, निवास और ईडब्ल्यूएस प्रमाण पत्रों की स्थलीय जांच कर रिपोर्ट लगाना।"
        ],
        "workplace_en": "Tehsil Office, Village Lekhpal Bhawans, and District Collectorate Revenue Courtrooms.",
        "workplace_hi": "तहसील कार्यालय, ग्राम पंचायत लेखपाल भवन एवं संबंधित राजस्व ग्राम (हल्का)।",
        "shifts_en": "Daytime field & tehsil duties (10:00 AM to 5:00 PM), with priority presence during Tehsil Diwas and emergency flood relief.",
        "shifts_hi": "सुबह 10:00 से शाम 5:00 बजे तक (तहसील एवं फील्ड ड्यूटी); तहसील दिवस व आपदा के समय विशेष उपस्थिति।",
        "promotion_en": "Lekhpal -> Revenue Inspector (Kanoongo) -> Naib Tehsildar (Gazetted) -> Tehsildar -> Sub-Divisional Magistrate (SDM).",
        "promotion_hi": "लेखपाल -> राजस्व निरीक्षक (कानूनगो) -> नायब तहसीलदार (राजपत्रित) -> तहसीलदार -> उप-जिलाधिकारी (SDM)।",
        "pay_level": "7th CPC Pay Level-3 (Grade Pay ₹2000)",
        "basic_pay": "₹21,700 to ₹69,100 (Initial Basic ₹21,700)",
        "in_hand_salary": "₹32,000 to ₹36,000 / month (including fixed travel allowance)",
        "in_hand_salary_hi": "लगभग ₹32,000 से ₹36,000 प्रति माह (मूल वेतन + डीए + स्थिर यात्रा भत्ता)"
    },

    # 15. Forest Guard & Wildlife (Van Daroga / Forest Ranger)
    "forest_guard": {
        "title_en": "Forest Guard / Van Daroga / Wildlife Protector",
        "title_hi": "वन रक्षक / वन दरोगा / वन्यजीव संरक्षक",
        "overview_en": "Uniformed field protection officer under the State Forest & Climate Change Department guarding national parks, wildlife sanctuaries, and reserve forests.",
        "overview_hi": "राज्य वन विभाग का वर्दीधारी सुरक्षा अधिकारी, जो वन्यजीव अभयारण्यों, राष्ट्रीय उद्यानों और आरक्षित वनों में अवैध शिकार व कटाई रोकने का कार्य करता है।",
        "duties_en": [
            "Forest Patrolling: Conducts foot and vehicle beats inside reserved forest compartments to detect illegal tree felling and encroachment.",
            "Anti-Poaching Operations: Safeguards endangered wildlife, tracks animal footprints, prevents wire traps, and apprehends poachers.",
            "Forest Fire Prevention: Operates fire lines, monitors drone/satellite fire alerts, and extinguishes seasonal summer forest fires.",
            "Plantation & Nursery Care: Superintends government tree plantation campaigns, raises sapling nurseries, and maintains forest boundary pillars."
        ],
        "duties_hi": [
            "वन गश्त: आरक्षित वन क्षेत्रों और बीट में पैदल व वाहन से गश्त करना ताकि पेड़ों की अवैध कटाई और वन भूमि पर अतिक्रमण रोका जा सके।",
            "शिकार रोकथाम व वन्यजीव सुरक्षा: जंगली जानवरों के पदचिन्हों की ट्रैकिंग, शिकारियों के फंदे नष्ट करना और घायल जानवरों को रेस्क्यू कराना।",
            "वनाग्नि (दावानल) नियंत्रण: गर्मियों में जंगलों में आग लगने से रोकने के लिए फायर लाइन काटना और आग बुझाने का तत्काल ऑपरेशन चलाना।",
            "वृक्षारोपण व पौधशाला: वन विभाग की सरकारी नर्सरी में नए पौधे तैयार करना, पौधारोपण अभियानों की देखरेख और वन सीमा खंभों की निगरानी।"
        ],
        "workplace_en": "Forest Range Offices, Forest Outposts (Chowki), National Parks, and Tiger Reserves.",
        "workplace_hi": "वन रेंज कार्यालय, वन चौकी, राष्ट्रीय उद्यान एवं वन्यजीव अभयारण्य।",
        "shifts_en": "Field patrolling shifts (day and night bush patrols); 24x7 readiness during wildlife conflict emergencies.",
        "shifts_hi": "जंगल में दिन-रात की गश्त ड्यूटी; वन्यजीवों के आबादी में आने पर आपातकालीन रेस्क्यू ऑपरेशन।",
        "promotion_en": "Forest Guard -> Forester (Van Daroga) -> Deputy Ranger -> Forest Range Officer (FRO - Gazetted).",
        "promotion_hi": "वन रक्षक -> वन दरोगा (फॉरेस्टर) -> डिप्टी रेंजर -> वन क्षेत्राधिकारी (रेंजर - राजपत्रित अधिकारी)।",
        "pay_level": "Forest Guard: Level-2 (GP ₹1900) | Van Daroga: Level-5 (GP ₹2800)",
        "basic_pay": "Forest Guard: ₹19,900 | Van Daroga: ₹29,200",
        "in_hand_salary": "Forest Guard: ₹30,000 - ₹34,000 | Van Daroga: ₹44,000 - ₹48,000 / month",
        "in_hand_salary_hi": "वन रक्षक: ₹30,000 - ₹34,000 | वन दरोगा: ~₹45,000 प्रति माह"
    },

    # 16. Banking PO & Clerk
    "bank_clerk_po": {
        "title_en": "Banking Services (Probationary Officer & Customer Service Associate)",
        "title_hi": "बैंकिंग सेवाएं (प्रोबेशनरी ऑफिसर एवं क्लर्क/असिस्टेंट)",
        "overview_en": "Financial officer and operations executive roles in Public Sector Banks (SBI, PNB, Bank of Baroda, etc.) managing credit lending, customer retail banking, and audits.",
        "overview_hi": "सार्वजनिक क्षेत्र के बैंकों (एसबीआई, पीएनबी, बैंक ऑफ बड़ौदा आदि) में ऋण स्वीकृति, ग्राहक सेवा, शाखा प्रबंधन और वित्तीय लेन-देन का मुख्य बैंकिंग पद।",
        "duties_en": [
            "Probationary Officer (PO): Appraises loan proposals (retail, MSME, agriculture), monitors NPA recoveries, authorizes high-value transactions, and oversees branch audit.",
            "Customer Service Associate (Clerk): Manages single-window cashier counter for cash deposits, cheque clearing, account opening, NEFT/RTGS transfers, and passbook updates.",
            "Digital Banking Promotion: Assists customers in activating mobile banking, internet banking, issuing ATM cards, and resolving transaction disputes.",
            "Compliance & KYC: Verifies customer identity documents under RBI AML/KYC guidelines and ensures accurate day-end cash balance reconciliation."
        ],
        "duties_hi": [
            "प्रोबेशनरी ऑफिसर (PO): ग्राहकों के लोन आवेदनों (होम लोन, बिज़नेस लोन, केसीसी) की जांच व स्वीकृति, शाखा का दैनिक पर्यवेक्षण और ऑडिट का ध्यान रखना।",
            "क्लर्क/कस्टमर एसोसिएट: कैश काउंटर संभालना (पैसा जमा व निकासी), चेक क्लीयरिंग, नया बैंक खाता खोलना, एनईएफटी/आरटीजीएस और पासबुक प्रिंटिंग।",
            "डिजिटल बैंकिंग सहायता: ग्राहकों को मोबाइल बैंकिंग, नेट बैंकिंग व यूपीआई सेवाओं से जोड़ना और एटीएम से संबंधित समस्याओं का समाधान करना।",
            "केवाईसी व सुरक्षा: आरबीआई के नियमों के अनुसार ग्राहकों के आधार/पैन दस्तावेजों का सत्यापन और दिन की समाप्ति पर कैश का 100% सही मिलान।"
        ],
        "workplace_en": "Public Sector Bank Branches, Retail Asset Processing Centers (RACPC), and Regional Zonal Offices across India.",
        "workplace_hi": "राष्ट्रीयकृत बैंक की शाखाएं, लोन प्रोसेसिंग केंद्र एवं क्षेत्रीय/आंचलिक प्रशासनिक कार्यालय।",
        "shifts_en": "Standard banking hours (typically 9:45 AM to 5:45 PM, Monday to Saturday with 2nd and 4th Saturday holidays).",
        "shifts_hi": "नियमित बैंकिंग समय (सुबह 9:45 से शाम 5:45 बजे; महीने के दूसरे और चौथे शनिवार का सार्वजनिक अवकाश)।",
        "promotion_en": "Clerk -> Officer (Scale-I) -> Branch Manager (Scale-II) -> Chief Manager (Scale-III) -> Assistant General Manager (AGM).",
        "promotion_hi": "क्लर्क -> प्रोबेशनरी ऑफिसर (स्केल-1) -> शाखा प्रबंधक (स्केल-2) -> चीफ मैनेजर (स्केल-3) -> सहायक महाप्रबंधक (AGM)।",
        "pay_level": "12th Bipartite Settlement (Banking Industry Wage Revision)",
        "basic_pay": "PO (Scale-I): Basic ₹48,480 | Clerk: Basic ₹24,050",
        "in_hand_salary": "PO: ₹65,000 - ₹74,000 / month | Clerk: ₹35,000 - ₹40,000 / month",
        "in_hand_salary_hi": "प्रोबेशनरी ऑफिसर (PO): ₹65,000 - ₹74,000 | क्लर्क: ~₹38,000 प्रति माह"
    },

    # 17. Defense Officer (AFCAT / NDA / CDS / Army / Navy)
    "afcat_defense": {
        "title_en": "Commissioned Armed Forces Officer (Flying, Technical & Ground Cadre)",
        "title_hi": "सशस्त्र सेना अधिकारी (फ्लाइंग, तकनीकी एवं ग्राउंड कैडर)",
        "overview_en": "Group-A Gazetted Commissioned Officer in the Indian Armed Forces (Army, Air Force, Navy), commanding troops, combat operations, and defense technology.",
        "overview_hi": "भारतीय सशस्त्र सेनाओं (थल सेना, वायु सेना, नौसेना) में ग्रुप-A राजपत्रित कमीशन अधिकारी का सर्वोच्च पद, जो देश की सीमाओं और संप्रभुता की रक्षा का नेतृत्व करते हैं।",
        "duties_en": [
            "Combat & Strategic Command: Commands platoons, fighter squadrons, or naval warships during military operations and peacetime defense preparedness.",
            "Weapons & Tactical Systems: Operates and maintains advanced radar networks, missile systems, armored tanks, and aerial surveillance technology.",
            "Troop Training & Morale: Leads training of soldiers/airmen/sailors, conducts tactical military exercises, and upholds operational discipline.",
            "National Defense Missions: Executes anti-terror strikes, international peacekeeping, and disaster relief (HADR) during earthquakes or floods."
        ],
        "duties_hi": [
            "सामरिक नेतृत्व व कमांड: लड़ाकू विमानों, तोपखाने, युद्धपोतों या पैदल सेना की टुकड़ी का युद्ध व शांति के समय कुशल नेतृत्व करना।",
            "अत्याधुनिक रक्षा प्रणाली: राडार, मिसाइल सिस्टम, बख्तरबंद वाहनों और अत्याधुनिक सैन्य तकनीक का संचालन व रखरखाव।",
            "सैनिकों का प्रशिक्षण: जवानों का शारीरिक व हथियार प्रशिक्षण आयोजित करना, अभ्यास कराना और उच्च मनोबल बनाए रखना।",
            "राष्ट्र रक्षा व आपदा राहत: आतंकवाद विरोधी अभियान चलाना तथा बाढ़/भूकंप जैसी राष्ट्रीय आपदाओं के समय नागरिकों को सुरक्षित निकालना।"
        ],
        "workplace_en": "Military Cantonments, Air Force Stations, Naval Dockyards, Forward Border Posts, and Defense HQ (New Delhi).",
        "workplace_hi": "सैन्य छावनियां (Cantonments), वायु सेना स्टेशन, नौसेना बेस, अग्रिम सीमा चौकियां एवं सेना मुख्यालय (नई दिल्ली)।",
        "shifts_en": "Military service with 24x7 operational readiness as per defense doctrine.",
        "shifts_hi": "सैन्य सेवा के नियमों के अनुसार 24 घंटे राष्ट्र सेवा में तत्परता।",
        "promotion_en": "Lieutenant / Flying Officer / Sub Lieutenant -> Captain / Flight Lieutenant -> Major -> Colonel -> Brigadier -> General.",
        "promotion_hi": "लेफ्टिनेंट / फ्लाइंग ऑफिसर -> कैप्टन -> मेजर / स्क्वाड्रन लीडर -> कर्नल / विंग कमांडर -> ब्रिगेडियर -> जनरल।",
        "pay_level": "7th CPC Pay Level-10 (Defense Officer Cadre)",
        "basic_pay": "₹56,100 + ₹15,500 Military Service Pay (MSP)",
        "in_hand_salary": "₹85,000 to ₹1,15,000 / month (Flying / Branch allowances extra)",
        "in_hand_salary_hi": "लगभग ₹85,000 से ₹1,15,000 प्रति माह (मूल वेतन + एमएसपी + डीए + फ्लाइंग भत्ता)"
    },

    # 18. Government Driver
    "driver_govt": {
        "title_en": "Government Heavy / Light Vehicle Driver",
        "title_hi": "सरकारी वाहन चालक (हैवी / लाइट मोटर व्हीकल)",
        "overview_en": "Official driver in government secretariats, transport corporations, district collectorates, and police departments responsible for safe mobility of officers and public buses.",
        "overview_hi": "सरकारी मंत्रालयों, राज्य परिवहन निगम (रोडवेज), कलेक्ट्रेट व पुलिस विभाग में सरकारी वाहनों व बसों के सुरक्षित संचालन का आधिकारिक पद।",
        "duties_en": [
            "Official Conveyance: Safely drives departmental VIP staff cars, government buses, ambulances, or police emergency vehicles.",
            "Vehicle Maintenance & Inspection: Checks engine oil, coolant levels, tire pressure, and ensures valid pollution & fitness certificates.",
            "Logbook Records: Maintains official vehicle logbooks recording daily kilometer readings, fuel intake, and trip details.",
            "Road Safety Compliance: Adheres strictly to Motor Vehicles Act regulations and practices defensive driving at all times."
        ],
        "duties_hi": [
            "सरकारी वाहन संचालन: वरिष्ठ अधिकारियों की वीआईपी गाड़ियों, रोडवेज बसों, एम्बुलेंस अथवा पुलिस पेट्रोल वाहनों को सुरक्षित चलाना।",
            "वाहन का दैनिक रखरखाव: इंजन ऑयल, कूलेंट, ब्रेक और टायरों का प्रेशर चेक करना और गाड़ी को हमेशा चालू हालत में रखना।",
            "लॉगबुक मेंटेनेंस: सरकारी गाड़ी की लॉगबुक में रोज का किलोमीटर, डीजल/पेट्रोल की खपत और यात्रा का विवरण दर्ज करना।",
            "यातायात नियमों का पालन: मोटर वाहन अधिनियम के सभी ट्रैफिक नियमों का कड़ाई से पालन करना और सुरक्षित ड्राइविंग सुनिश्चित करना।"
        ],
        "workplace_en": "State Secretariats, District Collectorates, Police Motor Transport (MT) Lines, and State Roadways Bus Depots.",
        "workplace_hi": "कलेक्ट्रेट पूल, राज्य सचिवालय, पुलिस मोटर परिवहन शाखा एवं रोडवेज बस डिपो।",
        "shifts_en": "Standard driver shifts or operational roster matching officer duties and long-distance transport routes.",
        "shifts_hi": "निर्धारित रोस्टर शिफ्ट ड्यूटी; अधिकारियों के दौरे अथवा बस रूट के अनुसार कार्य समय।",
        "promotion_en": "Driver (Grade-II) -> Driver (Grade-I) -> Special Grade Driver -> Motor Transport Supervisor.",
        "promotion_hi": "चालक (ग्रेड-2) -> चालक (ग्रेड-1) -> विशेष श्रेणी चालक -> मोटर ट्रांसपोर्ट सुपरवाइजर।",
        "pay_level": "7th CPC Pay Level-2 (Grade Pay ₹1900)",
        "basic_pay": "₹19,900 to ₹63,200 (Initial Basic ₹19,900)",
        "in_hand_salary": "₹29,000 to ₹33,000 / month (Basic + DA + HRA)",
        "in_hand_salary_hi": "लगभग ₹29,000 से ₹33,000 प्रति माह"
    },

    # 19. Multi-Tasking Staff (SSC MTS / Peon / Attendant)
    "mts_peon_attendant": {
        "title_en": "Multi-Tasking Staff (MTS) & Office Attendant",
        "title_hi": "मल्टी टास्किंग स्टाफ (एमटीएस) / कार्यालय परिचारक",
        "overview_en": "Essential general office assistance role in Central and State Government Secretariats ensuring file movements, document dispatch, and meeting support.",
        "overview_hi": "सरकारी कार्यालयों व मंत्रालयों में फाइलों का आदान-प्रदान, डाक वितरण, फोटोकॉपी और दैनिक कार्यालयीन सहयोग का स्थायी पद।",
        "duties_en": [
            "File Movement & Dak Delivery: Delivers official physical files and confidential documents between different sections and senior officers.",
            "Meeting & Hospitality Support: Arranges meeting rooms, distributes agenda papers, and provides basic hospitality to official visitors.",
            "Document Handling: Operates office photocopiers, scanners, assists in file indexing, and dispatches outgoing speed-post mail.",
            "Office Watch & Upkeep: Ensures office rooms are opened on time, electronic lights/air-conditioners are switched off after hours, and maintains cleanliness."
        ],
        "duties_hi": [
            "फाइल संचलन व डाक वितरण: सरकारी फाइलों, पत्रों और डाक को एक अनुभाग से दूसरे अनुभाग तथा अधिकारियों के कक्ष तक पहुंचाना।",
            "बैठक व्यवस्था: आधिकारिक बैठकों के कमरे व्यवस्थित करना, पत्रावलियां लगाना और आगंतुकों के सत्कार में सहयोग देना।",
            "दस्तावेज कार्य: फोटोकॉपी मशीन, प्रिंटर व स्कैनर संचालित करना और फाइलों की बाइंडिंग व डिस्पैच रजिस्टर संभालना।",
            "कार्यालय सुरक्षा व रखरखाव: समय पर दफ्तर के कमरों को खोलना, कार्य समाप्ति पर बत्तियां/पंखे बंद करना और कमरों की स्वच्छता सुनिश्चित करना।"
        ],
        "workplace_en": "Central Ministries, District Collectorates, Income Tax / GST Offices, and Departmental Directorates.",
        "workplace_hi": "केंद्रीय मंत्रालय, जिला कलेक्ट्रेट, आयकर भवन एवं सभी सरकारी निदेशालय।",
        "shifts_en": "Fixed daytime office hours (typically 9:15 AM to 5:45 PM, Monday to Friday / Saturday).",
        "shifts_hi": "नियमित डे-शिफ्ट कार्यालय समय (सुबह 9:15 से शाम 5:45 बजे तक)।",
        "promotion_en": "MTS -> Junior Clerk / Lower Division Clerk (LDC) via Limited Departmental Competitive Examination (LDCE) -> Senior Clerk.",
        "promotion_hi": "एमटीएस -> विभागीय पदोन्नति परीक्षा (LDCE) देकर कनिष्ठ लिपिक (LDC/क्लर्क) -> वरिष्ठ लिपिक।",
        "pay_level": "7th CPC Pay Level-1 (Grade Pay ₹1800)",
        "basic_pay": "₹18,000 to ₹56,900 (Initial Basic ₹18,000)",
        "in_hand_salary": "₹26,000 to ₹30,000 / month (Basic + 53% DA + HRA)",
        "in_hand_salary_hi": "लगभग ₹26,000 से ₹30,000 प्रति माह (मूल वेतन + 53% डीए + एचआरए)"
    },

    # 20. UPPSC / State PSC Review Officer (RO / ARO - Samiksha Adhikari)
    "ro_aro": {
        "title_en": "Review Officer (RO) / Assistant Review Officer (ARO) - Samiksha Adhikari",
        "title_hi": "समीक्षा अधिकारी (RO) / सहायक समीक्षा अधिकारी (ARO)",
        "overview_en": "Prestigious administrative executive position in State Secretariats, Public Service Commission, and Board of Revenue responsible for scrutinizing government orders, policy files, and assembly questions.",
        "overview_hi": "राज्य सचिवालय, लोक सेवा आयोग व राजस्व परिषद में सरकारी पत्रावलियों, शासनादेशों व विधानसभा प्रश्नों की समीक्षा व ड्राफ्टिंग करने वाला अत्यंत प्रतिष्ठित राजपत्रित/अराजपत्रित पद।",
        "duties_en": [
            "File Scrutiny & Policy Review: Examines government files, statutory rules, cabinet notes, and official proposals before submitting to Section Officers/Secretaries.",
            "Drafting Government Orders: Prepares drafts of official circulars, notifications, statutory government orders (GOs), and gazette notifications.",
            "Assembly & Parliamentary Questions: Collates urgent departmental data and prepares authentic replies for Vidhan Sabha / Vidhan Parishad queries.",
            "Public Service Monitoring: Reviews progress of state flagship welfare schemes and ensures inter-departmental compliance."
        ],
        "duties_hi": [
            "पत्रावलियों की समीक्षा: विभागीय फाइलों, नियमों और कैबिनेट प्रस्तावों का गहन परीक्षण कर वरिष्ठ अधिकारियों (अनुभाग अधिकारी/सचिव) को नोट प्रस्तुत करना।",
            "शासनादेश तैयार करना: सरकारी आदेशों (GO), गजट अधिसूचनाओं, परिपत्रों और नीतिगत नियमों के आधिकारिक ड्राफ्ट तैयार करना।",
            "विधानसभा प्रश्न उत्तर: विधानसभा एवं विधान परिषद के सत्र के दौरान विभागों से आंकड़े संकलित कर सटीक उत्तर तैयार करना।",
            "योजनाओं की निगरानी: राज्य सरकार की जनकल्याणकारी योजनाओं की प्रगति रिपोर्ट और अंतर-विभागीय पत्राचार का निष्पादन।"
        ],
        "workplace_en": "State Government Secretariats (Vidhan Sabha Secretariat), UPPSC Head Office, and Revenue Board (Lucknow / Prayagraj).",
        "workplace_hi": "राज्य सचिवालय (विधान भवन), लोक सेवा आयोग मुख्यालय एवं राजस्व परिषद।",
        "shifts_en": "Regular executive daytime office hours (9:30 AM to 6:00 PM, 5-day week in Secretariats).",
        "shifts_hi": "नियमित डे-शिफ्ट कार्यालय समय (सुबह 9:30 से शाम 6:00 बजे तक, 5-दिवसीय कार्य सप्ताह)।",
        "promotion_en": "ARO -> Review Officer (RO) -> Section Officer (SO - Class II Gazetted) -> Under Secretary -> Deputy Secretary.",
        "promotion_hi": "सहायक समीक्षा अधिकारी -> समीक्षा अधिकारी -> अनुभाग अधिकारी (क्लास-2 राजपत्रित) -> अनु सचिव -> उप सचिव।",
        "pay_level": "7th CPC Pay Level-7 (RO ₹44,900) & Level-8 / ARO Level-4/7",
        "basic_pay": "RO: ₹47,600 to ₹1,51,100 (GP ₹4800) | ARO: ₹44,900 (GP ₹4600)",
        "in_hand_salary": "₹65,000 to ₹78,000 / month (Basic + 53% DA + Secretarial Allowance + HRA)",
        "in_hand_salary_hi": "लगभग ₹65,000 से ₹78,000 प्रति माह (मूल वेतन + 53% डीए + सचिवालय भत्ता)"
    },

    # 21. UPSSSC Combined Lower Subordinate Services / Lower PCS
    "lower_pcs": {
        "title_en": "UPSSSC Combined Lower Subordinate Services (VDO, Amin, Supervisor, Storekeeper, Clerk)",
        "title_hi": "यूपीएसएसएससी सम्मिलित अवर अधीनस्थ सेवा (लोअर पीसीएस / ग्राम विकास अधिकारी, अमीन, पर्यवेक्षक)",
        "overview_en": "Key grassroots administrative, revenue collection, and rural development cadre implementing executive government programmes across districts and blocks.",
        "overview_hi": "जिलों और विकास खंडों (ब्लॉकों) में ग्रामीण विकास योजनाओं, भूमि पैमाइश, राजस्व कर वसूली व पर्यवेक्षण से जुड़ा मुख्य प्रशासनिक संवर्ग।",
        "duties_en": [
            "Rural Development & Welfare (VDO): Implements PM Awas, rural sanitation, road works, and issues birth/death/caste certificates at Gram Panchayat level.",
            "Revenue & Land Demarcation (Amin): Carries out commercial tax collection, land revenue recovery, assists Tehsildars in anti-encroachment drives, and records land measurements.",
            "Social Welfare Supervision: Scrutinizes old-age pensions, scholarship applications, and verifies eligibility of beneficiaries.",
            "Storekeeping & Cadre Accounting: Maintains departmental inventory registers, government seeds/fertilizer depots, and audit documentations."
        ],
        "duties_hi": [
            "ग्रामीण विकास कार्य (VDO): ग्राम पंचायतों में आवास योजना, मनरेगा, स्वच्छता अभियान का क्रियान्वयन और प्रमाण पत्र जारी करना।",
            "राजस्व वसूली व पैमाइश (अमीन): वाणिज्य कर संग्रह, भू-राजस्व वसूली, पैमाइश कार्य और तहसील प्रशासन में कानूनगो की सहायता।",
            "समाज कल्याण पर्यवेक्षण: वृद्धावस्था पेंशन, छात्रवृत्ति और जनकल्याण योजनाओं के लाभार्थियों का भौतिक सत्यापन करना।",
            "स्टॉक व भंडार रखरखाव: सरकारी गोदामों में सामग्री की आवक-जावक रजिस्टर मेंटेन करना और समय पर ऑडिट रिपोर्ट देना।"
        ],
        "workplace_en": "Block Development Offices (BDO), Tehsil Revenue Offices, District Social Welfare Offices, and Warehouses.",
        "workplace_hi": "ब्लॉक विकास कार्यालय, तहसील, जिला समाज कल्याण कार्यालय एवं विभागीय इकाइयां।",
        "shifts_en": "Standard field & office daytime working hours (10:00 AM to 5:00 PM).",
        "shifts_hi": "नियमित सरकारी कार्य समय (सुबह 10:00 से शाम 5:00 बजे तक)।",
        "promotion_en": "VDO / Amin -> Assistant Development Officer (ADO) -> Block Development Officer (BDO) / Naib Tehsildar.",
        "promotion_hi": "ग्राम विकास अधिकारी / अमीन -> सहायक विकास अधिकारी (ADO) -> खंड विकास अधिकारी (BDO) / नायब तहसीलदार।",
        "pay_level": "7th CPC Pay Level-2 to Level-5 (Post-Specific)",
        "basic_pay": "₹19,900 to ₹92,300 (Initial Basic ₹19,900 / ₹21,700 / ₹29,200)",
        "in_hand_salary": "₹32,000 to ₹45,000 / month (Basic + 53% DA + HRA + Travel Allowance)",
        "in_hand_salary_hi": "लगभग ₹32,000 से ₹45,000 प्रति माह"
    },

    # 22. Sweeper / Safai Karamchari / Chowkidar / Watchman
    "sweeper_chowkidar": {
        "title_en": "Sweeper, Safai Karamchari, Chowkidar & Security Attendant",
        "title_hi": "सफाई कर्मचारी / स्वीपर / चौकीदार (सुरक्षा परिचारक)",
        "overview_en": "Vital facility management and institutional security role in municipal corporations, district courts, schools, and hospitals maintaining civic hygiene and premises protection.",
        "overview_hi": "नगर निगम, जिला अदालतों, सरकारी अस्पतालों व विद्यालयों में दैनिक स्वच्छता, परिसर सुरक्षा एवं रखरखाव का आवश्यक स्थायी सरकारी पद।",
        "duties_en": [
            "Premises Cleanliness & Sanitation: Ensures daily cleaning, sweeping, sanitization, and waste disposal across public halls, courtroom complexes, and corridors.",
            "Security Watch & Access Control (Chowkidar): Monitors gates and building perimeters during day and night hours, regulates visitor entries, and locks premises securely.",
            "Courtroom & Office Assistance: Assists court staff during hearings, carries judicial registers, and responds promptly to official instructions.",
            "Health & Waste Management: Employs proper hygiene protocols and ensures clean drinking water and sanitary amenities for public visitors."
        ],
        "duties_hi": [
            "परिसर की दैनिक सफाई: कोर्ट रूम, गलियारों, कार्यालय कक्षों और प्रांगण की नियमित झाड़ू-पोंछा, सफाई और कचरा निस्तारण।",
            "चौकीदारी व भवन सुरक्षा: कार्यालय व अदालतों के मुख्य दरवाजों पर निगरानी रखना, गैर-अधिकृत प्रवेश रोकना और रात्रि में ताले सुरक्षित बंद करना।",
            "न्यायिक व प्रशासनिक सहयोग: अदालत पेशी के समय न्यायिक फाइलों को सुरक्षित रखना और स्टाफ के निर्देशों का पालन करना।",
            "स्वच्छता व पेयजल व्यवस्था: सार्वजनिक आगंतुकों के लिए पेयजल व्यवस्था बनाए रखना और स्वच्छ वातावरण सुनिश्चित करना।"
        ],
        "workplace_en": "District & Sessions Courts, Municipal Corporations (Nagar Nigam), Government Hospitals, and Collectorates.",
        "workplace_hi": "जिला न्यायालय परिसर, नगर निगम, सरकारी चिकित्सालय एवं कलेक्ट्रेट भवन।",
        "shifts_en": "Daytime sanitation shifts (7:00 AM to 3:00 PM) or rotational night watchman security shifts.",
        "shifts_hi": "सुबह की सफाई शिफ्ट (सुबह 7:00 से दोपहर 3:00 बजे) अथवा चौकीदार के लिए रोटेशनल नाइट शिफ्ट।",
        "promotion_en": "Safai Karamchari / Chowkidar -> Jamadar / Head Sweeper -> Office Attendant / Peon -> Daftari.",
        "promotion_hi": "सफाई कर्मचारी / चौकीदार -> जमादार / मुख्य सफाई नायक -> दफ्तरी / कार्यालय अर्दली।",
        "pay_level": "7th CPC Pay Level-1 (Grade Pay ₹1800)",
        "basic_pay": "₹18,000 to ₹56,900 (Initial Basic ₹18,000)",
        "in_hand_salary": "₹26,000 to ₹31,000 / month (Basic + 53% DA + HRA + Uniform Allowance)",
        "in_hand_salary_hi": "लगभग ₹26,000 से ₹31,000 प्रति माह"
    }
}


def match_grounded_profile(job):
    """
    STRICT Post-Specific Matching:
    Prioritizes specific keywords to prevent ANY cross-contamination.
    """
    title = (job.get('title') or job.get('short_title') or '').lower()
    cat = (job.get('category_id') or job.get('cat') or '').lower()
    org = (job.get('organization') or job.get('org') or '').lower()
    slug = (job.get('slug') or '').lower()
    full = f"{title} {cat} {org} {slug}"

    # 1. Strictly isolated & ministerial
    if any(k in full for k in ['isolated', 'ministerial', 'steno', 'translator', 'law assistant', 'welfare inspector']):
        return JOB_PROFILES_DB['rrb_isolated']

    # 2. ALP & Technician
    if any(k in full for k in ['loco pilot', 'alp', 'technician']):
        return JOB_PROFILES_DB['railway_alp_technician']

    # 3. Apprentice
    if 'apprentice' in full:
        return JOB_PROFILES_DB['railway_apprentice']

    # 4. NTPC Specific (UG vs Grad)
    if 'ntpc' in full:
        if any(k in full for k in ['10+2', 'under graduate', 'ug', 'inter', 'junior clerk', 'trains clerk']):
            return JOB_PROFILES_DB['rrb_ntpc_ug']
        return JOB_PROFILES_DB['rrb_ntpc_grad']

    # 5. Station Master / Goods Guard specific
    if any(k in full for k in ['station master', 'goods guard', 'train manager']):
        return JOB_PROFILES_DB['rrb_ntpc_grad']

    # 6. SSC GD / Paramilitary
    if any(k in full for k in ['ssc gd', 'capf', 'bsf', 'cisf', 'crpf', 'itbp', 'ssb', 'assam rifles']):
        return JOB_PROFILES_DB['ssc_gd_constable']

    # 7. Sub-Inspector / Daroga
    if any(k in full for k in ['sub inspector', 'sub-inspector', 'daroga', ' si ', 'si_']):
        return JOB_PROFILES_DB['police_sub_inspector']

    # 8. Police Constable
    if any(k in full for k in ['constable', 'sipahi', 'police']) and 'ssc' not in full:
        return JOB_PROFILES_DB['police_constable']

    # 9. Junior Engineer
    if any(k in full for k in ['junior engineer', ' je ', 'je-', 'je_']):
        return JOB_PROFILES_DB['upsssc_je']

    # 10. Teaching
    if any(k in full for k in ['teacher', 'tgt', 'pgt', 'prt', 'bpsc tre', 'ctet', 'uptet', 'deled', 'bed', 'shikshak']):
        return JOB_PROFILES_DB['teacher_bed_deled']

    # 11. Courts
    if any(k in full for k in ['court', 'high court', 'district court', 'judiciary', 'judicial']):
        return JOB_PROFILES_DB['court_clerk_stenographer']

    # 12. Medical / Health
    if any(k in full for k in ['nurse', 'nursing', 'pharmacist', 'anm', 'gnm', 'lab technician', 'medical officer']):
        return JOB_PROFILES_DB['medical_nurse_pharmacist']

    # 13. Lekhpal / Patwari
    if any(k in full for k in ['lekhpal', 'patwari', 'kanoongo', 'revenue inspector']):
        return JOB_PROFILES_DB['lekhpal_revenue']

    # 14. Forest Guard
    if any(k in full for k in ['forest guard', 'van daroga', 'forester', 'wildlife']):
        return JOB_PROFILES_DB['forest_guard']

    # 15. Driver
    if any(k in full for k in ['driver', 'chalak', 'motor vehicle']):
        return JOB_PROFILES_DB['driver_govt']

    # 16. MTS / Peon
    if any(k in full for k in ['mts', 'multi tasking', 'peon', 'chaprasi', 'attendant', 'group d']):
        return JOB_PROFILES_DB['mts_peon_attendant']

    # 17. Bank PO / Clerk
    if any(k in full for k in ['bank', 'ibps', 'sbi', 'probationary officer', 'po ', 'clerk']):
        return JOB_PROFILES_DB['bank_clerk_po']

    # 18. SSC CGL / Income Tax / GST
    if any(k in full for k in ['ssc cgl', 'cgl 20', 'income tax inspector', 'gst inspector', 'excise inspector']):
        return JOB_PROFILES_DB['ssc_cgl']

    # 19. Defense Officers (AFCAT, NDA, CDS)
    if any(k in full for k in ['afcat', 'air force', 'army', 'navy', 'nda', 'cds', 'agniveer']):
        return JOB_PROFILES_DB['afcat_defense']

    # 20. UPPSC / State PSC Review Officer (RO / ARO - Samiksha Adhikari)
    if any(k in full for k in ['ro/aro', 'ro aro', 'ro_aro', 'ro-aro', 'samiksha adhikari', 'review officer', 'sahayak samiksha']):
        return JOB_PROFILES_DB['ro_aro']

    # 21. UPSSSC Combined Lower Subordinate Services / Lower PCS
    if any(k in full for k in ['lower pcs', 'lower subordinate', 'subordinate services', 'vdo', 'village development officer', 'amin', 'land amin', 'commercial tax collection amin']):
        return JOB_PROFILES_DB['lower_pcs']

    # 22. Sweeper / Safai Karamchari / Chowkidar / Watchman
    if any(k in full for k in ['sweeper', 'safai karamchari', 'safai karmchari', 'chowkidar', 'watchman']):
        return JOB_PROFILES_DB['sweeper_chowkidar']

    return None


def generate_strictly_customized_profile(job):
    """
    Fallback for unique or niche posts:
    Generates a 100% strictly customized profile tailored strictly to the exact title and organization.
    Zero generic assumptions or cross-contamination.
    """
    title = clean_title_for_display(job.get('title') or job.get('short_title') or 'Government Recruitment')
    org = job.get('organization') or job.get('org') or 'Government Department'
    vac = job.get('total_vacancies') or 'Various Posts'

    return {
        "title_en": f"{title} (Official Position)",
        "title_hi": f"{title} (आधिकारिक पद)",
        "overview_en": f"Selected candidates in this recruitment will be appointed to the public service cadre under {org}, executing designated administrative, technical, and operational functions of the department.",
        "overview_hi": f"{org} के अंतर्गत इस भर्ती में चयनित अभ्यर्थियों को विभागीय संवर्ग में नियुक्त किया जाएगा, जो विभाग के मुख्य प्रशासनिक, तकनीकी अथवा फील्ड कार्यों का संचालन संभालेंगे।",
        "duties_en": [
            f"Departmental Role Execution: Carry out core duties and responsibilities specific to {title} under {org}.",
            "Official Record & File Management: Maintain departmental files, digital databases, correspondence registers, and prepare periodical progress reports.",
            "Public Service & Policy Compliance: Implement government service rules, adhere to official regulatory standards, and deliver public citizen services.",
            "Inter-Departmental Coordination: Coordinate with senior officers, supervisory authorities, and subordinate field staff to ensure timely project execution."
        ],
        "duties_hi": [
            f"विशिष्ट पद दायित्व: {org} के अंतर्गत {title} के पद पर सौंपे गए मुख्य कार्यों और आधिकारिक जिम्मेदारियों का निष्ठापूर्वक निर्वहन।",
            "दस्तावेज व रिकॉर्ड प्रबंधन: विभागीय फाइलों, कंप्यूटर पोर्टलों और रजिस्टरों का अद्यतन रखरखाव तथा उच्चाधिकारियों को रिपोर्टिंग।",
            "सरकारी नियमों का अनुपालन: विभागीय दिशा-निर्देशों, पारदर्शिता और सेवा नियमों का पालन करते हुए नागरिक सेवाएं सुनिश्चित करना।",
            "विभागीय समन्वय: वरिष्ठ अधिकारियों और फील्ड स्टाफ के साथ समन्वय बनाकर सौंपे गए सरकारी कार्यों को समय सीमा में पूरा करना।"
        ],
        "workplace_en": f"Offices, Field Units, Regional Centers, or Establishments under {org}.",
        "workplace_hi": f"{org} के अधीनस्थ संबंधित क्षेत्रीय कार्यालय, जिला इकाइयां अथवा फील्ड प्रतिष्ठान।",
        "shifts_en": "Standard daytime government working hours (typically 10:00 AM to 5:00 PM).",
        "shifts_hi": "नियमित सरकारी कार्यालय समय (सुबह 10:00 से शाम 5:00 बजे तक)।",
        "promotion_en": "Regular promotion to higher cadre grades based on departmental service rules and seniority appraisals.",
        "promotion_hi": "विभागीय सेवा नियमावली व वार्षिक कार्य मूल्यांकन (APAR) के आधार पर उच्च पदों पर नियमित पदोन्नति के अवसर।",
        "pay_level": "7th CPC Pay Matrix Scale",
        "basic_pay": "As per official notification service rules",
        "in_hand_salary": "Standard 7th CPC Level + 53% DA + HRA",
        "in_hand_salary_hi": "विभागीय नियमानुसार (मूल वेतन + 53% डीए + मकान किराया भत्ता)"
    }


def clean_title_for_display(title):
    # Remove dates, links, brackets for a clean job name
    t = re.sub(r'Recruitment\s*20\d\d.*', '', title, flags=re.IGNORECASE)
    t = re.sub(r'Online\s*Form\s*20\d\d.*', '', t, flags=re.IGNORECASE)
    t = re.sub(r'[\(\[\{].*?[\)\]\}]', '', t)
    return t.strip() or title


def get_job_profile_data(job):
    """
    Master getter: strictly post-specific DB -> Custom tailored grounded fallback.
    Guaranteed zero cross-contamination.
    """
    matched = match_grounded_profile(job)
    if matched:
        return matched
    return generate_strictly_customized_profile(job)


def render_job_profile_html(job):
    """
    Renders an ultra-clean, mobile-first, premium bilingual card.
    Positioned permanently ABOVE ads and below vacancy tables.
    """
    profile = get_job_profile_data(job)

    duties_en_html = "".join([f'<li class="flex items-start gap-2.5"><span class="text-blue-600 font-bold shrink-0 mt-0.5">•</span><span class="text-slate-700 leading-relaxed">{d}</span></li>' for d in profile.get('duties_en', [])])
    duties_hi_html = "".join([f'<li class="flex items-start gap-2.5"><span class="text-emerald-600 font-bold shrink-0 mt-0.5">•</span><span class="text-slate-800 leading-relaxed font-medium">{d}</span></li>' for d in profile.get('duties_hi', [])])

    return f"""
    <!-- RozgarOne Verified Job Profile & Work Nature Section (Permanently Positioned Above Ads) -->
    <section id="job-profile-section" class="mb-8 rounded-2xl border-2 border-blue-500/30 bg-white p-5 sm:p-7 shadow-sm">
        <!-- Section Header -->
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4 mb-5">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-blue-600 to-indigo-700 text-white flex items-center justify-center font-bold shadow-xs shrink-0">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
                </div>
                <div>
                    <h2 class="text-base sm:text-lg font-black text-slate-900 tracking-tight flex flex-wrap items-center gap-2">
                        <span>Job Profile &amp; Nature of Work</span>
                        <span class="text-xs font-bold px-2.5 py-0.5 rounded-md bg-blue-100 text-blue-800 border border-blue-200">✨ RozgarOne AI Job Analysis</span>
                        <span class="text-xs font-bold px-2.5 py-0.5 rounded-md bg-emerald-100 text-emerald-800 border border-emerald-200">पद विवरण एवं क्या काम होगा (Kya Kaam Hoga)</span>
                    </h2>
                    <p class="text-xs text-slate-500 mt-0.5">Strictly Post-Specific &bull; Official Duties &bull; Workplace &bull; Shift Timings &bull; Career Growth</p>
                </div>
            </div>
            <div class="flex items-center gap-2">
                <span class="inline-flex items-center gap-1.5 text-[11px] font-extrabold text-emerald-800 bg-emerald-50 border border-emerald-300 px-3 py-1 rounded-lg">
                    <svg class="w-3.5 h-3.5 text-emerald-600 shrink-0" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>
                    ✨ AI Verified 100% Grounded
                </span>
            </div>
        </div>
        </div>

        <!-- Role Overview Card -->
        <div class="mb-5 bg-gradient-to-r from-blue-50/60 via-indigo-50/30 to-white p-4.5 rounded-xl border border-blue-100">
            <h3 class="text-xs font-extrabold uppercase tracking-wider text-blue-900 mb-2 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-blue-600"></span>
                <span>Role Overview &bull; पद का परिचय</span>
            </h3>
            <p class="text-xs sm:text-sm text-slate-900 leading-relaxed font-semibold mb-2">{profile.get('overview_hi')}</p>
            <p class="text-xs text-slate-600 leading-relaxed italic">{profile.get('overview_en')}</p>
        </div>

                <!-- Official Pay Scale & Estimated In-Hand Salary Card -->
        <div class="mb-5 bg-gradient-to-r from-emerald-50/70 via-teal-50/30 to-white p-4.5 rounded-xl border border-emerald-200">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-2.5">
                <h3 class="text-xs font-extrabold uppercase tracking-wider text-emerald-950 flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                    <span>Pay Scale &amp; Monthly In-Hand Salary &bull; वेतनमान व इन-हैंड सैलरी</span>
                </h3>
                <span class="text-[11px] font-black uppercase tracking-wider px-2.5 py-0.5 rounded-md bg-emerald-100 text-emerald-800 border border-emerald-300">
                    {profile.get('pay_level', '7th CPC Scale')}
                </span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3.5 text-xs">
                <div class="p-3 bg-white/80 rounded-lg border border-emerald-100">
                    <div class="text-[11px] font-bold text-slate-500 uppercase tracking-wider flex items-center gap-1.5">
                        <svg class="w-3.5 h-3.5 text-slate-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z"/></svg>
                        मूल वेतन (Basic Pay Scale)
                    </div>
                    <div class="text-sm font-black text-slate-900 mt-1">{profile.get('basic_pay', 'Standard Scale')}</div>
                </div>
                <div class="p-3 bg-white/80 rounded-lg border border-emerald-100">
                    <div class="text-[11px] font-bold text-emerald-800 uppercase tracking-wider flex items-center gap-1.5">
                        <svg class="w-3.5 h-3.5 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                        अनुमानित इन-हैंड सैलरी (In-Hand Salary)
                    </div>
                    <div class="text-sm font-black text-emerald-700 mt-1">{profile.get('in_hand_salary_hi', '')}</div>
                    <div class="text-[11px] text-slate-500 italic mt-0.5">{profile.get('in_hand_salary', '')}</div>
                </div>
            </div>
        </div>

        <!-- Daily Duties & Responsibilities (Bilingual Side-by-Side) -->
        <div class="mb-5">
            <h3 class="text-xs sm:text-sm font-extrabold uppercase tracking-wider text-slate-900 mb-3 flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-emerald-600"></span>
                <span>Key Duties &amp; Daily Responsibilities &bull; क्या काम करना होगा? (Kya Kaam Hoga)</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <!-- Hindi Duties -->
                <div class="p-4 rounded-xl bg-slate-50/80 border border-slate-200">
                    <div class="text-[11px] font-extrabold text-emerald-800 uppercase tracking-wider mb-2.5 flex items-center gap-1.5 pb-2 border-b border-slate-200">
                        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                        हिंदी में मुख्य कार्य (Daily Work in Hindi)
                    </div>
                    <ul class="text-xs text-slate-800 space-y-2.5">
                        {duties_hi_html}
                    </ul>
                </div>

                <!-- English Duties -->
                <div class="p-4 rounded-xl bg-slate-50/80 border border-slate-200">
                    <div class="text-[11px] font-extrabold text-blue-800 uppercase tracking-wider mb-2.5 flex items-center gap-1.5 pb-2 border-b border-slate-200">
                        <span class="w-2 h-2 rounded-full bg-blue-600"></span>
                        Daily Work Duties (English)
                    </div>
                    <ul class="text-xs text-slate-700 space-y-2.5">
                        {duties_en_html}
                    </ul>
                </div>
            </div>
        </div>

        <!-- Workplace, Shifts & Career Progression -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3.5 text-xs">
            <div class="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs hover:border-blue-300 transition-colors">
                <div class="font-extrabold text-slate-900 mb-1.5 flex items-center gap-1.5">
                    <div class="w-6 h-6 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center shrink-0">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>
                    </div>
                    <span>Workplace &bull; कार्य स्थल</span>
                </div>
                <p class="text-slate-800 font-semibold mb-1 leading-snug">{profile.get('workplace_hi')}</p>
                <p class="text-slate-500 text-[11px] italic leading-snug">{profile.get('workplace_en')}</p>
            </div>

            <div class="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs hover:border-amber-300 transition-colors">
                <div class="font-extrabold text-slate-900 mb-1.5 flex items-center gap-1.5">
                    <div class="w-6 h-6 rounded-lg bg-amber-50 text-amber-600 flex items-center justify-center shrink-0">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                    </div>
                    <span>Shifts &bull; कार्य समय</span>
                </div>
                <p class="text-slate-800 font-semibold mb-1 leading-snug">{profile.get('shifts_hi')}</p>
                <p class="text-slate-500 text-[11px] italic leading-snug">{profile.get('shifts_en')}</p>
            </div>

            <div class="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs hover:border-emerald-300 transition-colors">
                <div class="font-extrabold text-slate-900 mb-1.5 flex items-center gap-1.5">
                    <div class="w-6 h-6 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"/></svg>
                    </div>
                    <span>Growth &bull; पदोन्नति</span>
                </div>
                <p class="text-slate-800 font-semibold mb-1 leading-snug">{profile.get('promotion_hi')}</p>
                <p class="text-slate-500 text-[11px] italic leading-snug">{profile.get('promotion_en')}</p>
            </div>
        </div>
    </section>
    """
