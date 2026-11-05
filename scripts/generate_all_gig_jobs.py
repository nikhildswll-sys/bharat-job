import os
import subprocess
import json

gig_jobs = [
    # ================= ZOMATO =================
    {
        "slug": "zomato-customer-support-associate-chat-voice-2026.html",
        "title": "Zomato Customer Support Associate (Chat & Voice - Remote / Hybrid) 2026 Recruitment",
        "short_title": "Zomato Customer & Order Support Associate",
        "company": "Zomato Limited",
        "vacancies": "1,400+ Posts",
        "salary_range": "Rs 2.50 - 3.80 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 20,000 - Rs 30,000 / month + Shift Allowance + Performance Incentives",
        "job_type": "Full-Time / Virtual Remote (Work From Home) & Hybrid",
        "location": "PAN India (Gurugram, Delhi NCR, Bengaluru, Hyderabad, Virtual WFH)",
        "qualification": "10+2 (12th Pass) OR Any Bachelor's Degree (BA, B.Com, B.Sc, BBA, BCA)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years on the date of application. Good communication in English and Hindi.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates. Zomato never charges any fees for recruitment.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Rolling Hiring / Ongoing Batches)",
        "kya_kaam_hoga": [
            "Assisting customers and delivery partners in real-time through Live Chat, In-App Support, and Inbound Voice calls regarding live food orders.",
            "Handling order tracking, restaurant preparation delays, delivery address updates, and wrong/missing item refund requests.",
            "De-escalating hungry and upset customers with polite, empathetic, and rapid solutions maintaining high customer satisfaction (CSAT).",
            "Coordinating with restaurant merchant partners and delivery fleet riders to resolve delivery roadblocks quickly.",
            "Logging order issues and feedback systematically into Zomato CRM ticketing systems."
        ],
        "selection_process": [
            "Online Application & Resume Submission on Zomato Careers Portal",
            "Online Typing Speed & Grammar Screening (Minimum 30 WPM with 90% Accuracy)",
            "Situational Customer Handling & Chat Simulation Test",
            "Virtual Video Technical / HR Interview",
            "Offer Letter Issuance & Work Setup Dispatch"
        ],
        "how_to_apply": [
            "Visit the official Zomato Careers link given below.",
            "Select 'Customer Experience / Support Associate' and click 'Apply'.",
            "Fill in your personal, academic details, and mobile contact number.",
            "Upload your updated resume and state your preferred work mode (WFH / Office).",
            "Complete the online typing and aptitude test within 48 hours of invitation.",
            "Attend the virtual interview upon shortlisting."
        ],
        "official_apply_url": "https://www.zomato.com/careers",
        "official_website": "https://www.zomato.com/",
        "logo_file": "logo-zomato.svg",
        "category_tags": "wfh entry"
    },
    {
        "slug": "zomato-restaurant-onboarding-merchant-executive-2026.html",
        "title": "Zomato Restaurant Onboarding & Merchant Operations Executive 2026",
        "short_title": "Zomato Restaurant Onboarding Executive",
        "company": "Zomato Limited",
        "vacancies": "850+ Posts",
        "salary_range": "Rs 3.00 - 4.50 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 24,000 - Rs 36,000 / month + Onboarding Incentives + Fuel / Travel Allowance",
        "job_type": "Full-Time / Field & Partner Operations",
        "location": "Delhi NCR, Mumbai, Bengaluru, Kolkata, Chennai, Pune, Ahmedabad, Jaipur, Lucknow (50+ Cities)",
        "qualification": "Any Bachelor's Degree (B.Com, BBA, B.Sc, BA, BCA) or Diploma with good communication",
        "min_age": 20,
        "max_age": 32,
        "age_rules": "Minimum age 20 years. 2-wheeler vehicle with valid driving license preferred for field visits.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Meeting local restaurants, cafes, cloud kitchens, and sweet shops to pitch and onboard them onto the Zomato food delivery platform.",
            "Collecting FSSAI food licenses, GST certificates, bank account documents, and executing digital merchant agreements.",
            "Setting up restaurant digital menus, pricing, item photographs, packaging guidelines, and operating hours in the Zomato Merchant App.",
            "Training restaurant owners and managers on accepting orders, using Zomato POS merchant tablets, and managing inventory stock-outs.",
            "Helping restaurants optimize their profile, ratings, and running promotional discount campaigns to boost their order volumes."
        ],
        "selection_process": [
            "Online Application on Zomato Careers",
            "Telephonic Screening on Sales & Local Market Knowledge",
            "Face-to-Face or Video Interview with City Business Manager",
            "Document Verification (Degree, Driving License, Aadhaar)",
            "Offer Letter & Welcome Onboarding Kit"
        ],
        "how_to_apply": [
            "Click the official Zomato Restaurant Operations career link below.",
            "Select your preferred city location and role title.",
            "Submit your contact info, graduation credentials, and resume.",
            "Receive call from local Zomato HR recruitment team for screening."
        ],
        "official_apply_url": "https://www.zomato.com/careers",
        "official_website": "https://www.zomato.com/",
        "logo_file": "logo-zomato.svg",
        "category_tags": "entry"
    },
    {
        "slug": "zomato-delivery-fleet-operations-coordinator-2026.html",
        "title": "Zomato City Delivery Fleet Operations Coordinator 2026 Recruitment",
        "short_title": "Zomato Delivery Fleet Operations Coordinator",
        "company": "Zomato Logistics Services Ltd",
        "vacancies": "1,100+ Posts",
        "salary_range": "Rs 2.80 - 4.20 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 22,000 - Rs 32,000 / month + Performance Bonus + Medical Insurance",
        "job_type": "Full-Time / City Hub Operations",
        "location": "PAN India (Covering 80+ Major Tier-1, Tier-2 & Tier-3 Cities)",
        "qualification": "10+2 (12th Pass) / Any Graduate",
        "min_age": 19,
        "max_age": 34,
        "age_rules": "Minimum age 19 years. Basic smartphone and computer literacy required.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Managing day-to-day delivery partner fleet operations, attendance, and shift allocation across designated city delivery zones.",
            "Onboarding new delivery rider partners, verifying driving licenses, vehicle RC, bank account details, and handing out Zomato delivery bags & t-shirts.",
            "Monitoring delivery partner active hours, on-time delivery rates, cancellation spikes, and rain/peak-hour surge deployment.",
            "Resolving delivery partner payout queries, emergency roadside distress calls, and order disputes.",
            "Conducting safety and traffic compliance training sessions for delivery partners."
        ],
        "selection_process": [
            "Online Application on Zomato Careers Portal",
            "Field Operations Aptitude Assessment",
            "HR & Area Operations Manager Interview",
            "Document Verification & Background Check",
            "Formal Offer Letter & Hub Assignment"
        ],
        "how_to_apply": [
            "Open the Zomato Logistics application link below.",
            "Select 'Fleet Operations Coordinator' and choose your state/city.",
            "Enter your personal credentials and educational qualification.",
            "Attend the interview at the designated local Zomato Hub office."
        ],
        "official_apply_url": "https://www.zomato.com/careers",
        "official_website": "https://www.zomato.com/",
        "logo_file": "logo-zomato.svg",
        "category_tags": "entry"
    },

    # ================= BLINKIT =================
    {
        "slug": "blinkit-dark-store-warehouse-picker-packer-2026.html",
        "title": "Blinkit Dark Store Warehouse Order Picker & Packer 2026 Recruitment (10-Minute Delivery Hub)",
        "short_title": "Blinkit Dark Store Order Picker & Packer",
        "company": "Blink Commerce Private Limited (Blinkit)",
        "vacancies": "2,800+ Posts",
        "salary_range": "Rs 2.20 - 3.40 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 18,000 - Rs 26,000 / month + Overtime Pay + Attendance Bonus + Night Shift Allowance",
        "job_type": "Full-Time / On-Site Dark Store Operations",
        "location": "Delhi NCR, Bengaluru, Mumbai, Hyderabad, Kolkata, Chennai, Pune, Ahmedabad, Chandigarh, Lucknow",
        "qualification": "10th Pass / 12th Pass / ITI (Any Stream)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years on the date of application. Valid Aadhaar card and PAN card mandatory.",
        "application_fee": "Rs 0 (NIL) - Absolutely Free. Blinkit does not charge any registration fees.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Continuous Ongoing Hiring Drives)",
        "kya_kaam_hoga": [
            "Receiving instant grocery and household orders via handheld mobile scanner device at the neighborhood Blinkit Dark Store.",
            "Navigating dark store inventory aisles quickly to pick ordered items (vegetables, dairy, FMCG, electronics) within 90 seconds.",
            "Inspecting picked items for correct quantity, expiry dates, packaging seal, and zero damage.",
            "Bagging and sealing items safely into eco-friendly Blinkit paper delivery bags and attaching computerized order token barcodes.",
            "Handing over sealed orders to waiting delivery partners for 10-minute doorstep dispatch."
        ],
        "selection_process": [
            "Online Application or Walk-in at Local Blinkit Dark Store",
            "Document Verification (Aadhaar Card, 10th/12th Marksheet, Bank Passbook)",
            "Basic Product Scanning & Reading Speed Test",
            "Store Safety Orientation & Brief Walkthrough",
            "Spot Offer Letter & Immediate Next-Day Joining"
        ],
        "how_to_apply": [
            "Visit the official Blinkit Careers recruitment link below.",
            "Select 'Dark Store Operations Associate / Picker & Packer'.",
            "Choose your neighborhood city / pin-code area.",
            "Submit your mobile number, verify OTP, and fill basic personal details.",
            "Visit the nearest Blinkit Dark Store with your original documents for immediate joining."
        ],
        "official_apply_url": "https://blinkit.com/careers",
        "official_website": "https://blinkit.com/",
        "logo_file": "logo-blinkit.svg",
        "category_tags": "entry"
    },
    {
        "slug": "blinkit-inventory-store-associate-2026.html",
        "title": "Blinkit Dark Store Inventory & Fresh Quality Associate 2026 Recruitment",
        "short_title": "Blinkit Inventory & Quality Associate",
        "company": "Blink Commerce Private Limited (Blinkit)",
        "vacancies": "1,200+ Posts",
        "salary_range": "Rs 2.60 - 3.80 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 21,000 - Rs 30,000 / month + Performance Bonus + Health Insurance",
        "job_type": "Full-Time / Dark Store Inventory Operations",
        "location": "PAN India (All Metro & Tier-1 Cities with Blinkit Operations)",
        "qualification": "12th Pass / Any Bachelor's Degree / Diploma",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years. Maximum age 32 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Receiving inbound grocery, dairy, and FMCG trucks arriving from Mother Hubs at the neighborhood dark store.",
            "Verifying purchase order quantities, batch numbers, manufacturing dates, and inspecting fresh fruits/vegetables for freshness standards.",
            "Stowing new inventory systematically into assigned temperature-controlled shelves, chillers, and deep freezers.",
            "Conducting daily cycle counts and inventory reconciliations to detect stock shrinkage, damages, or discrepancies.",
            "Managing near-expiry stock rotation (FIFO - First In First Out) and marking damaged items for vendor return."
        ],
        "selection_process": [
            "Online Application on Blinkit Careers",
            "Inventory Basic Maths & Counting Skill Test",
            "Interview with Dark Store Manager",
            "Document Verification & Background Check",
            "Formal Offer Letter & Operational Training"
        ],
        "how_to_apply": [
            "Open the official Blinkit Store Inventory application link below.",
            "Fill in your educational qualification, city preference, and prior store experience (if any).",
            "Submit your application and appear for interview at the local store hub."
        ],
        "official_apply_url": "https://blinkit.com/careers",
        "official_website": "https://blinkit.com/",
        "logo_file": "logo-blinkit.svg",
        "category_tags": "entry"
    },
    {
        "slug": "blinkit-dark-store-shift-supervisor-2026.html",
        "title": "Blinkit Dark Store Shift Operations Supervisor 2026 Recruitment",
        "short_title": "Blinkit Dark Store Shift Supervisor",
        "company": "Blink Commerce Private Limited (Blinkit)",
        "vacancies": "650+ Posts",
        "salary_range": "Rs 3.50 - 5.20 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 28,000 - Rs 42,000 / month + Shift Allowance + Quarterly Performance Bonus",
        "job_type": "Full-Time / Shift Leadership Operations",
        "location": "Delhi NCR, Bengaluru, Mumbai, Hyderabad, Kolkata, Chennai, Pune, Ahmedabad",
        "qualification": "Graduate in Any Stream / Diploma (Freshers with leadership skills or 1-2 years experience)",
        "min_age": 21,
        "max_age": 35,
        "age_rules": "Minimum age 21 years. Ready to work in rotational day/night shifts.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Leading a shift of 25-40 store pickers, packers, loaders, and inventory associates during designated operational hours.",
            "Ensuring 100% of store orders are picked, packed, and handed over within the strict 2.5-minute fulfillment threshold.",
            "Monitoring dark store system dashboards, order backlogs, stock-out alerts, and real-time rider wait times.",
            "Managing store staff attendance, shift rosters, overtime allocation, and resolving on-floor operational bottlenecks.",
            "Maintaining 100% compliance with dark store safety protocols, fire regulations, hygiene, and audit readiness."
        ],
        "selection_process": [
            "Online Registration on Blinkit Careers Portal",
            "Operations & People Management Scenario Assessment",
            "Technical & Leadership Interview with Area Operations Lead",
            "Document Verification & Background Checks",
            "Offer Letter Release & Store Placement"
        ],
        "how_to_apply": [
            "Access the Blinkit Shift Supervisor careers link below.",
            "Upload your updated resume detailing academic and operational background.",
            "Select your preferred city and complete the online interview questionnaire."
        ],
        "official_apply_url": "https://blinkit.com/careers",
        "official_website": "https://blinkit.com/",
        "logo_file": "logo-blinkit.svg",
        "category_tags": "entry"
    },

    # ================= RAPIDO =================
    {
        "slug": "rapido-captain-onboarding-field-executive-2026.html",
        "title": "Rapido Captain Onboarding & Field KYC Executive 2026 Recruitment",
        "short_title": "Rapido Captain Onboarding Executive",
        "company": "Roppen Transportation Services Pvt Ltd (Rapido)",
        "vacancies": "1,500+ Posts",
        "salary_range": "Rs 2.20 - 3.50 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 18,000 - Rs 28,000 / month + Onboarding Per-Driver Incentives + Fuel Allowance",
        "job_type": "Full-Time / City Field Operations",
        "location": "PAN India (Delhi NCR, Bengaluru, Hyderabad, Chennai, Kolkata, Pune, Jaipur, Patna, Indore, 100+ Cities)",
        "qualification": "10th Pass / 12th Pass / Any Stream",
        "min_age": 18,
        "max_age": 34,
        "age_rules": "Minimum age 18 years. Android smartphone literacy required.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Interacting with bike, auto, and cab drivers to explain Rapido Captain earnings, flexible hours, and daily payout benefits.",
            "Verifying driver documents: Commercial/Personal Driving License, Vehicle Registration (RC), Insurance, and Aadhaar Card.",
            "Completing online Captain App profile creation, selfie verification, and digital KYC verification on the Rapido Partner Portal.",
            "Handing out branded Rapido helmets, safety jackets, and explaining app navigation, ride acceptance, and safety protocols.",
            "Organizing and managing on-ground captain registration camps at metro stations, auto stands, and petrol pumps."
        ],
        "selection_process": [
            "Online Application or Walk-in at Regional Rapido City Office",
            "Field Communication & Hindi / Regional Language Assessment",
            "Document Verification (10th/12th Marksheet, Aadhaar)",
            "HR Discussion & Target-Structure Orientation",
            "Immediate Appointment Letter & Territory Allocation"
        ],
        "how_to_apply": [
            "Visit the official Rapido Careers portal link below.",
            "Select 'Captain Onboarding / Field Operations Executive'.",
            "Enter your city, mobile contact, and educational details.",
            "Attend the walk-in interview at the nearest Rapido City Office."
        ],
        "official_apply_url": "https://www.rapido.bike/Careers",
        "official_website": "https://www.rapido.bike/",
        "logo_file": "logo-rapido.svg",
        "category_tags": "entry"
    },
    {
        "slug": "rapido-customer-rider-support-associate-2026.html",
        "title": "Rapido Customer & Rider Support Operations Associate (Chat & Voice - WFH / Hybrid) 2026",
        "short_title": "Rapido Customer & Captain Support Associate",
        "company": "Roppen Transportation Services Pvt Ltd (Rapido)",
        "vacancies": "950+ Posts",
        "salary_range": "Rs 2.50 - 3.80 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 20,000 - Rs 30,000 / month + Shift Allowances + Internet Allowance",
        "job_type": "Full-Time / Virtual WFH & Hybrid",
        "location": "Bengaluru, Hyderabad, Virtual PAN India (Work From Home)",
        "qualification": "10+2 (12th Pass) OR Any Graduate",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years. Fluency in English + Hindi / South Indian regional languages.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Answering live rider and captain queries regarding active ride bookings, fare calculations, route deviations, and digital payment failures.",
            "Handling ride safety emergencies (SOS alerts, lost & found items, passenger grievances) with high urgency and empathy.",
            "Assisting bike taxi and auto captains with payout reconciliations, wallet balance issues, and incentive clarifications.",
            "Managing ticket escalations in Rapido CRM and collaborating with city operations teams to resolve captain account suspensions.",
            "Maintaining compliance with quality audit standards, customer satisfaction ratings, and call handling times."
        ],
        "selection_process": [
            "Online Application on Rapido Careers",
            "Online English & Grammar Aptitude Assessment",
            "Customer Handling Simulation Call / Chat Evaluation",
            "Virtual Video Technical / HR Interview",
            "Offer Letter & Laptop Setup Dispatch"
        ],
        "how_to_apply": [
            "Click the official Rapido Support career link below.",
            "Select 'Support Operations Associate - Remote / Hybrid'.",
            "Upload your resume and submit personal details.",
            "Take the online assessment via the link sent to your registered email."
        ],
        "official_apply_url": "https://www.rapido.bike/Careers",
        "official_website": "https://www.rapido.bike/",
        "logo_file": "logo-rapido.svg",
        "category_tags": "wfh entry"
    },
    {
        "slug": "rapido-city-operations-fleet-coordinator-2026.html",
        "title": "Rapido City Fleet Operations & Safety Coordinator 2026 Recruitment",
        "short_title": "Rapido City Fleet Operations Coordinator",
        "company": "Roppen Transportation Services Pvt Ltd (Rapido)",
        "vacancies": "600+ Posts",
        "salary_range": "Rs 3.20 - 4.80 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 25,000 - Rs 38,000 / month + Performance Bonus + Health Coverage",
        "job_type": "Full-Time / City Hub Operations",
        "location": "Delhi NCR, Bengaluru, Hyderabad, Chennai, Kolkata, Pune, Ahmedabad, Lucknow",
        "qualification": "Any Bachelor's Degree (B.Tech, BBA, B.Com, B.Sc, BA) or Diploma",
        "min_age": 21,
        "max_age": 34,
        "age_rules": "Minimum age 21 years. Analytical and problem-solving skills required.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Monitoring city-wide live ride demand-supply metrics, captain availability, cancellation rates, and peak-hour pricing surcharges.",
            "Identifying high-demand transit hubs (metro stations, IT tech parks, railway stations) and organizing captain clusters.",
            "Investigating safety incidents, rider complaints, and coordinating with local authorities or traffic police when necessary.",
            "Analyzing ride completion data and running city-level incentives to improve captain retention and passenger ride reliability.",
            "Organizing captain welfare meets, reward programs, and health check-up camps."
        ],
        "selection_process": [
            "Online Application Submission on Rapido Careers",
            "Analytical Case-Study & Excel Screening",
            "Interview with City General Manager",
            "Background Verification & Offer Letter Issuance"
        ],
        "how_to_apply": [
            "Access the official Rapido City Operations application link below.",
            "Submit your profile, resume, and preferred base city.",
            "Attend the virtual or office interview upon shortlisting."
        ],
        "official_apply_url": "https://www.rapido.bike/Careers",
        "official_website": "https://www.rapido.bike/",
        "logo_file": "logo-rapido.svg",
        "category_tags": "entry"
    },

    # ================= SWIGGY =================
    {
        "slug": "swiggy-partner-support-operations-associate-2026.html",
        "title": "Swiggy Customer & Delivery Partner Support Associate (Remote / WFH) 2026 Recruitment",
        "short_title": "Swiggy Partner Support Associate (WFH)",
        "company": "Bundl Technologies Pvt Ltd (Swiggy)",
        "vacancies": "1,600+ Posts",
        "salary_range": "Rs 2.80 - 4.20 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 22,000 - Rs 32,000 / month + WFH Internet Allowance + Night Shift Allowance",
        "job_type": "Full-Time / Virtual Remote (100% Work From Home)",
        "location": "PAN India (Virtual Remote - Work from Any Location in India)",
        "qualification": "10+2 (12th Pass) OR Any Bachelor's Degree (BA, B.Com, B.Sc, BBA, BCA, B.Tech)",
        "min_age": 18,
        "max_age": 33,
        "age_rules": "Minimum age 18 years on date of application. Good communication in English and Hindi.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates. Swiggy never charges placement or application fees.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Resolving live customer, restaurant, and delivery partner queries regarding live food deliveries via In-App Chat, Email, and Voice calls.",
            "Investigating delivery delays, incorrect items delivered, order cancellation requests, and initiating instant wallet/bank refunds.",
            "De-escalating distressed customers with patience, empathy, high speed, and adherence to Swiggy service level agreements (SLAs).",
            "Assisting delivery partners with GPS route recalculations, bad weather allowances, and delivery customer unreachability.",
            "Accurately documenting order dispute resolution details into Swiggy internal CRM tools."
        ],
        "selection_process": [
            "Online Application on Swiggy Careers Portal",
            "Online English Grammar, Typing Speed & Comprehension Assessment",
            "Customer Scenario & Situational Problem Solving Simulation",
            "Virtual Video Technical & HR Interview",
            "Offer Letter Rollout & Home Delivery of Laptop & Headset"
        ],
        "how_to_apply": [
            "Visit the official Swiggy Careers recruitment link given below.",
            "Search for 'Customer Support Associate - Remote India' and click 'Apply Now'.",
            "Register with your email ID, upload your resume, and fill your academic background.",
            "Complete the online assessment sent to your email within 48 hours.",
            "Upon selection, complete digital onboarding and receive your WFH equipment."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-swiggy.svg",
        "category_tags": "wfh entry"
    },
    {
        "slug": "swiggy-restaurant-partnership-sales-executive-2026.html",
        "title": "Swiggy Restaurant Partnership & Business Sales Executive 2026 Recruitment",
        "short_title": "Swiggy Restaurant Partnership Executive",
        "company": "Bundl Technologies Pvt Ltd (Swiggy)",
        "vacancies": "900+ Posts",
        "salary_range": "Rs 3.20 - 5.00 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 25,000 - Rs 40,000 / month + Lucrative Sales Commission + Travel / Fuel Reimbursement",
        "job_type": "Full-Time / Field Sales & Account Management",
        "location": "Delhi NCR, Bengaluru, Mumbai, Hyderabad, Kolkata, Chennai, Pune, Ahmedabad, Chandigarh, Lucknow",
        "qualification": "Any Bachelor's Degree (B.Com, BBA, B.Sc, BA, BCA, B.Tech) with persuasive communication",
        "min_age": 20,
        "max_age": 32,
        "age_rules": "Minimum age 20 years. 2-wheeler with valid driving license preferred.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Identifying, contacting, and visiting popular local restaurants, food trucks, and bakery joints to pitch Swiggy partnership.",
            "Negotiating commercial commission terms, advertising packages, and signing legal digital partner agreements.",
            "Collecting restaurant FSSAI, GST, bank documents, and configuring menus, dish descriptions, and pricing on Swiggy Partner App.",
            "Training restaurant kitchen staff on order management tablets, packaging best practices, and avoiding cancellation penalties.",
            "Conducting monthly business reviews with restaurant partners to help them grow order volumes and run Swiggy One offers."
        ],
        "selection_process": [
            "Online Application on Swiggy Careers Portal",
            "Telephonic Screening on Commercial & Negotiation Acumen",
            "In-Person or Video Interview with Area Business Lead",
            "Document Verification & Background Check",
            "Offer Letter & Field Onboarding Program"
        ],
        "how_to_apply": [
            "Click the official Swiggy Restaurant Partnership application link below.",
            "Select your preferred city location and submit your resume.",
            "Attend the interview upon receiving invitation from Swiggy Talent Acquisition."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-swiggy.svg",
        "category_tags": "entry"
    },
    {
        "slug": "swiggy-delivery-operations-fleet-associate-2026.html",
        "title": "Swiggy Delivery Fleet & Logistics Operations Associate 2026 Recruitment",
        "short_title": "Swiggy Delivery Fleet Operations Associate",
        "company": "Bundl Technologies Pvt Ltd (Swiggy)",
        "vacancies": "1,350+ Posts",
        "salary_range": "Rs 2.60 - 3.80 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 20,000 - Rs 30,000 / month + Shift Allowance + Group Health Insurance",
        "job_type": "Full-Time / City Hub Logistics",
        "location": "PAN India (Operating in 100+ Tier-1, Tier-2 and Tier-3 Cities)",
        "qualification": "10+2 (12th Pass) / Any Graduate",
        "min_age": 18,
        "max_age": 34,
        "age_rules": "Minimum age 18 years. Maximum age 34 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Supervising on-ground delivery rider fleet across assigned micro-zones, monitoring active rider count, and shift logins.",
            "Onboarding new delivery partners, conducting physical document verification (DL, RC, Aadhaar), and issuing Swiggy insulated delivery bags.",
            "Managing peak lunch and dinner hour order surges, dispatching standby riders to high-demand restaurant clusters.",
            "Resolving delivery partner payout queries, emergency accidental support, and delivery dispute appeals.",
            "Conducting safety orientations, helmet compliance checks, and customer politeness workshops for riders."
        ],
        "selection_process": [
            "Online Application on Swiggy Careers Portal",
            "Logistics Aptitude & City Geography Screening",
            "Interview with City Operations Lead",
            "Document Verification & Joining Formalities"
        ],
        "how_to_apply": [
            "Access the Swiggy Delivery Operations recruitment link below.",
            "Select your nearest city hub and fill the online registration form.",
            "Report to the regional Swiggy Hub with original documents upon invitation."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-swiggy.svg",
        "category_tags": "entry"
    },

    # ================= SWIGGY INSTAMART =================
    {
        "slug": "swiggy-instamart-dark-store-picker-packer-2026.html",
        "title": "Swiggy Instamart Dark Store Order Picker & Packer 2026 Recruitment (Quick Commerce Hub)",
        "short_title": "Swiggy Instamart Dark Store Picker & Packer",
        "company": "Bundl Technologies Pvt Ltd (Swiggy Instamart)",
        "vacancies": "3,100+ Posts",
        "salary_range": "Rs 2.20 - 3.40 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 18,000 - Rs 26,000 / month + Overtime Pay + Attendance Allowance + Night Shift Pay",
        "job_type": "Full-Time / On-Site Dark Store Operations",
        "location": "Delhi NCR, Bengaluru, Mumbai, Hyderabad, Kolkata, Chennai, Pune, Ahmedabad, Jaipur, Kochi",
        "qualification": "10th Pass / 12th Pass / ITI Pass (Any Stream)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years on the date of application. Valid government ID proof (Aadhaar Card) mandatory.",
        "application_fee": "Rs 0 (NIL) - Absolutely Free. Zero registration fees.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Continuous Year-Round Hiring Drives)",
        "kya_kaam_hoga": [
            "Receiving instant grocery and household orders via handheld smart scanners at the local Swiggy Instamart Pod/Dark Store.",
            "Locating and picking ordered items across aisles (dairy, fruits, snacks, beverages, household supplies) within 90 seconds.",
            "Scanning barcodes to ensure 100% item accuracy, checking expiry dates, and checking for zero packaging leakage or damage.",
            "Neatly packing picked items into branded Swiggy Instamart carry bags and sealing with computerized dispatch tokens.",
            "Handing over packed order bags to waiting delivery executives for rapid 10-15 minute doorstep fulfillment."
        ],
        "selection_process": [
            "Online Application or Direct Walk-in at Local Instamart Pod",
            "Document Verification (10th/12th Marksheet, Aadhaar Card, Bank Passbook)",
            "Basic Reading & Barcode Scanner Handling Check",
            "Store Safety & Hygiene Briefing",
            "Spot Offer Letter & Immediate Next-Day Onboarding"
        ],
        "how_to_apply": [
            "Click the official Swiggy Instamart application link below.",
            "Select 'Instamart Dark Store Associate' and choose your preferred city and neighborhood pod.",
            "Submit your mobile number, verify via OTP, and enter your basic details.",
            "Visit the local Swiggy Instamart pod with your documents for spot joining."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-instamart.svg",
        "category_tags": "entry"
    },
    {
        "slug": "swiggy-instamart-inventory-inbound-associate-2026.html",
        "title": "Swiggy Instamart Inbound Grocery & Fresh Inventory Associate 2026 Recruitment",
        "short_title": "Swiggy Instamart Inventory Associate",
        "company": "Bundl Technologies Pvt Ltd (Swiggy Instamart)",
        "vacancies": "1,400+ Posts",
        "salary_range": "Rs 2.50 - 3.60 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 20,000 - Rs 28,000 / month + Shift Allowance + Medical Coverage",
        "job_type": "Full-Time / Pod Inventory Operations",
        "location": "PAN India (All Metro & Tier-1 Cities with Instamart Presence)",
        "qualification": "10th Pass / 12th Pass / Graduate",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years. Maximum age 32 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026",
        "kya_kaam_hoga": [
            "Unloading inbound grocery shipments arriving from Central Distribution Warehouses at the local Instamart store.",
            "Conducting quality grading checks for fresh produce (vegetables, fruits, dairy, bakery items) as per company freshness benchmarks.",
            "Stocking shelves, chillers, and deep freezers using system bin-allocation barcode technology.",
            "Carrying out daily stock cycle counts to maintain 99.5% inventory record accuracy in the Instamart Warehouse Management System.",
            "Managing stock rotation following FIFO (First In First Out) and processing damaged or near-expiry items for disposal."
        ],
        "selection_process": [
            "Online Application on Swiggy Careers Portal",
            "Inventory Stock Screening & Basic Maths Test",
            "Interview with Instamart Pod Manager",
            "Document Verification & Medical Fitness Check",
            "Offer Letter & Operational Training"
        ],
        "how_to_apply": [
            "Open the official Swiggy Instamart Inventory hiring link below.",
            "Fill in your educational background, city preference, and submit resume.",
            "Attend the assessment and interview at the regional pod office."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-instamart.svg",
        "category_tags": "entry"
    },
    {
        "slug": "swiggy-instamart-store-shift-lead-2026.html",
        "title": "Swiggy Instamart Store Operations Shift Lead 2026 Recruitment",
        "short_title": "Swiggy Instamart Store Shift Lead",
        "company": "Bundl Technologies Pvt Ltd (Swiggy Instamart)",
        "vacancies": "750+ Posts",
        "salary_range": "Rs 3.80 - 5.50 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 30,000 - Rs 45,000 / month + Shift Allowance + Quarterly Performance Bonus",
        "job_type": "Full-Time / Store Leadership Operations",
        "location": "Delhi NCR, Bengaluru, Mumbai, Hyderabad, Kolkata, Chennai, Pune, Ahmedabad",
        "qualification": "Graduate in Any Stream / Diploma (Freshers with leadership aptitude or 1-2 years store experience)",
        "min_age": 21,
        "max_age": 35,
        "age_rules": "Minimum age 21 years. Ready to manage rotational day and night shifts.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Managing operational excellence of a Swiggy Instamart dark store during an 8-hour shift overseeing 30-50 on-floor staff.",
            "Ensuring 100% of incoming grocery orders are picked and packaged within the targeted 2-minute store threshold.",
            "Monitoring dark store inventory health, out-of-stock rates, cold-chain freezer temperatures, and rider handover times.",
            "Handling staff rostering, shift attendance, productivity scorecards, and floor safety standards.",
            "Maintaining 100% adherence to FSSAI food safety regulations, pest control routines, and inventory audit guidelines."
        ],
        "selection_process": [
            "Online Application on Swiggy Careers",
            "Store Operations & Problem-Solving Assessment",
            "Interview with Instamart City Operations Lead",
            "Background Verification & Reference Checks",
            "Formal Offer Letter & Store Assignment"
        ],
        "how_to_apply": [
            "Access the official Swiggy Instamart Store Lead career page below.",
            "Upload your resume highlighting any operational or educational leadership.",
            "Select your city and attend the interview round."
        ],
        "official_apply_url": "https://www.swiggy.com/careers",
        "official_website": "https://www.swiggy.com/",
        "logo_file": "logo-instamart.svg",
        "category_tags": "entry"
    }
]

def build_post_html(job):
    slug = job["slug"]
    title = job["title"]
    company = job["company"]
    short_title = job["short_title"]
    vacancies = job["vacancies"]
    salary_range = job["salary_range"]
    in_hand = job["in_hand"]
    job_type = job["job_type"]
    location = job["location"]
    qualification = job["qualification"]
    min_age = job["min_age"]
    max_age = job["max_age"]
    age_rules = job["age_rules"]
    application_fee = job.get("application_fee", "Rs 0 (100% Free Apply)")
    start_date = job.get("start_date", "Active Now")
    last_date = job.get("last_date", "Rolling Hiring / Active Batch")
    kya_kaam_hoga = job.get("kya_kaam_hoga", [])
    selection_process = job.get("selection_process", [])
    how_to_apply = job.get("how_to_apply", [])
    official_apply_url = job["official_apply_url"]
    official_website = job.get("official_website", "https://rozgarone.online")
    logo_file = job.get("logo_file", "logo-amazon.svg")
    pdf_file = job["slug"].replace(".html", ".pdf")

    kaam_html = "".join([f"""<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed">
                    <span class="text-emerald-600 font-bold text-base">&bull;</span>
                    <span>{k}</span>
                </li>""" for k in kya_kaam_hoga])
    
    selection_html = "".join([f"""<div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-xs shrink-0">{i+1}</span>
                    <span class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-200">{step}</span>
                </div>""" for i, step in enumerate(selection_process)])
    
    apply_steps_html = "".join([f"""<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-300 leading-relaxed">
                    <span class="w-5 h-5 rounded-md bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">{i+1}</span>
                    <span>{step}</span>
                </li>""" for i, step in enumerate(how_to_apply)])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — RozgarOne Verified Corporate Desk</title>
    <meta name="description" content="{title}: Full notification, vacancies, age limit, application fee (0), salary breakdown, daily job responsibilities (Kya Kaam Hoga), and direct official career apply links.">
    
    <!-- SEO Master Canonical & Social Tags -->
    <link rel="canonical" href="https://rozgarone.online/private-posts/{slug}">
    <meta name="keywords" content="{title}, {company} careers 2026, private jobs, work from home, fresher hiring, rozgarone">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    
    <!-- Open Graph -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title} — RozgarOne">
    <meta property="og:description" content="{title}: Complete recruitment details, 0 fee, official apply portal.">
    <meta property="og:url" content="https://rozgarone.online/private-posts/{slug}">
    <meta property="og:site_name" content="RozgarOne">
    
    <!-- Theme & Icons -->
    <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32x32.png">
    <meta name="theme-color" content="#059669">
    <link rel="stylesheet" href="../assets/tailwind.min.css">
    
    <style>
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
</head>
<body class="bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100 min-h-screen flex flex-col antialiased selection:bg-emerald-500 selection:text-white transition-colors duration-200">

    <!-- Top Navigation Bar -->
    <header class="sticky top-0 z-40 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-b border-slate-200 dark:border-slate-800 shadow-2xs">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex items-center justify-between h-14 sm:h-16 gap-3">
                <a href="../private-jobs.html" class="flex items-center gap-2 shrink-0">
                    <img src="../assets/favicon-192x192.png" alt="RozgarOne" class="w-8 h-8 rounded-lg shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <div>
                        <span class="text-lg sm:text-xl font-black text-slate-900 dark:text-white tracking-tight">Rozgar<span class="text-emerald-600">One</span></span>
                        <span class="text-[10px] font-extrabold uppercase tracking-widest text-emerald-600 bg-emerald-50 dark:bg-emerald-950/60 px-1.5 py-0.2 rounded ml-1 border border-emerald-200 dark:border-emerald-800">Private Desk</span>
                    </div>
                </a>

                <div class="flex items-center gap-2">
                    <a href="../private-jobs.html" class="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 transition-colors">
                        <span>&larr;</span>
                        <span>Back to Private Jobs</span>
                    </a>
                    <a href="../index.html" class="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-blue-50 dark:bg-blue-950 hover:bg-blue-100 text-xs font-bold text-blue-700 dark:text-blue-300 transition-colors">
                        <span>Govt Jobs</span>
                    </a>
                </div>
            </div>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="flex-1 max-w-5xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">

        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-2 text-xs text-slate-400 font-medium overflow-x-auto no-scrollbar">
            <a href="../index.html" class="hover:text-slate-900 dark:hover:text-white transition-colors">Home</a>
            <span>/</span>
            <a href="../private-jobs.html" class="hover:text-emerald-600 font-bold transition-colors">Private Jobs</a>
            <span>/</span>
            <span class="text-emerald-700 dark:text-emerald-400 font-bold">{company}</span>
            <span>/</span>
            <span class="text-slate-600 dark:text-slate-300 truncate max-w-xs sm:max-w-md">{short_title}</span>
        </nav>

        <!-- Official Free Verification Banner -->
        <div class="p-3.5 sm:p-4 bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800/60 rounded-2xl flex items-start gap-3 shadow-2xs">
            <span class="text-xl shrink-0">&#128737;</span>
            <div class="text-xs text-emerald-900 dark:text-emerald-200 leading-relaxed">
                <span class="font-extrabold block text-emerald-800 dark:text-emerald-300">100% Free Official Recruitment Drive:</span>
                {company} <strong>never charges any registration fee, security deposit, or interview charges</strong>. All links on this page redirect directly to official {company} career servers.
            </div>
        </div>

        <!-- Job Header Card -->
        <div class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div class="flex items-start gap-4">
                    <img src="../assets/{logo_file}" alt="{company}" class="w-14 h-14 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-xs">
                    <div>
                        <div class="flex items-center gap-2 mb-1.5 flex-wrap">
                            <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2.5 py-0.5 rounded-md text-[11px] uppercase tracking-wide">Verified Hiring 2026</span>
                            <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded-md text-[10px]">{job_type}</span>
                            <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded-md text-[10px]">{vacancies}</span>
                        </div>
                        <h1 class="text-lg sm:text-2xl font-black text-slate-900 dark:text-white leading-tight">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm text-slate-500 dark:text-slate-400 font-medium mt-1">
                            {company} &bull; Official Career Notification 2026
                        </p>
                    </div>
                </div>

                <div class="shrink-0 flex flex-col sm:items-end gap-2 pt-3 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                    <a href="#important-links" class="w-full sm:w-auto px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs sm:text-sm font-extrabold transition-all shadow-md flex items-center justify-center gap-2">
                        <span>Apply Official Online</span>
                        <span>&darr;</span>
                    </a>
                    <span class="text-[10px] text-emerald-600 font-bold flex items-center gap-1 justify-center sm:justify-end">
                        <span>&#10003;</span> No Application Fee (0)
                    </span>
                </div>
            </div>

            <!-- Key Quick Highlight Badges -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-6 pt-5 border-t border-slate-100 dark:border-slate-800">
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Annual CTC Package</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5">{salary_range}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Estimated In-Hand Pay</span>
                    <span class="text-xs sm:text-sm font-extrabold text-emerald-600 dark:text-emerald-400 block mt-0.5">{in_hand}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Work Location</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5 truncate">{location}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Required Qualification</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5 truncate">{qualification}</span>
                </div>
            </div>
        </div>

        <!-- 2-Column Overview Box: Important Dates & Application Fees -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <!-- Important Dates Card -->
            <div class="p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-slate-100 dark:border-slate-800">
                    <div class="w-7 h-7 rounded-lg bg-blue-50 dark:bg-blue-950 text-blue-600 flex items-center justify-center font-bold text-xs">
                        &#128197;
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 dark:text-white">Important Dates</h3>
                </div>
                <div class="space-y-2.5 text-xs">
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Application Open Date</span>
                        <span class="text-slate-900 dark:text-white font-bold">{start_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Application Last Date</span>
                        <span class="text-emerald-600 font-extrabold">{last_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Assessment / Interview Date</span>
                        <span class="text-slate-900 dark:text-white font-bold">Within 7-14 Days of Applying</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5">
                        <span class="text-slate-500 dark:text-slate-400">Joining Timeline</span>
                        <span class="text-slate-900 dark:text-white font-bold">Immediate / 15-30 Days</span>
                    </div>
                </div>
            </div>

            <!-- Application Fees Card -->
            <div class="p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-slate-100 dark:border-slate-800">
                    <div class="w-7 h-7 rounded-lg bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-xs">
                        &#128176;
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 dark:text-white">Application Fee Details</h3>
                </div>
                <div class="space-y-2.5 text-xs">
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">General / OBC / EWS Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">SC / ST / PwD Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">All Female Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5">
                        <span class="text-slate-500 dark:text-slate-400">Payment Mode</span>
                        <span class="text-slate-900 dark:text-white font-bold">No Fee Required (Direct Free Apply)</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Age Limit & Qualification Box -->
        <div class="p-5 sm:p-6 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
            <div class="flex items-center gap-2 pb-3 mb-4 border-b border-slate-100 dark:border-slate-800">
                <div class="w-7 h-7 rounded-lg bg-purple-50 dark:bg-purple-950 text-purple-600 flex items-center justify-center font-bold text-xs">
                    &#127891;
                </div>
                <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-slate-900 dark:text-white">Age Limit &amp; Eligibility Criteria</h3>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs mb-4">
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Minimum Age</span>
                    <span class="text-sm font-extrabold text-slate-900 dark:text-white block mt-1">{min_age} Years</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Maximum Age</span>
                    <span class="text-sm font-extrabold text-slate-900 dark:text-white block mt-1">{max_age} Years</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Age Relaxation Rule</span>
                    <span class="text-xs font-bold text-slate-700 dark:text-slate-300 block mt-1">{age_rules}</span>
                </div>
            </div>

            <div class="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-200/80 dark:border-slate-700/80 text-xs text-slate-700 dark:text-slate-300 leading-relaxed">
                <strong>Educational Qualification:</strong> {qualification}
            </div>
        </div>

        <!-- Core Section: Kya Kaam Hoga -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-sm">
                    &#128188;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Role &amp; Work Profile (Kya Kaam Hoga)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Day-to-day duties &amp; operational responsibilities</p>
                </div>
            </div>

            <ul class="space-y-3 pt-1">
                {kaam_html}
            </ul>
        </section>

        <!-- Selection Process Section -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-blue-50 dark:bg-blue-950 text-blue-600 flex items-center justify-center font-bold text-sm">
                    &#9989;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Selection Process (Recruitment Stages)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Standard recruitment stages for final selection</p>
                </div>
            </div>

            <div class="space-y-2.5 pt-1">
                {selection_html}
            </div>
        </section>

        <!-- How To Apply Step-by-Step -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950 text-purple-600 flex items-center justify-center font-bold text-sm">
                    &#128221;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">How to Apply Online (Step-by-Step Instructions)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Follow these steps carefully to submit your official application</p>
                </div>
            </div>

            <ul class="space-y-3 pt-1">
                {apply_steps_html}
            </ul>
        </section>

        <!-- Direct Official Links Section -->
        <section id="important-links" class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="flex items-center gap-2.5">
                    <div class="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-sm">
                        &#128279;
                    </div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Direct Official Links &amp; Application Portal</h2>
                </div>
                <span class="text-[10px] font-bold text-emerald-600 bg-emerald-50 dark:bg-emerald-950 px-2 py-0.5 rounded-full">100% Verified Safe</span>
            </div>

            <div class="overflow-x-auto border border-slate-200 dark:border-slate-800 rounded-2xl">
                <table class="w-full text-left border-collapse text-xs">
                    <thead class="bg-slate-50 dark:bg-slate-800/80 border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Action Item</th>
                            <th class="py-3 px-4">Document / Source</th>
                            <th class="py-3 px-4 text-right">Direct Link</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100 dark:divide-slate-800 font-medium">
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Apply Official Online (Candidate Registration)
                            </td>
                            <td class="py-3 px-4 text-emerald-600 font-semibold">{company} Official Portal</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl inline-flex items-center gap-1 transition-colors shadow-xs">
                                    <span>Apply Online</span>
                                    <span>&rarr;</span>
                                </a>
                            </td>
                        </tr>
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Official Notification &amp; Job Handout (PDF)
                            </td>
                            <td class="py-3 px-4 text-emerald-600 font-semibold">&#10003; RozgarOne Verified PDF</td>
                            <td class="py-3 px-4 text-right">
                                <div class="inline-flex items-center gap-1.5 justify-end">
                                    <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 hover:bg-emerald-100 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-emerald-200 dark:border-emerald-800 shadow-xs" title="View PDF Online without downloading">
                                        <span>&#128065; View PDF</span>
                                    </a>
                                    <a href="../assets/docs/{pdf_file}" download="{pdf_file}" class="px-3 py-1 bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-slate-200 dark:border-slate-700 shadow-xs" title="Download PDF to device">
                                        <span>&#128229; Download</span>
                                    </a>
                                </div>
                            </td>
                        </tr>
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                {company} Official Careers Website
                            </td>
                            <td class="py-3 px-4 text-blue-600 font-semibold">Corporate Portal</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_website}" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 text-slate-800 dark:text-slate-200 font-bold rounded-xl inline-flex items-center gap-1 transition-colors">
                                    <span>Visit Site</span>
                                    <span>&rarr;</span>
                                </a>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Live In-Browser PDF Viewer (Read Online without Downloading) -->
            <details class="mt-5 rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden bg-slate-50 dark:bg-slate-800/40" open>
                <summary class="px-4 py-3.5 font-bold text-xs sm:text-sm text-slate-800 dark:text-slate-100 cursor-pointer flex items-center justify-between hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors select-none">
                    <span class="flex items-center gap-2">
                        <span>&#128196;</span>
                        <span>Live PDF Handout Viewer (Read Online without Downloading)</span>
                    </span>
                    <span class="text-[11px] text-emerald-600 dark:text-emerald-400 font-bold bg-emerald-100 dark:bg-emerald-950/80 px-2 py-0.5 rounded-md">Online Reader</span>
                </summary>
                <div class="p-2 sm:p-3 bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800">
                    <iframe src="../assets/docs/{pdf_file}#toolbar=0" class="w-full h-[550px] sm:h-[650px] rounded-xl border border-slate-200 dark:border-slate-700" title="{title} PDF Preview"></iframe>
                </div>
            </details>
        </section>

    </main>

    <!-- Footer -->
    <footer class="bg-slate-900 text-slate-400 text-xs py-8 border-t border-slate-800 mt-12">
        <div class="max-w-7xl mx-auto px-4 text-center space-y-3">
            <p class="font-bold text-white text-sm">RozgarOne &bull; India's Verified Employment &amp; Career Portal</p>
            <p class="max-w-xl mx-auto text-slate-400 text-[11px] leading-relaxed">
                RozgarOne connects candidates directly with verified company career portals. Always verify job postings on the official website before sharing any documents.
            </p>
            <div class="flex items-center justify-center gap-4 text-xs font-semibold pt-2 text-slate-300">
                <a href="../private-jobs.html" class="hover:text-emerald-400 transition-colors">Private Jobs</a>
                <span>&bull;</span>
                <a href="../index.html" class="hover:text-blue-400 transition-colors">Government Jobs</a>
                <span>&bull;</span>
                <a href="../privacy.html" class="hover:text-slate-200 transition-colors">Privacy Policy</a>
                <span>&bull;</span>
                <a href="../terms.html" class="hover:text-slate-200 transition-colors">Terms</a>
            </div>
            <p class="text-[10px] text-slate-500 pt-3">&copy; 2026 RozgarOne. All rights reserved.</p>
        </div>
    </footer>

</body>
</html>"""

def compile_pdf(job, chrome_path):
    pdf_name = job["slug"].replace(".html", ".pdf")
    pdf_path = os.path.join(r"D:\bharat-job\frontend\assets\docs", pdf_name)
    temp_html_path = os.path.join(r"D:\bharat-job\scripts", f"temp_{job['slug']}")

    resp_li = "".join([f"<li>{item}</li>" for item in job.get("kya_kaam_hoga", [])])
    sel_li = "".join([f"<li>{item}</li>" for item in job.get("selection_process", [])])
    app_li = "".join([f"<li>{item}</li>" for item in job.get("how_to_apply", [])])

    pdf_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{job['title']} — RozgarOne Verified Handout</title>
<style>
    @page {{ size: A4 portrait; margin: 12mm 15mm 12mm 15mm; }}
    body {{ font-family: Arial, Helvetica, sans-serif; color: #1e293b; margin: 0; padding: 0; font-size: 10.5pt; line-height: 1.45; }}
    .header-table {{ width: 100%; border-bottom: 2px solid #059669; padding-bottom: 8px; margin-bottom: 12px; }}
    .badge {{ background: #ecfdf5; color: #065f46; padding: 3px 8px; border-radius: 4px; font-size: 8.5pt; font-weight: bold; border: 1px solid #a7f3d0; display: inline-block; }}
    .title {{ font-size: 14pt; font-weight: bold; color: #0f172a; margin: 6px 0 3px 0; line-height: 1.3; }}
    .company {{ font-size: 10.5pt; font-weight: bold; color: #059669; }}
    .grid-table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
    .grid-table th, .grid-table td {{ border: 1px solid #cbd5e1; padding: 6px 10px; font-size: 9.5pt; }}
    .grid-table th {{ background: #f8fafc; color: #475569; text-align: left; width: 28%; font-weight: bold; }}
    .section-title {{ font-size: 11pt; font-weight: bold; color: #065f46; border-left: 4px solid #10b981; padding-left: 8px; margin: 12px 0 6px 0; }}
    ul, ol {{ margin: 4px 0 8px 18px; padding: 0; }}
    li {{ margin-bottom: 3px; font-size: 9.5pt; }}
    .disclaimer-box {{ background: #fef2f2; border: 1.5px dashed #ef4444; border-radius: 6px; padding: 10px 12px; font-size: 9pt; color: #991b1b; margin: 14px 0 8px 0; line-height: 1.45; }}
    .footer-bar {{ margin-top: 14px; border-top: 1px solid #e2e8f0; padding-top: 8px; font-size: 8pt; color: #64748b; text-align: center; }}
</style>
</head>
<body>
    <table style="width: 100%; background: #022c22; color: #ffffff; padding: 6px 12px; border-radius: 6px; margin-bottom: 12px;">
        <tr>
            <td style="font-size: 13pt; font-weight: 900; color: #ffffff;">
                ROZGAR<span style="color: #10b981;">ONE</span> &bull; <span style="font-size: 10pt; font-weight: normal; color: #6ee7b7;">VERIFIED CORPORATE DESK</span>
            </td>
            <td style="text-align: right; font-size: 8.5pt; color: #a7f3d0;">
                Document Ref: R1-{job['slug'][:8].upper()}-2026
            </td>
        </tr>
    </table>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">&#10003; 100% Verified Corporate Drive</span>
                <div class="title">{job['title']}</div>
                <div class="company">{job['company']} &bull; Vacancies: {job['vacancies']}</div>
            </td>
        </tr>
    </table>

    <table class="grid-table">
        <tr><th>Company / Organization</th><td><strong>{job['company']}</strong></td></tr>
        <tr><th>Post / Role Name</th><td>{job['short_title']}</td></tr>
        <tr><th>Total Openings</th><td><strong>{job['vacancies']}</strong></td></tr>
        <tr><th>Job Type / Mode</th><td>{job['job_type']}</td></tr>
        <tr><th>Work Location</th><td>{job['location']}</td></tr>
        <tr><th>Educational Qualification</th><td>{job['qualification']}</td></tr>
        <tr><th>Age Limit</th><td>{job['min_age']} to {job['max_age']} Years ({job['age_rules']})</td></tr>
        <tr><th>Monthly In-Hand Salary</th><td><strong>{job['in_hand']}</strong></td></tr>
        <tr><th>Annual CTC Range</th><td>{job['salary_range']}</td></tr>
        <tr><th>Application Fee</th><td><strong>{job['application_fee']}</strong></td></tr>
        <tr><th>Registration Dates</th><td>Starts: {job['start_date']} | Last Date: {job['last_date']}</td></tr>
    </table>

    <div class="section-title">Day-to-Day Responsibilities &amp; Work Description (Kya Kaam Hoga)</div>
    <ul>{resp_li}</ul>

    <div class="section-title">Selection Process &amp; Stages</div>
    <ol>{sel_li}</ol>

    <div class="section-title">How to Apply (Online Application Instructions)</div>
    <ol>{app_li}</ol>

    <div class="disclaimer-box">
        <strong>महत्वपूर्ण सूचना एवं आधिकारिक अस्वीकरण (Mandatory RozgarOne Disclaimer):</strong><br>
        यह सूचना पत्रक (Handout) RozgarOne टीम द्वारा अभ्यर्थियों की सुविधा एवं जागरूकता हेतु तैयार किया गया एक सूचना सारांश है। यह कोई आधिकारिक सरकारी गजट या कंपनी का मूल बॉन्ड नहीं है। सभी नियम, शर्तें, रिक्तियां एवं चयन प्रक्रिया {job['company']} के पूर्णतः आधिकारिक अधिकार क्षेत्र में आती हैं। उम्मीदवार आवेदन करने से पूर्व कंपनी की आधिकारिक वेबसाइट (<strong>{job['official_website']}</strong>) पर मूल विवरण अवश्य पढ़ें। RozgarOne किसी भी प्रकार का प्लेसमेंट शुल्क या आवेदन शुल्क नहीं लेता है।
    </div>

    <div class="footer-bar">
        RozgarOne Private &amp; MNC Desk &bull; Official Apply Link: {job['official_apply_url']}
    </div>
</body>
</html>"""

    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(pdf_html)

    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        temp_html_path
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    if os.path.exists(temp_html_path):
        try: os.remove(temp_html_path)
        except Exception: pass

    return os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000

if __name__ == "__main__":
    # 1. Generate HTML Posts & PDFs
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    private_posts_dir = r"D:\bharat-job\frontend\private-posts"
    posts_dir = r"D:\bharat-job\frontend\posts"
    docs_dir = r"D:\bharat-job\frontend\assets\docs"
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)
    os.makedirs(docs_dir, exist_ok=True)

    success_html = 0
    success_pdf = 0

    for job in gig_jobs:
        slug = job["slug"]
        html_content = build_post_html(job)
        
        with open(os.path.join(private_posts_dir, slug), "w", encoding="utf-8") as f:
            f.write(html_content)
        with open(os.path.join(posts_dir, slug), "w", encoding="utf-8") as f:
            f.write(html_content)
        success_html += 1

        ok_pdf = compile_pdf(job, chrome_path)
        if ok_pdf: success_pdf += 1
        print(f"[{success_html}/{len(gig_jobs)}] {slug} -> HTML: True | PDF: {ok_pdf}")

    print(f"\nCompleted: {success_html} HTML pages & {success_pdf} PDF Handouts generated!")

