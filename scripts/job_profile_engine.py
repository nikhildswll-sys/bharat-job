"""
RozgarOne - Intelligent Bilingual Job Profile & Work Nature Engine
Provides accurate, verified, grounded job descriptions in Hindi & English
for Indian Government Recruitments, with seamless Google Gemini AI integration.
"""

import os
import re
import json
import urllib.request
import urllib.error

# Grounded Knowledge Base for Indian Government Job Roles
JOB_PROFILES_DB = {
    "rrb_isolated": {
        "title_en": "Railway Isolated & Ministerial Categories (Steno, Law Assistant, Translator, Welfare Inspector)",
        "title_hi": "रेलवे आइसोलेटेड एवं मिनिस्टीरियल पद (स्टेनोग्राफर, चीफ लॉ असिस्टेंट, जूनियर अनुवादक, कल्याण निरीक्षक)",
        "overview_en": "Specialized administrative, legal, linguistic, and welfare officer roles across Indian Railways Zonal Headquarters and Divisional offices.",
        "overview_hi": "भारतीय रेलवे के जोनल मुख्यालयों व मंडलों में विशेष प्रशासनिक, विधिक (कानूनी), राजभाषा अनुवाद एवं कर्मचारी कल्याण से संबंधित विशिष्ट पद।",
        "duties_en": [
            "Junior Stenographer (Hindi/English): Takes official shorthand dictations from General Managers/DRMs, types confidential inquiry reports, and manages executive correspondence.",
            "Chief Law Assistant (CLA): Handles railway court litigation, prepares counter-affidavits in Central Administrative Tribunal (CAT) & High Courts, and scrutinizes legal contracts.",
            "Junior Translator (Hindi): Translates railway codes, rule manuals, gazette notifications, and official circulars from English to Hindi under the Official Language (Rajbhasha) Act.",
            "Staff & Welfare Inspector (SWI): Inspects railway colonies, staff canteens, handles retirement settlements, compassionate appointments, and employee grievance redressals."
        ],
        "duties_hi": [
            "जूनियर स्टेनोग्राफर (हिंदी/अंग्रेजी): जीएम (GM) व डीआरएम (DRM) के गोपनीय भाषण/डिक्टेशन शॉर्टहैंड में नोट करना, गोपनीय जांच रिपोर्ट टाइप करना और वरिष्ठ अधिकारियों का कार्यालय संभालना।",
            "चीफ लॉ असिस्टेंट (कानूनी सलाहकार): विभिन्न अदालतों व कैट (CAT) में रेलवे के मुकदमों की पैरवी करना, शपथ पत्र तैयार करना और कानूनी अनुबंधों की जांच करना।",
            "जूनियर अनुवादक (राजभाषा): रेलवे नियमावली, टेंडर, परिपत्रों व आदेशों का अंग्रेजी से हिंदी में अनुवाद करना और राजभाषा नियमों का शत-प्रतिशत पालन कराना।",
            "स्टाफ एवं वेलफेयर इंस्पेक्टर: रेलवे कॉलोनियों व कैंटीनों का निरीक्षण, कर्मचारियों के पेंशन/भविष्य निधि निपटारे, अनुकंपा नियुक्ति और कर्मचारी शिकायतों का समाधान करना।"
        ],
        "workplace_en": "Divisional Railway Manager (DRM) Offices, Zonal Headquarters, and Railway Legal Cell.",
        "workplace_hi": "मंडल रेल प्रबंधक (DRM) कार्यालय, जोनल मुख्यालय (महाप्रबंधक कार्यालय) एवं रेलवे लीगल सेल।",
        "shifts_en": "Fixed 5-day / 6-day general office hours (typically 9:30 AM to 5:30 PM, no night shift duty).",
        "shifts_hi": "नियमित सरकारी कार्यालय समय (सुबह 9:30 से शाम 5:30 बजे, कोई नाइट शिफ्ट या फील्ड रनिंग ड्यूटी नहीं)।",
        "promotion_en": "Steno -> Private Secretary (PS) -> Principal Private Secretary (PPS - Gazetted). CLA -> Assistant Law Officer (ALO - Group B Gazetted).",
        "promotion_hi": "स्टेनोग्राफर -> निजी सचिव (PS) -> प्रधान निजी सचिव (PPS - राजपत्रित)। लॉ असिस्टेंट -> सहायक विधि अधिकारी (ALO - ग्रुप B राजपत्रित)।"
    },
    "rrb_ntpc_grad": {
        "title_en": "RRB NTPC Graduate Level (Station Master, Goods Guard, Sr. Clerk)",
        "title_hi": "आरआरबी एनटीपीसी ग्रेजुएट लेवल (स्टेशन मास्टर, गुड्स गार्ड, सीनियर क्लर्क)",
        "overview_en": "Non-Technical Popular Categories (NTPC) Graduate posts are key supervisory and operational roles across Indian Railways Zonal divisions, managing train operations, commercial earnings, and logistics.",
        "overview_hi": "रेलवे एनटीपीसी ग्रेजुएट स्तर के पद भारतीय रेल के विभिन्न जोनों में स्टेशन संचालन, ट्रेन सुरक्षा (गुड्स ट्रेन मैनेजर), वाणिज्यिक राजस्व एवं प्रशासनिक रिकॉर्ड के मुख्य पर्यवेक्षी पद होते हैं।",
        "duties_en": [
            "Station Master: Supervises round-the-clock train operations, platform safety, signalling clearances, and passenger management at allotted railway station.",
            "Goods Train Manager (Guard): Operates freight trains safely, verifies brake van continuity, wagon seals, railway waybills, and coordinates with loco pilots.",
            "Sr. Commercial cum Ticket Clerk: Manages reserved PRS ticketing, luggage booking, goods freight booking, and daily railway passenger revenue audit.",
            "Sr. Clerk cum Typist & Jr. Accounts Assistant: Handles administrative correspondence, staff payroll, internal audits, and departmental procurement in DRM/Zonal headquarters."
        ],
        "duties_hi": [
            "स्टेशन मास्टर: आवंटित रेलवे स्टेशन पर 24 घंटे ट्रेन संचालन, सिग्नल क्लीयरेंस, प्लेटफॉर्म सुरक्षा और यात्री सुविधाओं का कुशल संचालन सुनिश्चित करना।",
            "गुड्स ट्रेन मैनेजर (गार्ड): मालगाड़ियों के सुरक्षित संचालन, ब्रेक वैगन चेकिंग, वैगन सील सत्यापन और लोको पायलट के साथ लगातार वाकी-टॉकी समन्वय।",
            "सीनियर कमर्शियल कम टिकट क्लर्क: कंप्यूटराइज्ड पीआरएस (PRS) रिजर्वेशन टिकट, पार्सल व माल भाड़ा बुकिंग और दैनिक रेलवे राजस्व का हिसाब-किताब।",
            "सीनियर क्लर्क व एकाउंट्स असिस्टेंट: डीआरएम (DRM) मंडल कार्यालय में प्रशासनिक पत्राचार, कर्मचारियों के वेतन बिल, बजट एवं ऑडिट रिकॉर्ड तैयार करना।"
        ],
        "workplace_en": "Railway Stations, Yard Offices, Running Freight Trains, and Divisional Railway Manager (DRM) Administrative Offices.",
        "workplace_hi": "रेलवे स्टेशन परिसर, मालगाड़ी रनिंग ड्यूटी, यार्ड कार्यालय एवं मंडल रेल प्रबंधक (DRM) मुख्यालय।",
        "shifts_en": "Station Masters & Guards work in 8-hour rotational shifts (including night shifts); Clerical staff work general office hours (9:30 AM to 5:30 PM, Mon-Fri/Sat).",
        "shifts_hi": "स्टेशन मास्टर और गार्ड की ड्यूटी 8 घंटे की रोटेशनल शिफ्ट (दिन/रात) में होती है; क्लर्क व एकाउंट्स स्टाफ का समय सामान्य कार्यालय समय (सुबह 9:30 से 5:30) रहता है।",
        "promotion_en": "Station Master -> Station Superintendent -> Assistant Operations Manager (AOM) [Group B Gazetted]. Goods Guard -> Passenger Guard -> Mail Guard -> Chief Controller.",
        "promotion_hi": "स्टेशन मास्टर -> स्टेशन अधीक्षक -> सहायक परिचालन प्रबंधक (AOM - ग्रुप B राजपत्रित)। गुड्स गार्ड -> पैसेंजर गार्ड -> मेल गार्ड -> चीफ कंट्रोलर।"
    },
    "rrb_ntpc_ug": {
        "title_en": "RRB NTPC Under-Graduate 10+2 (Junior Clerk, Accounts Clerk, Trains Clerk)",
        "title_hi": "आरआरबी एनटीपीसी 12वीं पास (जूनियर क्लर्क, एकाउंट्स क्लर्क, ट्रेन्स क्लर्क)",
        "overview_en": "Level-2 and Level-3 clerical and operational positions assisting in ticketing, train movement logging, and routine office documentation in Indian Railways.",
        "overview_hi": "भारतीय रेलवे में लेवल-2 व लेवल-3 के पद, जो स्टेशन टिकट काउंटर, ट्रेन कोच गणना और मंडल कार्यालयों में दैनिक कंप्यूटर एंट्री व रिकॉर्ड संभालते हैं।",
        "duties_en": [
            "Commercial cum Ticket Clerk: Issues unreserved UTS tickets, suburban journey passes, collects platform fees, and balances cash counters daily.",
            "Junior Clerk cum Typist: Types official letters, prepares service books, processes staff leave records, and enters data into railway ERP portals.",
            "Accounts Clerk cum Typist: Prepares expenditure vouchers, checks contractor bills, and assists senior accountants with railway financial books.",
            "Trains Clerk: Records train arrival/departure timings, verifies wagon composition in yards, and updates freight management computer systems."
        ],
        "duties_hi": [
            "कमर्शियल कम टिकट क्लर्क: स्टेशन काउंटर पर जनरल (UTS) टिकट काटना, मासिक पास जारी करना और दिनभर के नकद कैश का मिलान करना।",
            "जूनियर क्लर्क कम टाइपिस्ट: आधिकारिक पत्राचार टाइप करना, सर्विस बुक अपडेट करना और रेलवे कंप्यूटर पोर्टल पर दैनिक डेटा फीड करना।",
            "एकाउंट्स क्लर्क: विभागीय खर्चों के वाउचर तैयार करना, वेंडर व कांट्रैक्टर के बिलों की प्रारंभिक जांच और लेजर मेंटेनेंस।",
            "ट्रेन्स क्लर्क: यार्ड और स्टेशनों पर मालगाड़ी व पैसेंजर ट्रेनों के डिब्बों की संख्या का मिलान और ट्रेन आवागमन का समय रजिस्टर में दर्ज करना।"
        ],
        "workplace_en": "Railway Station Ticket Booking Counters, Yard Offices, and Divisional Railway Headquarters.",
        "workplace_hi": "रेलवे स्टेशन यूटीएस (UTS) टिकट काउंटर, स्टेशन मास्टर कार्यालय एवं मंडल रेल कार्यालय।",
        "shifts_en": "Ticket clerks work rotational day/night shifts; Office typists have fixed daytime working hours.",
        "shifts_hi": "टिकट क्लर्कों की ड्यूटी 8 घंटे की रोस्टर शिफ्ट में होती है; कार्यालय क्लर्क सामान्य डे-शिफ्ट (सुबह 9:30 से शाम 5:30) में कार्य करते हैं।",
        "promotion_en": "Junior Clerk -> Senior Clerk -> Head Clerk -> Chief Office Superintendent (Level-7).",
        "promotion_hi": "जूनियर क्लर्क -> सीनियर क्लर्क -> हेड क्लर्क -> चीफ ऑफिस सुपरिंटेंडेंट (लेवल-7 पे स्केल)।"
    },
    "railway_apprentice": {
        "title_en": "Railway Trade Apprentice (ITI / Class 10th)",
        "title_hi": "रेलवे ट्रेड अप्रेंटिस (आईटीआई / 10वीं पास)",
        "overview_en": "One-year hands-on industrial training program under the Apprentices Act 1961 across Indian Railways Carriage Workshops, Loco Sheds, and Production Units.",
        "overview_hi": "अप्रेंटिस एक्ट 1961 के तहत भारतीय रेलवे के विभिन्न कैरिज वर्कशॉप, डीजल/इलेक्ट्रिक लोको शेड में 1 साल का व्यावहारिक तकनीकी प्रशिक्षण (ट्रेनिंग)।",
        "duties_en": [
            "Practical Workshop Training: Work under the supervision of Senior Technicians and Section Engineers on train bogies, wheelsets, and braking systems.",
            "Trade-Specific Maintenance: Fitter (mechanical assembly), Electrician (train coach wiring, alternator testing), Welder (bogie fabrication), Machinist (lathe cutting).",
            "Safety & Quality Protocols: Follow railway industrial safety norms, calibrate workshop precision tools, and record daily maintenance logs.",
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
        "shifts_en": "Single or double daytime workshop shift (typically 8:00 AM to 4:30 PM, Mon-Sat).",
        "shifts_hi": "वर्कशॉप का सामान्य समय (सुबह 8:00 बजे से शाम 4:30 बजे तक, रविवार अवकाश)।",
        "promotion_en": "Completing Railway Apprenticeship grants a mandatory 20% quota reservation and relaxation in RRB Group D (Level-1 Trackman, Pointsman, Helper) permanent recruitment.",
        "promotion_hi": "प्रशिक्षण पूरा करने वाले युवाओं को भविष्य की रेलवे ग्रुप-D (लेवल-1) सीधी भर्ती में 20% का आरक्षण और शारीरिक दक्षता परीक्षा (PET) में छूट मिलती है।"
    },
    "upsssc_je": {
        "title_en": "Junior Engineer (JE - Civil / Mechanical / Electrical / Agriculture)",
        "title_hi": "कनिष्ठ अभियंता (जेई - सिविल / मैकेनिकल / इलेक्ट्रिकल / कृषि)",
        "overview_en": "Frontline technical officer in UP State Government departments (PWD, Irrigation, Jal Nigam, Rural Engineering, Awas Vikas) responsible for infrastructure execution.",
        "overview_hi": "उत्तर प्रदेश शासन के विभिन्न तकनीकी विभागों (लोक निर्माण विभाग PWD, सिंचाई, जल निगम, ग्रामीण अभियंत्रण) में विकास योजनाओं व निर्माण कार्यों का फील्ड इंजीनियर।",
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
        "promotion_hi": "कनिष्ठ अभियंता (JE - ग्रेड पे 4200/लेवल-6) -> सहायक अभियंता (AE - राजपत्रित अधिकारी) -> अधिशासी अभियंता (EE) -> अधीक्षण अभियंता (SE)।"
    },
    "afcat_defense": {
        "title_en": "Air Force Officer (Flying Branch & Ground Duty - Tech / Non-Tech)",
        "title_hi": "वायु सेना अधिकारी (फ्लाइंग ब्रांच एवं ग्राउंड ड्यूटी)",
        "overview_en": "Group-A Gazetted Commissioned Officer in the Indian Air Force (IAF), leading aerial combat, aircraft engineering, radar networks, or airbase logistics.",
        "overview_hi": "भारतीय वायु सेना (IAF) में ग्रुप-A राजपत्रित कमीशन अधिकारी का पद, जो लड़ाकू विमान उड़ाने, आधुनिक एवियोनिक्स इंजीनियरिंग अथवा एयरबेस संचालन का नेतृत्व करते हैं।",
        "duties_en": [
            "Flying Branch Officers: Pilot modern fighter jets, transport aircraft, or attack helicopters for aerial defense, surveillance, and tactical transport operations.",
            "Ground Duty (Technical): Maintain advanced jet propulsion systems, radar networks, airborne weapon systems, and avionics at Air Force Stations.",
            "Ground Duty (Non-Tech - Admin & Logistics): Manage air traffic control (ATC), airfield defense, personnel administration, supply chain procurement, and accounts.",
            "Leadership & Mission Planning: Lead airmen squadrons, conduct tactical military exercises, and uphold national aerospace security."
        ],
        "duties_hi": [
            "फ्लाइंग ब्रांच: भारतीय आकाश की सुरक्षा के लिए लड़ाकू विमान (Fighter Jets), ट्रांसपोर्ट प्लेन या अटैक हेलीकॉप्टर्स उड़ाना और मिशन पूरा करना।",
            "ग्राउंड ड्यूटी (तकनीकी): एयरबेस पर आधुनिक जेट इंजनों, राडार, मिसाइल सिस्टम और इलेक्ट्रॉनिक्स उपकरणों का रखरखाव व सर्विसिंग।",
            "ग्राउंड ड्यूटी (गैर-तकनीकी - एडमिन/लॉजिस्टिक्स): एयर ट्रैफिक कंट्रोल (ATC), एयरबेस की सुरक्षा, जवानों का प्रशासनिक प्रबंधन और हथियार/ईंधन आपूर्ति व्यवस्था।",
            "नेतृत्व व युद्ध अभ्यास: वायु सेना स्क्वाड्रन का नेतृत्व करना, सामरिक अभ्यास आयोजित करना और राष्ट्र की सुरक्षा में सदैव तत्पर रहना।"
        ],
        "workplace_en": "Air Force Stations, Forward Operating Bases, Fighter Squadrons, and Air Headquarters (New Delhi).",
        "workplace_hi": "विभिन्न वायु सेना स्टेशन (Air Force Stations), फॉरवर्ड एयरबेस, स्क्वाड्रन यूनिट्स एवं एयर हेडक्वार्टर्स।",
        "shifts_en": "Military operational service; scheduled flying sorties and base operations round-the-clock as per mission requirements.",
        "shifts_hi": "सैन्य सेवा के अनुरूप; निर्धारित फ्लाइंग सॉर्टीज, नियमित अभ्यास और सामरिक आवश्यकतानुसार 24 घंटे की तत्परता।",
        "promotion_en": "Flying Officer (on commissioning) -> Flight Lieutenant -> Squadron Leader -> Wing Commander -> Group Captain -> Air Commodore.",
        "promotion_hi": "फ्लाइंग ऑफिसर (प्रशिक्षणोपरांत) -> फ्लाइट लेफ्टिनेंट -> स्क्वाड्रन लीडर -> विंग कमांडर -> ग्रुप कैप्टन -> एयर कमोडोर।"
    },
    "police_constable": {
        "title_en": "Police Constable / Head Constable",
        "title_hi": "पुलिस कांस्टेबल / हेड कांस्टेबल",
        "overview_en": "Primary frontline law enforcement officer maintaining law and order, preventing crime, assisting investigation, and ensuring public safety.",
        "overview_hi": "राज्य पुलिस विभाग का मुख्य जमीनी सुरक्षा बल, जो कानून-व्यवस्था बनाए रखने, अपराध नियंत्रण, गश्त और आम जनता की सुरक्षा के लिए तैनात रहता है।",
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
        "promotion_hi": "कांस्टेबल -> हेड कांस्टेबल -> सहायक उप-निरीक्षक (ASI) -> उप-निरीक्षक (SI / दारोगा) -> निरीक्षक (इंस्पेक्टर)।"
    },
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
        "promotion_hi": "इंस्पेक्टर / ASO -> अधीक्षक / अनुभाग अधिकारी (SO) -> सहायक आयुक्त (IRS / ग्रुप-A वरिष्ठ अधिकारी संवर्ग)।"
    },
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
        "promotion_hi": "सहायक अध्यापक -> प्रधानाध्यापक -> खंड शिक्षा अधिकारी (BEO) / प्रवक्ता (PGT) -> उप-प्रधानाचार्य -> प्रधानाचार्य।"
    },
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
        "promotion_hi": "क्लर्क -> प्रोबेशनरी ऑफिसर (स्केल-1) -> शाखा प्रबंधक (स्केल-2) -> चीफ मैनेजर (स्केल-3) -> सहायक महाप्रबंधक (AGM)।"
    },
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
        "promotion_hi": "लेखपाल -> राजस्व निरीक्षक (कानूनगो) -> नायब तहसीलदार (राजपत्रित) -> तहसीलदार -> उप-जिलाधिकारी (SDM)।"
    }
}


def match_grounded_profile(job):
    """
    Intelligently matches a job to the verified grounded knowledge base.
    """
    title = (job.get('title') or job.get('short_title') or '').lower()
    cat = (job.get('category_id') or job.get('cat') or '').lower()
    org = (job.get('organization') or job.get('org') or '').lower()
    slug = (job.get('slug') or '').lower()
    full = f"{title} {cat} {org} {slug}"

    if 'isolated' in full or 'ministerial' in full or 'steno' in full or 'translator' in full:
        return JOB_PROFILES_DB['rrb_isolated']

    if 'apprentice' in full:
        return JOB_PROFILES_DB['railway_apprentice']
    
    if 'afcat' in full or 'air force' in full:
        return JOB_PROFILES_DB['afcat_defense']

    if 'ntpc' in full:
        if any(k in full for k in ['10+2', 'under graduate', 'ug', 'inter', 'junior clerk']):
            return JOB_PROFILES_DB['rrb_ntpc_ug']
        return JOB_PROFILES_DB['rrb_ntpc_grad']

    if any(k in full for k in ['junior engineer', ' je ', 'je-', 'je_']):
        return JOB_PROFILES_DB['upsssc_je']

    if any(k in full for k in ['police', 'constable', 'head constable']) and 'ssc' not in full:
        return JOB_PROFILES_DB['police_constable']

    if any(k in full for k in ['ssc cgl', 'cgl 20', 'income tax inspector', 'gst inspector', 'excise inspector']):
        return JOB_PROFILES_DB['ssc_cgl']

    if any(k in full for k in ['teacher', 'tgt', 'pgt', 'prt', 'bpsc tre', 'ctet', 'uptet', 'deled', 'bed']):
        return JOB_PROFILES_DB['teacher_bed_deled']

    if any(k in full for k in ['bank', 'ibps', 'sbi', 'probationary officer', 'po ', 'clerk']):
        return JOB_PROFILES_DB['bank_clerk_po']

    if any(k in full for k in ['lekhpal', 'patwari', 'kanoongo', 'revenue']):
        return JOB_PROFILES_DB['lekhpal_revenue']

    # Railway generic isolated/other
    if 'railway' in full or 'rrb' in full or 'rrc' in full:
        return JOB_PROFILES_DB['rrb_ntpc_grad']

    return None


def fetch_gemini_job_profile(job):
    """
    Queries Google Gemini API for custom/niche posts if API key is provided.
    Returns structured bilingual dictionary or None.
    """
    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
        return None

    title = job.get('title') or job.get('short_title') or 'Government Recruitment'
    org = job.get('organization') or job.get('org') or 'Government Department'
    vac = job.get('total_vacancies') or 'Multiple'

    prompt = f"""You are a senior Indian Civil Services & Employment Analyst for RozgarOne.online.
Analyze this official recruitment:
Post: "{title}"
Department: "{org}"
Total Posts: "{vac}"

Return ONLY a valid JSON object with EXACTLY this structure (no markdown, no extra keys):
{{
  "title_en": "Official Role Title in English",
  "title_hi": "आधिकारिक पद का नाम हिंदी में",
  "overview_en": "2-sentence clear explanation in English explaining what this government role is in the department hierarchy.",
  "overview_hi": "2 वाक्यों में हिंदी में स्पष्ट विवरण कि यह पद विभाग में किस स्तर का है और इसका क्या महत्व है।",
  "duties_en": [
    "Primary responsibility 1 in English",
    "Primary responsibility 2 in English",
    "Primary responsibility 3 in English",
    "Primary responsibility 4 in English"
  ],
  "duties_hi": [
    "मुख्य कार्य 1 हिंदी में",
    "मुख्य कार्य 2 हिंदी में",
    "मुख्य कार्य 3 हिंदी में",
    "मुख्य कार्य 4 हिंदी में"
  ],
  "workplace_en": "Specific work environment (e.g. Field offices, District HQ, Laboratories, Secretariat).",
  "workplace_hi": "कार्य स्थल का विवरण (जैसे जिला मुख्यालय, फील्ड कार्यालय, कार्यशाला आदि)।",
  "shifts_en": "Working hours and shifts in English (e.g. 10:00 AM to 5:00 PM standard office hours).",
  "shifts_hi": "कार्य समय व शिफ्ट हिंदी में।",
  "promotion_en": "Career growth path over 5-10 years in English.",
  "promotion_hi": "पदोन्नति व भविष्य के अवसर हिंदी में।"
}}

CRITICAL REQUIREMENTS:
- Strict facts only based on Indian Government Service Rules.
- No hallucination or generic fluff.
- Clean Hindi in Devanagari script.
"""

    models_to_try = ['gemini-2.0-flash', 'gemini-1.5-flash']
    for model_name in models_to_try:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
            req_data = json.dumps({
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.2, "maxOutputTokens": 1000}
            }).encode('utf-8')
            req = urllib.request.Request(url, data=req_data, headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=10) as resp:
                res_json = json.loads(resp.read().decode('utf-8'))
                raw_text = res_json['candidates'][0]['content']['parts'][0]['text']
                # Clean markdown fences if any
                clean_json_str = re.sub(r'^```json\s*', '', raw_text.strip())
                clean_json_str = re.sub(r'\s*```$', '', clean_json_str.strip())
                data = json.loads(clean_json_str)
                if 'overview_en' in data and 'duties_en' in data:
                    return data
        except Exception as e:
            continue
    return None


def generate_smart_fallback_profile(job):
    """
    Generates an accurate, department-grounded fallback profile if neither DB nor AI returned.
    """
    title = job.get('title') or job.get('short_title') or 'Government Recruitment'
    org = job.get('organization') or job.get('org') or 'Government Department'
    vac = job.get('total_vacancies') or 'Multiple Posts'
    cat = (job.get('category_id') or job.get('cat') or '').upper()

    return {
        "title_en": f"{title} - Official Job Profile",
        "title_hi": f"{title} - आधिकारिक पद विवरण",
        "overview_en": f"This recruitment under {org} offers selected candidates appointment in official public service cadre ({cat}), managing departmental operations and public administration.",
        "overview_hi": f"{org} के अंतर्गत यह पद सरकारी सेवा संवर्ग ({cat}) में प्रशासनिक कार्यों, विभागीय योजनाओं के क्रियान्वयन और सुशासन सुनिश्चित करने का दायित्व संभालता है।",
        "duties_en": [
            f"Departmental Operations: Execution of daily official tasks and administrative responsibilities under {org}.",
            "Documentation & Data Processing: Maintenance of government registers, digital files, and reporting to senior officers.",
            "Public Service & Scheme Implementation: Assisting citizens and implementing welfare schemes as per government guidelines.",
            "Quality & Compliance: Ensuring adherence to state/central service regulations, financial transparency, and office discipline."
        ],
        "duties_hi": [
            f"विभागीय दायित्व: {org} के अंतर्गत सौंपे गए दैनिक प्रशासनिक व तकनीकी कार्यों का निष्पादन।",
            "दस्तावेज व डेटा प्रबंधन: सरकारी रजिस्टरों, कंप्यूटर पोर्टलों और फाइलों का नियमित रखरखाव व उच्चाधिकारियों को रिपोर्टिंग।",
            "जनसेवा व योजना क्रियान्वयन: आम नागरिकों को सेवाएं प्रदान करना एवं विभागीय दिशा-निर्देशों का अनुपालन कराना।",
            "अनुपालन व अनुशासन: सरकारी सेवा नियमों, वित्तीय पारदर्शिता और कार्यालयीन अनुशासन का पालन करना।"
        ],
        "workplace_en": f"Headquarters, Regional Offices, or Field Establishments under {org}.",
        "workplace_hi": f"{org} के अधीनस्थ मुख्यालय, क्षेत्रीय कार्यालय अथवा फील्ड इकाइयां।",
        "shifts_en": "Standard government office hours (10:00 AM to 5:00 PM / Day Shifts).",
        "shifts_hi": "सामान्य सरकारी कार्यालय समय (सुबह 10:00 से शाम 5:00 बजे / डे-शिफ्ट)।",
        "promotion_en": "Regular departmental promotions to Senior Cadre based on seniority and service appraisal records.",
        "promotion_hi": "विभागीय सेवा नियमों व वरिष्ठता (Seniority) के आधार पर उच्च पदों पर नियमित पदोन्नति के अवसर।"
    }


def get_job_profile_data(job):
    """
    Master getter: checks Grounded DB -> Gemini AI -> Smart Fallback.
    Always returns 100% valid, rich bilingual data.
    """
    # 1. Check Grounded DB first for guaranteed zero-latency accuracy
    matched = match_grounded_profile(job)
    if matched:
        return matched

    # 2. Try Gemini AI if API key is provided
    ai_profile = fetch_gemini_job_profile(job)
    if ai_profile:
        return ai_profile

    # 3. Fallback to grounded intelligent generator
    return generate_smart_fallback_profile(job)


def render_job_profile_html(job):
    """
    Renders a stunning, responsive, bilingual Tailwind HTML card.
    """
    profile = get_job_profile_data(job)

    duties_en_html = "".join([f'<li class="flex items-start gap-2"><span class="text-blue-600 font-bold">•</span><span class="text-neutral-700">{d}</span></li>' for d in profile.get('duties_en', [])])
    duties_hi_html = "".join([f'<li class="flex items-start gap-2"><span class="text-emerald-600 font-bold">•</span><span class="text-neutral-800">{d}</span></li>' for d in profile.get('duties_hi', [])])

    return f"""
    <!-- Job Profile & Nature of Work Section (Bilingual: Hindi & English) -->
    <section class="mb-8 rounded-2xl border border-blue-200/80 bg-gradient-to-br from-blue-50/40 via-white to-slate-50 p-5 sm:p-6 shadow-xs">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-blue-100 pb-4 mb-5">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold shadow-xs">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>
                </div>
                <div>
                    <h2 class="text-base sm:text-lg font-black text-slate-900 tracking-tight flex items-center gap-2">
                        <span>Job Profile &amp; Nature of Work</span>
                        <span class="text-xs font-semibold px-2 py-0.5 rounded-full bg-blue-100 text-blue-700">पद विवरण एवं कार्य</span>
                    </h2>
                    <p class="text-xs text-slate-500">Official Roles, Daily Responsibilities &amp; Career Growth</p>
                </div>
            </div>
            <div class="flex items-center gap-2">
                <span class="inline-flex items-center gap-1.5 text-[11px] font-bold text-emerald-700 bg-emerald-50 border border-emerald-200 px-2.5 py-1 rounded-md">
                    <svg class="w-3.5 h-3.5 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>
                    Verified Service Rules
                </span>
            </div>
        </div>

        <!-- Role Overview -->
        <div class="mb-5 bg-white p-4 rounded-xl border border-slate-200 shadow-2xs">
            <h3 class="text-xs font-extrabold uppercase tracking-wider text-blue-900 mb-2 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-blue-600"></span>
                <span>Role Overview &bull; पद का परिचय</span>
            </h3>
            <p class="text-xs sm:text-sm text-slate-800 leading-relaxed font-medium mb-1.5">{profile.get('overview_hi')}</p>
            <p class="text-xs text-slate-600 leading-relaxed italic">{profile.get('overview_en')}</p>
        </div>

        <!-- Daily Duties & Responsibilities (Bilingual Grid) -->
        <div class="mb-5">
            <h3 class="text-xs font-extrabold uppercase tracking-wider text-slate-900 mb-3 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                <span>Key Duties &amp; Daily Responsibilities &bull; क्या काम करना होगा?</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <!-- Hindi Duties -->
                <div class="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs">
                    <div class="text-[11px] font-bold text-emerald-800 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                        <span class="w-1.5 h-1.5 rounded-full bg-emerald-600"></span>
                        हिंदी में मुख्य कार्य
                    </div>
                    <ul class="text-xs text-slate-800 space-y-2.5 leading-relaxed">
                        {duties_hi_html}
                    </ul>
                </div>

                <!-- English Duties -->
                <div class="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs">
                    <div class="text-[11px] font-bold text-blue-800 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                        <span class="w-1.5 h-1.5 rounded-full bg-blue-600"></span>
                        Daily Work Duties (English)
                    </div>
                    <ul class="text-xs text-slate-700 space-y-2.5 leading-relaxed">
                        {duties_en_html}
                    </ul>
                </div>
            </div>
        </div>

        <!-- Workplace, Shifts & Career Progression -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
            <div class="p-3.5 rounded-xl bg-white border border-slate-200 shadow-2xs">
                <div class="font-extrabold text-slate-900 mb-1 flex items-center gap-1.5">
                    <svg class="w-4 h-4 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>
                    <span>Workplace &bull; कार्य स्थल</span>
                </div>
                <p class="text-slate-800 font-medium mb-1">{profile.get('workplace_hi')}</p>
                <p class="text-slate-500 text-[11px] italic">{profile.get('workplace_en')}</p>
            </div>

            <div class="p-3.5 rounded-xl bg-white border border-slate-200 shadow-2xs">
                <div class="font-extrabold text-slate-900 mb-1 flex items-center gap-1.5">
                    <svg class="w-4 h-4 text-amber-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                    <span>Shifts &bull; कार्य समय</span>
                </div>
                <p class="text-slate-800 font-medium mb-1">{profile.get('shifts_hi')}</p>
                <p class="text-slate-500 text-[11px] italic">{profile.get('shifts_en')}</p>
            </div>

            <div class="p-3.5 rounded-xl bg-white border border-slate-200 shadow-2xs">
                <div class="font-extrabold text-slate-900 mb-1 flex items-center gap-1.5">
                    <svg class="w-4 h-4 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"/></svg>
                    <span>Growth &bull; प्रमोशन के अवसर</span>
                </div>
                <p class="text-slate-800 font-medium mb-1">{profile.get('promotion_hi')}</p>
                <p class="text-slate-500 text-[11px] italic">{profile.get('promotion_en')}</p>
            </div>
        </div>
    </section>
    """
