import os
import subprocess

all_amazon_jobs = [
    {
        "slug": "amazon-customer-service-associate-wfh-2026.html",
        "title": "Amazon Customer Service Associate (Virtual Remote / Work From Home) 2026 Recruitment",
        "short_title": "Amazon Customer Service Associate (WFH)",
        "company": "Amazon Development Centre India Pvt Ltd",
        "vacancies": "2,500+ Posts",
        "salary_range": "Rs 2.80 - 4.50 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 22,000 - Rs 32,000 / month + Rs 1,250 Internet Allowance + Night Shift Allowance",
        "job_type": "Full-Time / Virtual Remote (100% Work From Home)",
        "location": "PAN India (Work from Home - Any City/Town/Village in India)",
        "qualification": "10+2 (Intermediate / 12th Pass) OR Any Bachelor's Degree (BA, B.Com, B.Sc, BBA, BCA, B.Tech)",
        "min_age": 18,
        "max_age": 35,
        "age_rules": "Candidate must be at least 18 years old on the date of application. Maximum age 35 years.",
        "application_fee": "Rs 0 (NIL) - Absolutely Free for All Candidates. Amazon never charges any application or processing fees.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Answering customer queries and resolving grievances via Inbound Calls, Live Chat, and Email regarding orders, package tracking, delivery delays, replacements, and refunds.",
            "Navigating internal Amazon customer relationship management (CRM) systems while actively communicating with buyers.",
            "De-escalating stressed customer situations with patience, empathy, professionalism, and first-contact resolution (FCR).",
            "Coordinating with fulfillment centers and delivery stations to expedite delayed packages and address logistics exceptions.",
            "Maintaining high adherence to privacy, data security, and confidentiality standards while handling customer account details from home."
        ],
        "selection_process": [
            "Online Application & Resume Submission on Amazon.jobs",
            "Virtual Job Tryout (Online Assessment - Versant English, Listening & Customer Problem Scenarios)",
            "System Compatibility & Broadband Speed Verification",
            "Virtual Video Technical & HR Interview",
            "Formal Offer Letter & Home Delivery of Amazon Work-Kit (Laptop, Monitor & Headset)"
        ],
        "how_to_apply": [
            "Visit the official Amazon Jobs recruitment portal link given below.",
            "Search for 'Customer Service Associate - Virtual Remote India' and click 'Apply Now'.",
            "Create or login to your Amazon.jobs account with your active email address.",
            "Fill in your personal, communication language preferences, and academic qualifications.",
            "Complete the 45-minute virtual job tryout assessment sent to your registered email ID.",
            "Upon clearing the assessment, attend the virtual interview and submit your documents for background check."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/jobs/VCS-IN/virtual-customer-service-associate-india",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "wfh entry"
    },
    {
        "slug": "amazon-fulfillment-center-operations-associate-2026.html",
        "title": "Amazon Fulfillment Center Warehouse Operations Associate 2026 Recruitment",
        "short_title": "Amazon Warehouse / FC Operations Associate",
        "company": "Amazon Transportation & Seller Services Pvt Ltd",
        "vacancies": "3,200+ Posts",
        "salary_range": "Rs 2.20 - 3.20 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 17,500 - Rs 24,000 / month + Overtime Pay + Free Bus Transportation + Subsidized Canteen",
        "job_type": "Full-Time / On-Site Operations",
        "location": "Delhi NCR, Bengaluru, Mumbai (Bhiwandi), Hyderabad, Kolkata, Chennai, Pune, Ahmedabad",
        "qualification": "10th Pass / 12th Pass / ITI Pass (Any Stream / Discipline)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years on the date of application. Valid Aadhaar card and PAN card required.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates. No fees are ever charged for warehouse recruitment.",
        "start_date": "01 November 2026",
        "last_date": "15 December 2026 (Winter Intake)",
        "kya_kaam_hoga": [
            "Receiving inbound inventory shipments from sellers and suppliers, scanning barcodes using RF handheld scanners, and checking goods quality.",
            "Stowing new products into fulfillment center storage aisles and bins following system inventory instructions.",
            "Picking ordered customer products swiftly from warehouse racks using digital pick lists and placing them into fulfillment totes.",
            "Packaging products securely into corrugated cartons with protective bubble wrap, taping securely, and pasting computerized shipping labels.",
            "Complying with warehouse safety regulations, ergonomics standards, and participating in 5S cleanliness routines."
        ],
        "selection_process": [
            "Online Registration on Amazon.jobs or Reporting at Designated Walk-in Hub",
            "Document Verification (10th/12th Marks Sheet, Aadhaar Card, Bank Account Details)",
            "Basic Reading, Numeracy & Physical Readiness Evaluation",
            "Medical Fitness Check & Police Verification",
            "Spot Offer Letter Issuance and On-Site Operational Training"
        ],
        "how_to_apply": [
            "Visit the official Amazon Operations careers portal via the link below.",
            "Select your preferred fulfillment center city (e.g. Delhi NCR, Bengaluru, Mumbai, Pune).",
            "Enter your mobile number, verify via OTP, and enter your educational background.",
            "Select your preferred shift schedule (Morning / Evening / Rotational) and schedule your document verification slot.",
            "Visit the designated Amazon Fulfillment Center with original documents to complete onboarding."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/fulfillment-operations-management",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "entry"
    },
    {
        "slug": "amazon-logistics-delivery-station-associate-2026.html",
        "title": "Amazon Logistics (AMZL) Delivery Station Sortation Associate 2026",
        "short_title": "Amazon Delivery Station Sortation Associate",
        "company": "Amazon Logistics India Pvt Ltd",
        "vacancies": "1,800+ Posts",
        "salary_range": "Rs 2.00 - 3.00 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 16,500 - Rs 23,000 / month + Station Attendance Bonus + Group Medical Coverage",
        "job_type": "Full-Time / On-Site Station Operations",
        "location": "PAN India (Hub & Delivery Centers across 50+ Cities in India)",
        "qualification": "10th Pass / 12th Pass (Any Stream)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Minimum age 18 years. Maximum age 32 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "15 December 2026 (Winter Intake)",
        "kya_kaam_hoga": [
            "Unloading linehaul trucks transporting sorted packages arriving from major fulfillment centers.",
            "Sorting parcels and shipments accurately according to local delivery postal pin-codes and delivery driver clusters.",
            "Scanning packages into delivery bags using smart mobile scanning devices to update real-time customer tracking.",
            "Staging loaded delivery bags for dispatch to Amazon Delivery Service Partners (DSP) and Amazon Flex associates.",
            "Managing customer return parcels and staging them for reverse linehaul transport."
        ],
        "selection_process": [
            "Online Application on Amazon.jobs",
            "Telephonic Screening & Initial Eligibility Verification",
            "Station Visit & Physical Shift Orientation",
            "Background Check & Biometric ID Verification",
            "Final Joining Letter & Warehouse Safety Gear Allocation"
        ],
        "how_to_apply": [
            "Open the official Amazon Logistics application link below.",
            "Choose 'Delivery Station Sortation Associate' and pick your nearest city.",
            "Enter your personal details, educational qualifications, and submit your resume.",
            "Receive your interview appointment details via SMS/Email and report to the local delivery station."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/operations-it-support",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "entry"
    },
    {
        "slug": "amazon-seller-support-operations-associate-2026.html",
        "title": "Amazon Seller Support Operations Associate (Merchant Services & SPS) 2026",
        "short_title": "Amazon Seller Support Operations Associate",
        "company": "Amazon Seller Services India Pvt Ltd",
        "vacancies": "950+ Posts",
        "salary_range": "Rs 3.40 - 5.00 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 26,000 - Rs 38,000 / month + Annual Performance Bonus + Health Insurance + Cab Reimbursement",
        "job_type": "Full-Time / Hybrid & Remote Options Available",
        "location": "Bengaluru, Hyderabad, Pune, Virtual PAN India",
        "qualification": "Any Bachelor's Degree (B.Com, BBA, B.Sc, BA, BCA, B.Tech)",
        "min_age": 18,
        "max_age": 32,
        "age_rules": "Candidate must be at least 18 years of age. Graduation must be from a recognized university.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Rolling Hiring / Ongoing Batches)",
        "kya_kaam_hoga": [
            "Providing high-tier technical and operational support to third-party merchant sellers on Amazon.in through Phone, Email, and Chat.",
            "Troubleshooting seller catalog errors, brand registry disputes, FBA shipment reconciliations, and payment disbursements.",
            "Educating small and medium businesses (SMBs) on Amazon selling best practices, advertising tools, and Buy Box optimization.",
            "Investigating order fulfillment defects, negative seller feedback, and policy violation appeals.",
            "Working closely with internal logistics and financial teams to ensure speedy resolution of merchant operational bottlenecks."
        ],
        "selection_process": [
            "Online Application Submission on Amazon.jobs",
            "Online Analytical Aptitude, Problem Solving & English Assessment",
            "Operations Case-Study & Scenarios Round",
            "Virtual Video Interview with Operations Managers",
            "Background Check & Offer Letter Release"
        ],
        "how_to_apply": [
            "Click the official Amazon SPS recruitment link below.",
            "Register your candidate profile on Amazon.jobs with your email address.",
            "Upload your graduation degree/provisional marksheet and updated resume.",
            "Appear for the online assessment within 48 hours of receiving the test link."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/customer-service",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "wfh entry"
    },
    {
        "slug": "amazon-aws-cloud-support-associate-2026.html",
        "title": "Amazon Web Services (AWS) Cloud Support Associate 2026 Recruitment",
        "short_title": "AWS Cloud Support Associate (Cloud & DevOps)",
        "company": "Amazon Web Services India Pvt Ltd",
        "vacancies": "600+ Posts",
        "salary_range": "Rs 6.50 - 10.50 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 48,000 - Rs 72,000 / month + AWS Certification Sponsorship + RSUs (Amazon Shares) + Relocation Allowance",
        "job_type": "Full-Time / Cloud Engineering & Support",
        "location": "Bengaluru, Hyderabad, Mumbai",
        "qualification": "B.Tech / B.E. / BCA / MCA / B.Sc (Computer Science / IT / Electronics) - Freshers & Up to 2 Years Experience",
        "min_age": 20,
        "max_age": 30,
        "age_rules": "Minimum age 20 years. 2024, 2025, 2026 graduating batches are eligible.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Acting as the technical advisor and primary engineer for global AWS enterprise customers managing mission-critical cloud infrastructure.",
            "Debugging complex customer issues across core AWS services: EC2, S3, RDS, IAM, VPC, CloudFront, Route53, and Lambda.",
            "Analyzing network packet traces (TCP/IP dumps), operating system kernel logs (Linux/Windows), and cloud API responses.",
            "Replicating enterprise customer cloud failure architectures in sandbox lab environments to provide tested workarounds and patches.",
            "Writing automation scripts in Python, Bash, or PowerShell to simplify system recovery and monitoring workflows."
        ],
        "selection_process": [
            "Online Application Submission on Amazon.jobs",
            "Online Technical Assessment (Linux internals, Networking, OS concepts & Coding MCQs)",
            "Technical Round 1: Deep Dive into OS Architecture & Networking Protocols (DNS, HTTP/S, SSL)",
            "Technical Round 2: Cloud Troubleshooting Scenarios & Amazon Leadership Principles",
            "HR & Compensation Discussion followed by Offer Letter"
        ],
        "how_to_apply": [
            "Visit the official AWS careers portal via the link below.",
            "Search for 'Cloud Support Associate - India'.",
            "Submit your profile along with your technical resume highlighting any AWS certifications or project portfolio.",
            "Take the online technical test link sent by the AWS recruiting team."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/teams/aws",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "it"
    },
    {
        "slug": "amazon-software-development-engineer-sde1-2026.html",
        "title": "Amazon Software Development Engineer (SDE-1) Campus & Off-Campus Drive 2026",
        "short_title": "Amazon SDE-1 (Software Development Engineer)",
        "company": "Amazon Development Centre India Pvt Ltd",
        "vacancies": "450+ Posts",
        "salary_range": "Rs 15.00 - 24.00 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 95,000 - Rs 1,35,000 / month + Restricted Stock Units (RSUs) + Joining Bonus + Comprehensive Medical Cover",
        "job_type": "Full-Time / Software Engineering",
        "location": "Bengaluru, Hyderabad, Chennai, Delhi NCR",
        "qualification": "B.Tech / B.E. / M.Tech / MCA in Computer Science, IT, Software Engineering or related discipline",
        "min_age": 20,
        "max_age": 29,
        "age_rules": "Minimum age 20 years. 2024, 2025, 2026 batches and early career software professionals eligible.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Rolling Hiring Across Product Engineering Teams)",
        "kya_kaam_hoga": [
            "Designing, developing, testing, and deploying distributed backend microservices that handle millions of requests per second.",
            "Writing clean, modular, maintainable, and high-performance production code in Java, C++, Python, or Go.",
            "Building robust asynchronous data pipelines using Amazon SQS, SNS, DynamoDB, Redis, and serverless AWS Lambda.",
            "Performing thorough peer code reviews, designing low-level object-oriented systems (LLD), and automating CI/CD pipelines.",
            "Triaging high-severity latency spikes and scaling bottlenecks using distributed tracing tools like AWS CloudWatch and X-Ray."
        ],
        "selection_process": [
            "Online Application on Amazon.jobs",
            "Online Coding Assessment on HackerRank (2 DSA problems + Work Style Survey)",
            "Technical Interview 1: Data Structures, Algorithms (Trees, Graphs, DP), and Complexity Analysis",
            "Technical Interview 2: Low-Level Object Oriented Design (LLD) & Problem Solving",
            "Technical & Leadership Interview 3 (Bar Raiser): System Design Scenarios & Amazon Leadership Principles",
            "Formal Employment Offer Letter"
        ],
        "how_to_apply": [
            "Open the official Amazon Engineering jobs portal link below.",
            "Filter by 'Software Development Engineer I - India'.",
            "Upload your resume highlighting your GitHub, LeetCode profile, and software projects.",
            "Submit application and take the online coding assessment on HackerRank upon receiving the test link."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/software-development",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "it"
    },
    {
        "slug": "amazon-alexa-data-associate-ml-operations-2026.html",
        "title": "Amazon Alexa Data Associate (Machine Learning & AI Operations) 2026",
        "short_title": "Amazon Alexa Data Associate (AI / ML Operations)",
        "company": "Amazon Data Services India Pvt Ltd",
        "vacancies": "800+ Posts",
        "salary_range": "Rs 3.00 - 4.40 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 23,000 - Rs 34,000 / month + Shift Allowance + Performance Bonus + Home Office Setup",
        "job_type": "Full-Time / Hybrid & Remote WFH Options",
        "location": "Chennai, Hyderabad, Virtual PAN India",
        "qualification": "Any Bachelor's Degree (BA, B.Com, B.Sc, BCA, B.Tech) with excellent command over English + 1 Indian Regional Language",
        "min_age": 18,
        "max_age": 30,
        "age_rules": "Minimum age 18 years. Maximum age 30 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "31 December 2026 (Rolling Hiring / Ongoing Batches)",
        "kya_kaam_hoga": [
            "Transcribing and annotating complex voice audio interactions between users and Alexa AI smart devices with high precision.",
            "Labeling intent, semantic slots, and entities to fine-tune automatic speech recognition (ASR) and large language models (LLM).",
            "Evaluating model output responses, identifying hallucination errors, and grading AI responses for factual accuracy and safety.",
            "Partnering with applied ML research scientists to identify regional linguistic variations and dialect patterns across Indian languages.",
            "Strictly upholding user data confidentiality and corporate AI safety compliance standards."
        ],
        "selection_process": [
            "Online Application on Amazon.jobs",
            "Audio Comprehension, Grammar & Regional Language Listening Test",
            "Analytical Aptitude Assessment",
            "Virtual Interview & Live Transcription Evaluation",
            "Formal Offer Letter & Dispatch of WFH Hardware"
        ],
        "how_to_apply": [
            "Click the official Amazon Alexa ML operations application link below.",
            "Specify your language capabilities (English + Hindi, Tamil, Telugu, Kannada, or Bengali).",
            "Complete your profile and upload your resume.",
            "Take the online listening and annotation assessment upon receiving test credentials."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/machine-learning-science",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "wfh it"
    },
    {
        "slug": "amazon-device-quality-testing-associate-2026.html",
        "title": "Amazon Quality Services Associate (QSA - Device & App Testing) 2026",
        "short_title": "Amazon Device & Mobile App QA Associate",
        "company": "Amazon Development Centre India Pvt Ltd",
        "vacancies": "520+ Posts",
        "salary_range": "Rs 3.20 - 4.60 Lakhs Per Annum (CTC)",
        "in_hand": "Rs 25,000 - Rs 36,000 / month + Overtime Pay + Health Insurance + Free Night Cab Transport",
        "job_type": "Full-Time / On-Site Lab Operations",
        "location": "Chennai, Bengaluru",
        "qualification": "BCA / B.Sc (Computer Science / IT) / B.Tech / Diploma / Any Graduate with software testing knowledge",
        "min_age": 18,
        "max_age": 30,
        "age_rules": "Minimum age 18 years. Maximum age 30 years.",
        "application_fee": "Rs 0 (NIL) - Free for All Candidates.",
        "start_date": "01 November 2026",
        "last_date": "30 November 2026 (Active November Batch)",
        "kya_kaam_hoga": [
            "Executing manual, semi-automated, and exploratory test cases on Amazon devices (Echo, Fire TV, Kindle, Blink) and companion mobile apps.",
            "Identifying user interface bugs, audio-video latency glitches, functional errors, and Bluetooth / Wi-Fi pairing issues.",
            "Logging detailed bug reports in Jira/Bugzilla with reproducible steps, screenshots, adb device logs, and system crash dumps.",
            "Executing sanity, smoke, and regression test suites before major software over-the-air (OTA) firmware releases.",
            "Evaluating battery performance, device thermal behavior, and multi-device interoperability inside lab test benches."
        ],
        "selection_process": [
            "Online Application on Amazon.jobs",
            "Written Aptitude & Software Testing Fundamentals Assessment",
            "Practical Hands-on Bug Finding Assignment",
            "Technical Interview on QA Methodologies (Black box, Boundary value, Smoke vs Regression)",
            "HR Discussion & Offer Issuance"
        ],
        "how_to_apply": [
            "Open the official Amazon Quality Services hiring link below.",
            "Select 'Quality Services Associate' and choose your preferred city (Chennai or Bengaluru).",
            "Fill in your academic details and upload your resume.",
            "Take the online assessment on testing scenarios and bug logging."
        ],
        "official_apply_url": "https://www.amazon.jobs/en/job_categories/quality-assurance-testing",
        "official_website": "https://www.amazon.jobs/",
        "logo_file": "logo-amazon.svg",
        "category_tags": "it"
    }
]

def create_corporate_post_page(job):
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

if __name__ == '__main__':
    from rebuild_all_private_post_pages import render_gov_identical_page
    private_posts_dir = r"D:\bharat-job\frontend\private-posts"
    posts_dir = r"D:\bharat-job\frontend\posts"
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)

    for job in all_amazon_jobs:
        html_content = render_gov_identical_page(job)
        
        # Save in frontend/private-posts
        path1 = os.path.join(private_posts_dir, job["slug"])
        with open(path1, "w", encoding="utf-8") as f:
            f.write(html_content)

        # Save mirror in frontend/posts
        path2 = os.path.join(posts_dir, job["slug"])
        with open(path2, "w", encoding="utf-8") as f:
            f.write(html_content)

    print(f"Generated {len(all_amazon_jobs)} Amazon India post pages with Government-Identical UI!")
