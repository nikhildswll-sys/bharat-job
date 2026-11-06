import os
import sys
import json
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
frontend_dir = os.path.join(BASE_DIR, "frontend")
companies_dir = os.path.join(frontend_dir, "companies")
os.makedirs(companies_dir, exist_ok=True)

company_alias_dir = os.path.join(frontend_dir, "company")
os.makedirs(company_alias_dir, exist_ok=True)

# Brand definitions with official metadata
BRAND_DEFINITIONS = {
    "reliance-jio": {
        "name": "Reliance & Jio",
        "legal_name": "Reliance Industries Limited & Jio Platforms",
        "logo": "logo-jio.svg",
        "website": "https://careers.jio.com",
        "description": "Reliance Industries Limited (RIL) and Jio Platforms offer high-volume hiring across telecom, retail, digital platforms, broadband fibre, enterprise networking, and finance. All drives are 100% free with direct official online assessment.",
        "industry": "Telecom, Retail, Digital & Logistics",
        "hq": "Navi Mumbai, Maharashtra",
        "match_keywords": ["jio", "reliance", "jiomart"],
    },
    "amazon": {
        "name": "Amazon India",
        "legal_name": "Amazon Development Centre India & Amazon Transportation",
        "logo": "logo-amazon.svg",
        "website": "https://amazon.jobs/en/locations/india",
        "description": "Amazon India hires across software development (AWS & Data), operations management, seller support, customer service (WFH/Work From Home), and fulfillment logistics. Free application via Amazon official jobs portal.",
        "industry": "E-Commerce, Cloud Computing (AWS) & Logistics",
        "hq": "Bengaluru, Karnataka / Hyderabad, Telangana",
        "match_keywords": ["amazon", "aws"],
    },
    "swiggy": {
        "name": "Swiggy & Instamart",
        "legal_name": "Bundl Technologies Private Limited",
        "logo": "logo-swiggy.svg",
        "website": "https://careers.swiggy.com",
        "description": "Swiggy operates India's leading on-demand convenience and food delivery platform, including Swiggy Instamart dark stores. Hiring for warehouse leads, city operations, store picker/packers, and catalog associates.",
        "industry": "Quick Commerce, Hyperlocal Delivery & Tech",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["swiggy", "instamart"],
    },
    "tcs": {
        "name": "Tata Consultancy Services (TCS)",
        "legal_name": "Tata Consultancy Services Limited",
        "logo": "logo-tcs.svg",
        "website": "https://www.tcs.com/careers",
        "description": "Tata Consultancy Services (TCS) is India's largest multinational IT services and consulting organization. Conducting large-scale hiring through TCS NQT, TCS Ninja/Digital, and TCS BPS Operations.",
        "industry": "Information Technology, Consulting & Business Solutions",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["tcs", "tata consultancy"],
    },
    "infosys": {
        "name": "Infosys",
        "legal_name": "Infosys Limited & Infosys BPM",
        "logo": "logo-infosys.svg",
        "website": "https://career.infosys.com",
        "description": "Infosys is a global leader in next-generation digital services and consulting. Actively hiring fresh engineering graduates for Systems Engineer roles and graduates for Infosys BPM voice and back-office operations.",
        "industry": "Information Technology & Digital Services",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["infosys"],
    },
    "wipro": {
        "name": "Wipro",
        "legal_name": "Wipro Limited",
        "logo": "logo-wipro.svg",
        "website": "https://careers.wipro.com",
        "description": "Wipro Limited is a premier technology services and consulting company. Hiring via Wipro Elite National Talent Hunt (NTH) for B.Tech graduates and Wipro WILP with 100% sponsored higher education from BITS Pilani.",
        "industry": "IT Services & Consulting",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["wipro"],
    },
    "accenture": {
        "name": "Accenture",
        "legal_name": "Accenture Solutions Private Limited",
        "logo": "logo-accenture.svg",
        "website": "https://www.accenture.com/in-en/careers",
        "description": "Accenture is a Fortune Global 500 professional services company with leading capabilities in digital, cloud and security. Active nationwide fresher hiring for Associate Software Engineer (ASE) and Advanced ASE.",
        "industry": "IT Services & Management Consulting",
        "hq": "Bengaluru / Gurugram / Mumbai / Hyderabad",
        "match_keywords": ["accenture"],
    },
    "capgemini": {
        "name": "Capgemini",
        "legal_name": "Capgemini Technology Services India Limited",
        "logo": "logo-capgemini.svg",
        "website": "https://www.capgemini.com/in-en/careers",
        "description": "Capgemini is a global leader in partnering with companies to transform and manage their business through technology. Conducting nationwide Engineering Fresher Recruitment for Software Engineers and Analyst positions.",
        "industry": "IT Consulting & Digital Transformation",
        "hq": "Pune / Bengaluru / Hyderabad / Mumbai",
        "match_keywords": ["capgemini"],
    },
    "zepto": {
        "name": "Zepto",
        "legal_name": "KiranaKart Technologies Private Limited",
        "logo": "logo-zepto.svg",
        "website": "https://www.zeptonow.com/careers",
        "description": "Zepto is India's fastest-growing 10-minute quick commerce platform. Hiring dark store associates, warehouse operations leads, order pickers/packers, and delivery fleet supervisors across major metropolitan areas.",
        "industry": "Quick Commerce & Logistics",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["zepto", "kiranakart"],
    },
    "zomato": {
        "name": "Zomato",
        "legal_name": "Zomato Limited",
        "logo": "logo-zomato.svg",
        "website": "https://www.zomato.com/careers",
        "description": "Zomato connects customers, restaurant partners, and delivery partners across India. Openings in remote/hybrid customer support, merchant onboarding, operations management, and food delivery fleet support.",
        "industry": "Food Delivery, Restaurant Tech & Logistics",
        "hq": "Gurugram, Haryana",
        "match_keywords": ["zomato"],
    },
    "blinkit": {
        "name": "Blinkit",
        "legal_name": "Blink Commerce Private Limited",
        "logo": "logo-blinkit.svg",
        "website": "https://blinkit.com/careers",
        "description": "Blinkit (a Zomato company) delivers thousands of everyday essentials in minutes. Open roles for dark store shift leads, warehouse inventory controllers, order pickers, and logistics associates with weekly/monthly payouts.",
        "industry": "Quick Commerce & Warehouse Operations",
        "hq": "Gurugram, Haryana",
        "match_keywords": ["blinkit"],
    },
    "rapido": {
        "name": "Rapido",
        "legal_name": "Roppen Transportation Services Private Limited",
        "logo": "logo-rapido.svg",
        "website": "https://www.rapido.bike/careers",
        "description": "Rapido is India's largest bike-taxi and auto booking network. Hiring field operations executives, captain onboarding specialists, city fleet coordinators, and tele-sales agents across 100+ tier-1, tier-2, and tier-3 cities.",
        "industry": "Mobility & Transportation Tech",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["rapido", "roppen"],
    },
    "ltimindtree": {
        "name": "LTIMindtree",
        "legal_name": "LTIMindtree Limited",
        "logo": "logo-ltimindtree.svg",
        "website": "https://www.ltimindtree.com/careers",
        "description": "LTIMindtree is a global technology consulting and digital solutions company under the Larsen & Toubro Group. Conducting drives for Graduate Engineer Trainees (GET) and Cloud & Data Support Specialists.",
        "industry": "IT Services & Cloud Solutions",
        "hq": "Mumbai / Bengaluru, India",
        "match_keywords": ["ltimindtree"],
    },
    "dmart": {
        "name": "D-Mart",
        "legal_name": "Avenue Supermarts Limited",
        "logo": "logo-dmart.svg",
        "website": "https://www.dmartindia.com/careers",
        "description": "D-Mart is one of India's largest and most trusted supermarket chains. Hiring store operations associates, retail customer service assistants, cashiers, inventory controllers, and assistant store managers nationwide.",
        "industry": "Supermarkets & Retail Chain",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["dmart", "avenue supermarts"],
    },
    "bigbasket": {
        "name": "BigBasket (Tata)",
        "legal_name": "Supermarket Grocery Supplies Private Limited",
        "logo": "logo-bigbasket.svg",
        "website": "https://www.bigbasket.com/careers",
        "description": "BigBasket, a Tata enterprise, is India's pioneer online supermarket. Actively hiring warehouse fulfillment associates, dark store supervisors, quality checkers, and inventory management executives with attractive benefits.",
        "industry": "E-Grocery & Supply Chain Logistics",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["bigbasket"],
    },
    "bajaj-finserv": {
        "name": "Bajaj Finserv",
        "legal_name": "Bajaj Finance Limited & Bajaj Finserv",
        "logo": "logo-bajaj.svg",
        "website": "https://www.bajajfinserv.in/careers",
        "description": "Bajaj Finserv is one of India's leading diversified non-banking financial services companies. Hiring customer relationship executives, consumer durable loan officers, credit verification specialists, and tele-sales reps.",
        "industry": "Financial Services, Consumer Loans & Insurance",
        "hq": "Pune, Maharashtra",
        "match_keywords": ["bajaj"],
    },
    "hdfc-bank": {
        "name": "HDFC Bank",
        "legal_name": "HDFC Bank Limited",
        "logo": "logo-hdfc.svg",
        "website": "https://www.hdfcbank.com/personal/about-us/careers",
        "description": "HDFC Bank is India's largest private sector bank by assets. Hiring personal bankers, branch sales officers, retail loan executives, customer service associates, and teller trainees across metro and rural branches.",
        "industry": "Banking & Financial Services",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["hdfc"],
    },
    "flipkart": {
        "name": "Flipkart & Ekart",
        "legal_name": "Flipkart Internet Pvt Ltd & Ekart Logistics",
        "logo": "logo-flipkart.svg",
        "website": "https://www.flipkartcareers.com",
        "description": "Flipkart is India's premier homegrown e-commerce marketplace. Hiring for supply chain lead associates, hub operations coordinators, seller operations specialists, and sortation center executives.",
        "industry": "E-Commerce, Marketplace & Supply Chain",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["flipkart", "ekart"],
    },
    "cognizant": {
        "name": "Cognizant",
        "legal_name": "Cognizant Technology Solutions India",
        "logo": "logo-cognizant.svg",
        "website": "https://careers.cognizant.com/global/en",
        "description": "Cognizant is one of the world's leading professional services companies. Active hiring drives for Programmer Analysts, GenC Developer trainees, and process associates across IT & digital operations.",
        "industry": "IT Services & Digital Engineering",
        "hq": "Chennai / Teaneck / Bengaluru",
        "match_keywords": ["cognizant"],
    },
    "hcltech": {
        "name": "HCLTech",
        "legal_name": "HCL Technologies Limited",
        "logo": "logo-hcl.svg",
        "website": "https://www.hcltech.com/careers",
        "description": "HCLTech is a global technology enterprise supercharging progress for clients across 60 countries. Hiring fresh engineers for Graduate Engineer Trainee (GET) programs and TechBee early-career initiatives.",
        "industry": "IT Services & Cloud Engineering",
        "hq": "Noida, Uttar Pradesh",
        "match_keywords": ["hcl", "hcltech"],
    },
    "tech-mahindra": {
        "name": "Tech Mahindra",
        "legal_name": "Tech Mahindra Limited",
        "logo": "logo-techm.svg",
        "website": "https://careers.techmahindra.com",
        "description": "Tech Mahindra provides digital transformation, consulting, and business re-engineering services. Openings for remote customer support associates, telecom network engineers, and BPS executives.",
        "industry": "IT Services & BPO",
        "hq": "Pune, Maharashtra",
        "match_keywords": ["tech mahindra", "techm"],
    },
    "tata-motors": {
        "name": "Tata Motors",
        "legal_name": "Tata Motors Limited",
        "logo": "logo-tatamotors.svg",
        "website": "https://www.tatamotors.com/careers",
        "description": "Tata Motors is a leading global automobile manufacturer with a portfolio of cars, utility vehicles, trucks, and buses. Hiring Graduate Trainee Engineers, assembly supervisors, and quality inspection technicians.",
        "industry": "Automotive & Electric Vehicles",
        "hq": "Mumbai / Pune, Maharashtra",
        "match_keywords": ["tata motors", "tatamotors"],
    },
    "mahindra": {
        "name": "Mahindra Group",
        "legal_name": "Mahindra & Mahindra Limited",
        "logo": "logo-mahindra.svg",
        "website": "https://www.mahindra.com/careers",
        "description": "The Mahindra Group is a multinational conglomerate with leadership in automotive, farm equipment, and defense. Hiring production engineers, sales executives, and quality assurance trainees.",
        "industry": "Automotive, Farm Equipment & Engineering",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["mahindra"],
    },
    "zudio": {
        "name": "Zudio (Tata Trent)",
        "legal_name": "Trent Limited (A Tata Enterprise)",
        "logo": "logo-zudio.svg",
        "website": "https://www.myzudio.com",
        "description": "Zudio is Trent's rapid-growth value fashion retail chain by the Tata Group. Hiring retail store associates, fashion visual merchandisers, cash desk operators, and inventory assistants nationwide.",
        "industry": "Fashion Retail & Lifestyle",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["zudio", "trent"],
    },
    "icici-bank": {
        "name": "ICICI Bank",
        "legal_name": "ICICI Bank Limited",
        "logo": "logo-icici.svg",
        "website": "https://www.icicicareers.com",
        "description": "ICICI Bank is a leading Indian private bank offering a wide range of banking products and services. Hiring Phone Banking Officers, Branch Relationship Executives, and Probationary Officers.",
        "industry": "Private Banking & Financial Services",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["icici"],
    },
    "axis-bank": {
        "name": "Axis Bank",
        "legal_name": "Axis Bank Limited",
        "logo": "logo-axis.svg",
        "website": "https://www.axisbank.com/careers",
        "description": "Axis Bank is the third largest of the private-sector banks in India. Actively hiring Branch Operations Executives, Business Development Officers, and Customer Service Trainees.",
        "industry": "Banking & Wealth Management",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["axis"],
    },
    "kotak-bank": {
        "name": "Kotak Mahindra Bank",
        "legal_name": "Kotak Mahindra Bank Limited",
        "logo": "logo-kotak.svg",
        "website": "https://www.kotak.com/en/careers.html",
        "description": "Kotak Mahindra Bank offers complete financial solutions for personal and commercial banking. Hiring Digital Account Acquisition Managers, Branch Service Officers, and Relationship Associates.",
        "industry": "Private Banking & Wealth Services",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["kotak"],
    },
    "indusind-bank": {
        "name": "IndusInd Bank",
        "legal_name": "IndusInd Bank Limited",
        "logo": "logo-indusind.svg",
        "website": "https://www.indusind.com/in/en/personal/careers.html",
        "description": "IndusInd Bank offers commercial, transactional and electronic banking products. Actively recruiting Customer Service Executives, Field Acquisition Officers, and Branch Associates.",
        "industry": "Banking & Consumer Finance",
        "hq": "Mumbai / Pune, Maharashtra",
        "match_keywords": ["indusind"],
    },
    "idfc-first-bank": {
        "name": "IDFC FIRST Bank",
        "legal_name": "IDFC FIRST Bank Limited",
        "logo": "logo-idfc.svg",
        "website": "https://www.idfcfirstbank.com/careers",
        "description": "IDFC FIRST Bank is an ethical, customer-first tech-driven Indian private bank. Hiring Branch Relationship Executives, Customer Service Trainees, and Digital Banking Assistants.",
        "industry": "Tech-Driven Private Banking",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["idfc"],
    },
    "bandhan-bank": {
        "name": "Bandhan Bank",
        "legal_name": "Bandhan Bank Limited",
        "logo": "logo-bandhan.svg",
        "website": "https://bandhanbank.com/careers",
        "description": "Bandhan Bank is a leading banking and financial services company focused on inclusive banking. Hiring Micro-Banking Officers, Customer Relationship Executives, and Branch Assistants.",
        "industry": "Retail & Inclusive Banking",
        "hq": "Kolkada, West Bengal",
        "match_keywords": ["bandhan"],
    },
    "delhivery": {
        "name": "Delhivery",
        "legal_name": "Delhivery Limited",
        "logo": "logo-delhivery.svg",
        "website": "https://www.delhivery.com/careers",
        "description": "Delhivery is India's largest fully integrated logistics services provider. Openings for hub operations team leads, sortation supervisors, supply chain controllers, and dispatch coordinators.",
        "industry": "Express Logistics & Supply Chain",
        "hq": "Gurugram, Haryana",
        "match_keywords": ["delhivery"],
    },
    "blue-dart": {
        "name": "Blue Dart",
        "legal_name": "Blue Dart Express Limited (DHL Group)",
        "logo": "logo-bluedart.svg",
        "website": "https://www.bluedart.com/careers",
        "description": "Blue Dart Express, part of Deutsche Post DHL Group, is South Asia's premier courier and integrated express package distribution company. Hiring operations supervisors and customer care specialists.",
        "industry": "Air Courier & Express Cargo",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["blue dart", "bluedart"],
    },
    "airtel": {
        "name": "Bharti Airtel",
        "legal_name": "Bharti Airtel Limited",
        "logo": "logo-airtel.svg",
        "website": "https://www.airtel.in/careers",
        "description": "Bharti Airtel is a premier global communications solutions provider. Hiring store managers, territory sales executives, fibre network engineers, and broadband relationship associates.",
        "industry": "Telecommunications & Digital Services",
        "hq": "New Delhi / Gurugram",
        "match_keywords": ["airtel", "bharti"],
    },
    "paytm": {
        "name": "Paytm",
        "legal_name": "One97 Communications Limited (Paytm)",
        "logo": "logo-paytm.svg",
        "website": "https://careers.paytm.com",
        "description": "Paytm is India's leading digital payments and financial services company. Hiring Field Sales Executives for merchant onboarding, soundbox distribution, and QR code installations.",
        "industry": "FinTech & Digital Payments",
        "hq": "Noida, Uttar Pradesh",
        "match_keywords": ["paytm", "one97"],
    },
    "phonepe": {
        "name": "PhonePe",
        "legal_name": "PhonePe Private Limited (Walmart Group)",
        "logo": "logo-phonepe.svg",
        "website": "https://www.phonepe.com/careers",
        "description": "PhonePe is India's leading UPI payments platform with over 500 million registered users. Hiring Merchant Onboarding Associates, Field Operations Officers, and Customer Support Specialists.",
        "industry": "FinTech, UPI & Insurance",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["phonepe"],
    },
    "genpact": {
        "name": "Genpact",
        "legal_name": "Genpact India Private Limited",
        "logo": "logo-genpact.svg",
        "website": "https://www.genpact.com/careers",
        "description": "Genpact is a global professional services firm delivering outcomes that transform businesses. Actively hiring Process Associates for Finance, Accounting, and Customer Care operations.",
        "industry": "Business Process Management & IT",
        "hq": "Gurugram / Hyderabad / Noida",
        "match_keywords": ["genpact"],
    },
    "concentrix": {
        "name": "Concentrix",
        "legal_name": "Concentrix Technologies India Private Limited",
        "logo": "logo-concentrix.svg",
        "website": "https://www.concentrix.com/careers",
        "description": "Concentrix is a global leader in customer experience (CX) solutions and technology. Hiring Customer Support Advisors, Chat/Email specialists, and Technical Support Representatives.",
        "industry": "Customer Experience & CX Tech",
        "hq": "Gurugram / Bengaluru / Pune",
        "match_keywords": ["concentrix"],
    },
    "teleperformance": {
        "name": "Teleperformance",
        "legal_name": "Teleperformance Global Services Private Limited",
        "logo": "logo-teleperformance.svg",
        "website": "https://www.teleperformance.com/en-us/careers",
        "description": "Teleperformance is a worldwide leader in digital business services. Massive hiring drives across India for International Voice Associates, Inbound Customer Service, and Work-From-Home (WFH) agents.",
        "industry": "Digital Business Services & CX",
        "hq": "Gurugram / Mumbai / Hyderabad / Jaipur",
        "match_keywords": ["teleperformance"],
    },
    "meesho": {
        "name": "Meesho",
        "legal_name": "Fashnear Technologies Private Limited (Meesho)",
        "logo": "logo-meesho.svg",
        "website": "https://www.meesho.io/careers",
        "description": "Meesho is India's leading e-commerce marketplace empowering millions of small businesses. Hiring category operations specialists, merchant support managers, and customer experience chat executives.",
        "industry": "E-Commerce & Social Commerce",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["meesho", "fashnear"],
    },
    "act-fibernet": {
        "name": "ACT Fibernet",
        "legal_name": "Atria Convergence Technologies Limited",
        "logo": "logo-act.svg",
        "website": "https://www.actcorp.in/careers",
        "description": "ACT Fibernet is India's largest non-telco fiber broadband ISP. Hiring broadband installation technicians, field network engineers, and optical fiber maintenance associates.",
        "industry": "Fiber Broadband & Telecommunications",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["act fibernet", "atria convergence"],
    },
    "apollo-pharmacy": {
        "name": "Apollo Pharmacy",
        "legal_name": "Apollo Pharmacies Limited (Apollo Hospitals Group)",
        "logo": "logo-apollo.svg",
        "website": "https://www.apollopharmacy.in/careers",
        "description": "Apollo Pharmacy is India's first and largest branded pharmacy network with over 5,000 stores. Hiring trainee pharmacy assistants, store customer executives, and warehouse associates.",
        "industry": "Healthcare & Retail Pharmacy",
        "hq": "Chennai / Hyderabad, India",
        "match_keywords": ["apollo pharmacy", "apollo pharmacies"],
    },
    "shadowfax": {
        "name": "Shadowfax",
        "legal_name": "Shadowfax Technologies Private Limited",
        "logo": "logo-shadowfax.svg",
        "website": "https://www.shadowfax.in/careers",
        "description": "Shadowfax is India's premier crowdsourced on-demand logistics network for e-commerce, express, and quick commerce. Hiring delivery hub supervisors, rider onboarding executives, and dispatch leads.",
        "industry": "Logistics Tech & Hyperlocal Delivery",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["shadowfax"],
    },
    "porter": {
        "name": "Porter",
        "legal_name": "SmartShift Logistics Solutions Private Limited (Porter)",
        "logo": "logo-porter.svg",
        "website": "https://porter.in/careers",
        "description": "Porter is India's largest intracity logistics marketplace for mini-trucks and bike deliveries. Hiring city logistics fleet coordinators, partner onboarding specialists, and customer success agents.",
        "industry": "Intracity Logistics & Tech",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["porter", "smartshift"],
    },
    "xpressbees": {
        "name": "Xpressbees",
        "legal_name": "BusyBees Logistics Solutions Private Limited",
        "logo": "logo-xpressbees.svg",
        "website": "https://www.xpressbees.com/careers",
        "description": "Xpressbees is one of India's fastest-growing express logistics service providers. Hiring warehouse hub supervisors, sort center leads, linehaul coordinators, and field operations trainees.",
        "industry": "Express Logistics & Courier",
        "hq": "Pune, Maharashtra",
        "match_keywords": ["xpressbees", "busybees"],
    },
    "yes-bank": {
        "name": "Yes Bank",
        "legal_name": "Yes Bank Limited",
        "logo": "logo-yesbank.svg",
        "website": "https://www.yesbank.in/about-us/careers",
        "description": "Yes Bank is a high-quality, customer-centric full-service private commercial bank. Hiring Virtual Relationship Managers (VRM), branch customer service executives, and phone banking associates.",
        "industry": "Banking & Wealth Management",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["yes bank"],
    },
    "muthoot-finance": {
        "name": "Muthoot Finance",
        "legal_name": "Muthoot Finance Limited",
        "logo": "logo-muthoot.svg",
        "website": "https://www.muthootfinance.com/careers",
        "description": "Muthoot Finance is India's largest gold financing company. Hiring Branch Customer Relationship Executives, gold appraisal trainees, and credit documentation officers across thousands of branches.",
        "industry": "Non-Banking Financial Company (NBFC)",
        "hq": "Kochi, Kerala",
        "match_keywords": ["muthoot"],
    },
    "tata-capital": {
        "name": "Tata Capital",
        "legal_name": "Tata Capital Limited",
        "logo": "logo-tatacapital.svg",
        "website": "https://www.tatacapital.com/careers.html",
        "description": "Tata Capital is the flagship financial services company of the Tata Group. Hiring personal loan verification executives, credit tele-calling officers, and customer relationship associates.",
        "industry": "Financial Services & Consumer Lending",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["tata capital"],
    },
    "lt": {
        "name": "Larsen & Toubro (L&T)",
        "legal_name": "Larsen & Toubro Limited",
        "logo": "logo-lt.svg",
        "website": "https://www.larsentoubro.com/corporate/careers/",
        "description": "Larsen & Toubro is a $27+ billion Indian multinational engaged in EPC projects, hi-tech manufacturing and services. Hiring Graduate & Diploma Engineer Trainees (GET/DET) for site execution.",
        "industry": "Engineering, Construction & Manufacturing",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["larsen & toubro", "l&t"],
    },
    "maruti-suzuki": {
        "name": "Maruti Suzuki",
        "legal_name": "Maruti Suzuki India Limited",
        "logo": "logo-maruti.svg",
        "website": "https://www.marutisuzuki.com/corporate/careers",
        "description": "Maruti Suzuki India Limited is India's largest passenger car company. Hiring assembly line technicians, automotive quality supervisors, and production support associates at manufacturing plants.",
        "industry": "Automotive Manufacturing",
        "hq": "New Delhi / Gurugram / Manesar",
        "match_keywords": ["maruti suzuki", "maruti"],
    },
    "sun-pharma": {
        "name": "Sun Pharma",
        "legal_name": "Sun Pharmaceutical Industries Limited",
        "logo": "logo-sunpharma.svg",
        "website": "https://sunpharma.com/careers/",
        "description": "Sun Pharma is the fourth largest specialty generic pharmaceutical company in the world. Hiring Quality Control (QC) chemist trainees, formulation associates, and packaging supervisors.",
        "industry": "Pharmaceuticals & Healthcare",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["sun pharma", "sun pharmaceutical"],
    },
    "cipla": {
        "name": "Cipla",
        "legal_name": "Cipla Limited",
        "logo": "logo-cipla.svg",
        "website": "https://www.cipla.com/careers",
        "description": "Cipla is a global pharmaceutical company focused on agile and sustainable growth, complex generics, and respiratory health. Hiring manufacturing operations associates and QA technicians.",
        "industry": "Pharmaceuticals & Biotech",
        "hq": "Mumbai, Maharashtra",
        "match_keywords": ["cipla"],
    },
    "dr-reddys": {
        "name": "Dr. Reddy's Laboratories",
        "legal_name": "Dr. Reddy's Laboratories Limited",
        "logo": "logo-drreddys.svg",
        "website": "https://careers.drreddys.com",
        "description": "Dr. Reddy's Laboratories is a global pharmaceutical leader committed to providing affordable medicine. Hiring formulation manufacturing trainees, packaging operators, and QC analysts.",
        "industry": "Pharmaceuticals & Life Sciences",
        "hq": "Hyderabad, Telangana",
        "match_keywords": ["dr. reddy", "dr reddy"],
    },
    "sutherland": {
        "name": "Sutherland",
        "legal_name": "Sutherland Global Services India Private Limited",
        "logo": "logo-sutherland.svg",
        "website": "https://www.sutherlandglobal.com/careers",
        "description": "Sutherland is a digital transformation and customer experience company. Hiring International Voice Specialists, technical support advisors, and customer service associates with Work-From-Home options.",
        "industry": "CX Management & Digital Services",
        "hq": "Chennai / Hyderabad / Kochi / Mumbai",
        "match_keywords": ["sutherland"],
    },
    "exl": {
        "name": "EXL Service",
        "legal_name": "EXL Service.com (India) Private Limited",
        "logo": "logo-exl.svg",
        "website": "https://www.exlservice.com/careers",
        "description": "EXL is a global analytics and digital operations solutions company. Hiring data process associates, healthcare claims processing executives, and financial operations analysts.",
        "industry": "Analytics & Operations Management",
        "hq": "Noida / Gurugram / Bengaluru",
        "match_keywords": ["exl service", "exl"],
    },
    "wns": {
        "name": "WNS Global",
        "legal_name": "WNS Global Services Private Limited",
        "logo": "logo-wns.svg",
        "website": "https://www.wns.com/careers",
        "description": "WNS is a leading Business Process Management (BPM) company. Hiring customer experience associates for travel, banking, and insurance clients with competitive starting compensation.",
        "industry": "BPM & Technology Solutions",
        "hq": "Mumbai / Pune / Gurugram / Nashik",
        "match_keywords": ["wns global", "wns"],
    },
    "hexaware": {
        "name": "Hexaware",
        "legal_name": "Hexaware Technologies Limited",
        "logo": "logo-hexaware.svg",
        "website": "https://hexaware.com/careers/",
        "description": "Hexaware is a global technology and business process services company. Hiring Graduate Software Engineer Trainees for cloud engineering, enterprise applications, and test automation.",
        "industry": "IT Consulting & Cloud Engineering",
        "hq": "Navi Mumbai / Chennai / Pune",
        "match_keywords": ["hexaware"],
    },
    "coforge": {
        "name": "Coforge",
        "legal_name": "Coforge Limited",
        "logo": "logo-coforge.svg",
        "website": "https://www.coforge.com/careers",
        "description": "Coforge is a global digital services and solutions provider. Hiring Associate Software Engineers, Quality Assurance testers, and IT support trainees across India delivery centers.",
        "industry": "IT Solutions & Digital Engineering",
        "hq": "Noida, Uttar Pradesh",
        "match_keywords": ["coforge"],
    },
    "mphasis": {
        "name": "Mphasis",
        "legal_name": "Mphasis Limited",
        "logo": "logo-mphasis.svg",
        "website": "https://careers.mphasis.com/",
        "description": "Mphasis applies next-generation technology to help enterprises transform businesses globally. Conducting regular hiring for Associate Software Engineers and Infrastructure Support specialists.",
        "industry": "Applied Tech & Cloud Services",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["mphasis"],
    },
    "persistent": {
        "name": "Persistent Systems",
        "legal_name": "Persistent Systems Limited",
        "logo": "logo-persistent.svg",
        "website": "https://www.persistent.com/careers/",
        "description": "Persistent Systems is a trusted global solutions company delivering digital engineering and enterprise modernization. Hiring Software Developer Trainees for cloud, data, and AI platforms.",
        "industry": "Digital Engineering & Enterprise Modernization",
        "hq": "Pune, Maharashtra",
        "match_keywords": ["persistent"],
    },
    "dxc": {
        "name": "DXC Technology",
        "legal_name": "DXC Technology India Pvt Ltd",
        "logo": "logo-dxc.svg",
        "website": "https://www.dxc.com/in/en/careers",
        "description": "DXC Technology delivers mission-critical IT services to global Fortune 500 companies. Conducting nationwide intake for Associate System Analysts and Cloud Infrastructure engineers.",
        "industry": "IT Services & Cloud Infrastructure",
        "hq": "Bengaluru / Noida / Chennai / Hyderabad",
        "match_keywords": ["dxc technology", "dxc"],
    },
    "bharatpe": {
        "name": "BharatPe",
        "legal_name": "Resilient Innovations Pvt Ltd (BharatPe)",
        "logo": "logo-bharatpe.svg",
        "website": "https://bharatpe.com/careers",
        "description": "BharatPe empowers offline merchants with digital payments QR, POS swipe machines, and business credit lines. Hiring Field Sales Officers, Merchant Onboarding Executives, and Operations Specialists.",
        "industry": "FinTech & Digital Payments",
        "hq": "New Delhi / Gurugram",
        "match_keywords": ["bharatpe"],
    },
    "razorpay": {
        "name": "Razorpay",
        "legal_name": "Razorpay Software Private Limited",
        "logo": "logo-razorpay.svg",
        "website": "https://razorpay.com/jobs/",
        "description": "Razorpay is India's leading payment gateway and neobanking platform. Hiring Customer Support Specialists, Merchant Helpdesk Associates, and Product Operations Trainees.",
        "industry": "FinTech & Payment Gateway",
        "hq": "Bengaluru, Karnataka",
        "match_keywords": ["razorpay"],
    }
}

def match_brand_for_job(job):
    comp = (job.get("company") or "").lower()
    title = (job.get("title") or "").lower()
    slug = (job.get("slug") or "").lower()
    haystack = f"{comp} {title} {slug}"

    for b_slug, b_data in BRAND_DEFINITIONS.items():
        for kw in b_data["match_keywords"]:
            if kw in haystack:
                return b_slug
    return None

def render_hub_job_card(j, is_closed=False):
    slug = j["slug"]
    title = j.get("title", "Recruitment Drive 2026")
    short_title = j.get("short_title", title)
    salary = j.get("salary_range", "Industry Standard")
    in_hand = j.get("in_hand", salary).split("+")[0].strip()
    loc = j.get("location", "PAN India")
    qual = j.get("qualification", "Graduate / 12th Pass")
    vacancies = j.get("vacancies", "Multiple Openings")
    last_date = j.get("last_date", "30 November 2026")
    clean_date = last_date.split("(")[0].strip()
    pdf_file = slug.replace(".html", ".pdf")

    if is_closed:
        badge_html = '<span class="bg-rose-100 text-rose-800 font-extrabold px-2.5 py-0.5 rounded text-[11px] border border-rose-200">🔴 Applications Closed</span>'
        action_btn = f'<a href="../private-posts/{slug}" class="px-4 py-1.5 rounded-lg bg-slate-700 hover:bg-slate-800 text-white text-xs font-bold transition-all shadow-xs">View Archive &rarr;</a>'
        card_class = "bg-slate-50/70 border border-slate-200 rounded-2xl p-5 transition-all flex flex-col justify-between gap-4 opacity-85"
    else:
        badge_html = '<span class="bg-emerald-50 text-emerald-700 font-extrabold px-2.5 py-0.5 rounded text-[11px] border border-emerald-200 flex items-center gap-1"><span class="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>Active Window</span>'
        action_btn = f'<a href="../private-posts/{slug}" class="px-4 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold transition-all shadow-xs">View Details &rarr;</a>'
        card_class = "bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-400 hover:shadow-md transition-all flex flex-col justify-between gap-4"

    return f"""
                <!-- Job Card: {title} -->
                <div class="{card_class}">
                    <div>
                        <div class="flex items-center justify-between gap-2 flex-wrap mb-2">
                            {badge_html}
                            <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded text-[11px]">{vacancies}</span>
                        </div>
                        <h3 class="text-sm sm:text-base font-black text-slate-900 hover:text-blue-600 transition-colors leading-snug">
                            <a href="../private-posts/{slug}">
                                {title}
                            </a>
                        </h3>
                        <p class="text-xs text-slate-500 font-medium mt-1">
                            Role: <strong class="text-slate-700">{short_title}</strong>
                        </p>
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 mt-3 pt-3 border-t border-slate-100 text-[11px] text-slate-600">
                            <div>&#128205; <strong class="text-slate-800">Location:</strong> {loc}</div>
                            <div>&#127891; <strong class="text-slate-800">Eligibility:</strong> {qual}</div>
                            <div>&#128181; <strong class="text-slate-800">Package:</strong> {salary}</div>
                            <div>&#128197; <strong class="text-slate-800">Last Date:</strong> {clean_date}</div>
                        </div>
                    </div>
                    <div class="flex flex-col sm:flex-row items-center justify-between gap-3 pt-3 border-t border-slate-100 bg-slate-50/50 -mx-5 -mb-5 p-4 rounded-b-2xl">
                        <div class="text-left w-full sm:w-auto">
                            <span class="text-[10px] text-slate-400 block font-semibold uppercase">In-Hand Salary</span>
                            <span class="text-sm font-black text-emerald-600">{in_hand}</span>
                        </div>
                        <div class="flex items-center gap-2 w-full sm:w-auto justify-end">
                            <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg border border-slate-300 hover:bg-white text-slate-700 text-xs font-bold transition-all shadow-2xs" title="Official Recruitment Handout">
                                &#128065; PDF
                            </a>
                            {action_btn}
                        </div>
                    </div>
                </div>"""

def build_company_hub_page(brand_slug, brand_info, brand_jobs):
    active_jobs = [j for j in brand_jobs if not j.get("is_expired", False)]
    archived_jobs = [j for j in brand_jobs if j.get("is_expired", False)]

    total_active = len(active_jobs)
    total_archived = len(archived_jobs)

    b_name = brand_info["name"]
    b_legal = brand_info["legal_name"]
    b_logo = brand_info["logo"]
    b_website = brand_info["website"]
    b_desc = brand_info["description"]
    b_ind = brand_info["industry"]
    b_hq = brand_info["hq"]

    active_cards_html = "\n".join([render_hub_job_card(j, is_closed=False) for j in active_jobs]) if active_jobs else '<p class="text-xs text-slate-500 py-4">No active drives currently open for this company. Check back soon for the next recruitment intake.</p>'
    
    archived_section_html = ""
    if archived_jobs:
        archived_cards_html = "\n".join([render_hub_job_card(j, is_closed=True) for j in archived_jobs])
        archived_section_html = f"""
        <!-- Closed / Archived Jobs Section -->
        <section class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-slate-400 inline-block"></span>
                    <div>
                        <h2 class="text-base sm:text-lg font-black text-slate-800 tracking-tight">
                            🗄️ Closed / Past Recruitment Drives for {b_name} ({total_archived})
                        </h2>
                        <p class="text-xs text-slate-500 font-medium">Application deadline has ended for these drives &bull; Preserved for candidate syllabus and record</p>
                    </div>
                </div>
                <span class="px-3 py-1 rounded-full bg-slate-100 text-slate-700 text-xs font-bold border border-slate-200 shrink-0">
                    Archived Records
                </span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                {archived_cards_html}
            </div>
        </section>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>{b_name} Recruitment 2026 &mdash; Active Jobs, Eligibility, Salary &amp; Apply Link | RozgarOne</title>
    
    <!-- SEO Primary Meta Tags -->
    <meta content="Explore active {b_name} job openings for 2026. Official eligibility criteria, salary structure, test pattern, and 100% free direct career apply link." name="description"/>
    <meta content="{b_name} recruitment 2026, {b_name} jobs, {b_name} careers, {b_name} vacancies, rozgarone private jobs" name="keywords"/>
    <meta content="RozgarOne" name="author"/>
    <link rel="canonical" href="https://rozgarone.online/companies/{brand_slug}">
    <meta content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" name="robots"/>
    <meta content="#059669" name="theme-color"/>

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website"/>
    <meta property="og:url" content="https://rozgarone.online/companies/{brand_slug}"/>
    <meta property="og:title" content="{b_name} Recruitment 2026 &mdash; Active Jobs &amp; Official Apply | RozgarOne"/>
    <meta property="og:description" content="Explore verified {b_name} jobs for 2026. Official eligibility criteria, vacancies, salary, and 100% free direct career apply link."/>
    <meta property="og:image" content="https://rozgarone.online/assets/{b_logo}"/>
    <meta property="og:site_name" content="RozgarOne"/>
    <meta property="og:locale" content="en_IN"/>

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image"/>
    <meta name="twitter:site" content="@RozgarOne"/>
    <meta name="twitter:title" content="{b_name} Recruitment 2026 | RozgarOne"/>
    <meta name="twitter:description" content="Explore verified {b_name} jobs with zero recruitment fees. Direct official career portal links."/>
    <meta name="twitter:image" content="https://rozgarone.online/assets/{b_logo}"/>

    <!-- JSON-LD Structured Data -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "Organization",
          "@id": "https://rozgarone.online/companies/{brand_slug}#organization",
          "name": "{b_name}",
          "url": "{b_website}",
          "logo": "https://rozgarone.online/assets/{b_logo}"
        }},
        {{
          "@type": "CollectionPage",
          "@id": "https://rozgarone.online/companies/{brand_slug}#webpage",
          "url": "https://rozgarone.online/companies/{brand_slug}",
          "name": "{b_name} Recruitment 2026 - Active Hiring Drives",
          "description": "Directory of verified active corporate jobs and recruitment notifications at {b_name}.",
          "isPartOf": {{
            "@type": "WebSite",
            "@id": "https://rozgarone.online/#website",
            "name": "RozgarOne",
            "url": "https://rozgarone.online"
          }}
        }},
        {{
          "@type": "BreadcrumbList",
          "@id": "https://rozgarone.online/companies/{brand_slug}#breadcrumb",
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
              "name": "Private Jobs",
              "item": "https://rozgarone.online/private-jobs"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{b_name}",
              "item": "https://rozgarone.online/companies/{brand_slug}"
            }}
          ]
        }}
      ]
    }}
    </script>

    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

    <style>
        body {{ font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif; }}
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Announcement Bar -->
    <header class="text-white text-[11px] font-semibold py-1.5 px-3 border-b border-emerald-900 bg-[#022c22]">
        <div class="max-w-7xl mx-auto flex items-center justify-between gap-4">
            <div class="flex items-center gap-2 truncate">
                <span class="bg-emerald-500/20 text-emerald-300 px-2 py-0.5 rounded text-[10px] font-extrabold uppercase tracking-wide border border-emerald-400/30">Verified Employer Hub</span>
                <span class="truncate">{b_name} &bull; Direct Official Recruitment Drive</span>
            </div>
            <div class="hidden sm:flex items-center gap-3 shrink-0 text-emerald-200">
                <a href="../private-jobs.html" class="hover:text-white transition-colors flex items-center gap-1 font-bold text-emerald-400">
                    <span>&larr; Back to All Private Jobs</span>
                </a>
            </div>
        </div>
    </header>

    <!-- Main Navigation Bar -->
    <nav class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-neutral-200 shadow-2xs">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex items-center justify-between h-16 gap-3">
                <!-- Logo -->
                <a href="../index.html" class="flex items-center gap-2 shrink-0">
                    <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <div>
                        <span class="text-lg sm:text-xl font-black text-slate-900 tracking-tight leading-none">Rozgar<span class="text-blue-600">One</span></span>
                        <span class="text-[10px] font-extrabold uppercase tracking-widest text-emerald-600 bg-emerald-50 px-1.5 py-0.2 rounded ml-1 border border-emerald-200">Company Hub</span>
                    </div>
                </a>

                <!-- Desktop Navigation Links -->
                <div class="hidden md:flex items-center gap-2 text-xs font-semibold text-neutral-600">
                    <a href="../private-jobs.html" class="hover:text-blue-600 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors font-bold flex items-center gap-1">
                        <span>&larr; All Private Jobs</span>
                    </a>
                    <a href="../index.html" class="hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">🏛️ Govt Jobs</a>
                    <a href="https://t.me/rozgaroneofficial" target="_blank" rel="noopener noreferrer" class="text-blue-600 px-3 py-1.5 rounded-lg bg-blue-50 hover:bg-blue-100 transition-colors font-bold">
                        📢 Telegram Alerts
                    </a>
                </div>

                <!-- Right Action Buttons -->
                <div class="flex items-center gap-2">
                    <a href="../private-jobs.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold transition-all border border-slate-300">
                        <span>&larr;</span>
                        <span>Private Jobs</span>
                    </a>
                    <a href="{b_website}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-all shadow-xs">
                        <span>Official Portal &nearr;</span>
                    </a>
                </div>
            </div>
        </div>
    </nav>

    <!-- Main Container -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-6 flex-1 w-full space-y-6">

        <!-- Breadcrumb -->
        <nav class="flex items-center gap-2 text-xs text-slate-500 font-medium">
            <a href="../index.html" class="hover:text-blue-600">Home</a>
            <span>&rsaquo;</span>
            <a href="../private-jobs.html" class="hover:text-blue-600">Private Jobs</a>
            <span>&rsaquo;</span>
            <span class="text-slate-900 font-bold">{b_name}</span>
        </nav>

        <!-- Company Hero Header Card -->
        <section class="bg-white border border-neutral-200 rounded-3xl p-6 sm:p-8 shadow-xs relative overflow-hidden">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
                <div class="flex items-start gap-5">
                    <div class="w-20 h-20 sm:w-24 sm:h-24 rounded-2xl bg-white border border-slate-200 p-2 shrink-0 shadow-xs flex items-center justify-center">
                        <img src="../assets/{b_logo}" alt="{b_name} Logo" class="w-full h-full object-contain" onerror="this.src='../assets/logo-default.svg'">
                    </div>
                    <div>
                        <div class="flex items-center gap-2 flex-wrap mb-1.5">
                            <span class="bg-emerald-100 text-emerald-800 font-black px-2.5 py-0.5 rounded-full text-xs flex items-center gap-1">
                                <span>&#10003;</span> Verified Corporate Employer
                            </span>
                            <span class="bg-slate-100 text-slate-700 font-bold px-2.5 py-0.5 rounded-full text-xs">
                                {b_ind}
                            </span>
                        </div>
                        <h1 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
                            {b_name} Careers &amp; Recruitment 2026
                        </h1>
                        <p class="text-xs sm:text-sm text-slate-500 font-medium mt-1">
                            {b_legal} &bull; Head Office: {b_hq}
                        </p>
                    </div>
                </div>

                <!-- Stats Callout -->
                <div class="flex items-center gap-3 shrink-0 self-start md:self-center bg-slate-50 border border-slate-200 p-4 rounded-2xl">
                    <div class="text-center px-3 border-r border-slate-200">
                        <span class="text-2xl sm:text-3xl font-black text-blue-600 block">{total_active}</span>
                        <span class="text-[11px] font-bold text-slate-500 uppercase tracking-wide">Active Drives</span>
                    </div>
                    <div class="text-center px-3">
                        <span class="text-2xl sm:text-3xl font-black text-emerald-600 block">&#8377;0</span>
                        <span class="text-[11px] font-bold text-slate-500 uppercase tracking-wide">Application Fee</span>
                    </div>
                </div>
            </div>

            <!-- Overview Text -->
            <p class="text-xs sm:text-sm text-slate-600 mt-5 pt-5 border-t border-slate-100 leading-relaxed font-normal">
                {b_desc}
            </p>

            <div class="flex items-center gap-3 mt-4 flex-wrap">
                <a href="{b_website}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold transition-all shadow-xs">
                    <span>Visit {b_name} Official Careers Website</span>
                    <span>&nearr;</span>
                </a>
                <a href="#active-jobs" class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold transition-all border border-slate-300">
                    <span>View All {total_active} Active Openings</span>
                    <span>&darr;</span>
                </a>
            </div>
        </section>

        <!-- Active Jobs List Section -->
        <section id="active-jobs" class="bg-white border border-neutral-200 rounded-3xl p-5 sm:p-7 shadow-xs scroll-mt-20">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-emerald-600 inline-block"></span>
                    <div>
                        <h2 class="text-base sm:text-xl font-black text-neutral-900 tracking-tight">
                            Active Job Vacancies at {b_name}
                        </h2>
                        <p class="text-xs text-neutral-500 font-medium">Direct official hiring drives currently accepting online applications</p>
                    </div>
                </div>
                <span class="px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 text-xs font-bold border border-emerald-200 shrink-0 self-start sm:self-auto">
                    {total_active} Active Roles
                </span>
            </div>

            <!-- Grid of Job Openings -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                {active_cards_html}
            </div>
        </section>

        {archived_section_html}

        <!-- Recruitment Transparency Notice -->
        <div class="bg-amber-50/70 border border-amber-200/80 rounded-2xl p-5 text-amber-900 text-xs leading-relaxed space-y-1.5">
            <div class="flex items-center gap-2 font-bold text-amber-950 text-sm">
                <span>&#128737;&#65039;</span>
                <span>Important Candidate Advisory &bull; 100% Genuine Direct Hiring</span>
            </div>
            <p>
                <strong>RozgarOne</strong> only publishes direct verified hiring drives from <strong>{b_legal}</strong>. Neither {b_name} nor RozgarOne ever asks candidates to pay any registration, interview, training, or laptop security fees.
            </p>
            <p class="text-amber-800">
                If anyone demands money offering guaranteed placement at {b_name}, report immediately. Always verify job postings on the official careers portal: <a href="{b_website}" target="_blank" rel="noopener noreferrer" class="underline font-bold text-amber-950">{b_website}</a>.
            </p>
        </div>

    </main>

    <!-- Footer -->
    <footer class="bg-white border-t border-neutral-200 mt-12 py-8 text-xs text-slate-500">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 flex flex-col md:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-2">
                <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-6 h-6 rounded-lg">
                <span class="font-black text-slate-900">RozgarOne &bull; Free Employment Information Portal</span>
            </div>
            <div class="flex items-center gap-4">
                <a href="../private-jobs.html" class="hover:text-blue-600 font-semibold">Private Jobs</a>
                <span>&bull;</span>
                <a href="../index.html" class="hover:text-blue-600 font-semibold">Govt Jobs</a>
                <span>&bull;</span>
                <a href="https://t.me/rozgaroneofficial" target="_blank" rel="noopener noreferrer" class="text-blue-600 font-bold">Join Telegram</a>
            </div>
        </div>
    </footer>

</body>
</html>
"""
    return html

def run_generate_all_hubs(active_jobs_map=None):
    registry_file = os.path.join(BASE_DIR, "data", "private_jobs_registry.json")
    if not os.path.exists(registry_file):
        print("Registry file not found!")
        return

    with open(registry_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    reg_jobs = data.get("jobs", {})
    print(f"Loaded {len(reg_jobs)} jobs from registry.")

    # Group jobs by brand
    brand_jobs_map = {b_slug: [] for b_slug in BRAND_DEFINITIONS.keys()}

    unmatched_count = 0
    for slug, j in reg_jobs.items():
        job_data = active_jobs_map.get(slug, j) if active_jobs_map else j
        matched_slug = match_brand_for_job(job_data)
        if matched_slug and matched_slug in brand_jobs_map:
            brand_jobs_map[matched_slug].append(job_data)
        else:
            unmatched_count += 1
            print(f"Unmatched job: {slug} | Company: {j.get('company')}")

    generated_count = 0
    brand_summary = []

    for b_slug, b_jobs in brand_jobs_map.items():
        if not b_jobs:
            continue
        b_info = BRAND_DEFINITIONS[b_slug]
        page_html = build_company_hub_page(b_slug, b_info, b_jobs)

        # Write to frontend/companies/{b_slug}.html
        target_path = os.path.join(companies_dir, f"{b_slug}.html")
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(page_html)

        # Also write to frontend/company/{b_slug}.html for singular routing support
        alias_path = os.path.join(company_alias_dir, f"{b_slug}.html")
        with open(alias_path, "w", encoding="utf-8") as f:
            f.write(page_html)

        generated_count += 1
        active_cnt = len([j for j in b_jobs if not j.get("is_expired", False)])
        brand_summary.append({
            "slug": b_slug,
            "name": b_info["name"],
            "logo": b_info["logo"],
            "count": active_cnt
        })

    print(f"\nSuccessfully generated {generated_count} Company Hub Pages in frontend/companies/ and frontend/company/!")
    print(f"Unmatched jobs: {unmatched_count}")

    # Save summary json for quick reference by rebuild_private_jobs_page_complete.py
    summary_path = os.path.join(BASE_DIR, "data", "company_hubs_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(brand_summary, f, indent=2)

if __name__ == "__main__":
    run_generate_all_hubs()
