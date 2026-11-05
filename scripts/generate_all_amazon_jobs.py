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
        "start_date": "01 January 2026",
        "last_date": "30 June 2026 (Rolling Hiring / Ongoing Multiple Batches)",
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
        "start_date": "05 January 2026",
        "last_date": "31 July 2026 (Rolling Hiring & Scheduled Walk-in Drives)",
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
        "start_date": "10 January 2026",
        "last_date": "31 August 2026",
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
        "start_date": "05 January 2026",
        "last_date": "30 September 2026",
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
        "start_date": "01 January 2026",
        "last_date": "31 October 2026",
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
        "start_date": "01 January 2026",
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
        "start_date": "05 January 2026",
        "last_date": "30 September 2026",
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
        "start_date": "12 January 2026",
        "last_date": "31 October 2026",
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
    application_fee = job["application_fee"]
    start_date = job["start_date"]
    last_date = job["last_date"]
    kya_kaam_hoga = job["kya_kaam_hoga"]
    selection_process = job["selection_process"]
    how_to_apply = job["how_to_apply"]
    official_apply_url = job["official_apply_url"]
    official_website = job["official_website"]
    logo_file = job.get("logo_file", "logo-amazon.svg")
    pdf_file = job["slug"].replace(".html", ".pdf")

    kaam_html = "".join([f'<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed"><span class="text-emerald-600 font-bold text-base">&bull;</span><span>{k}</span></li>' for k in kya_kaam_hoga])
    
    selection_html = "".join([f'<div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80"><span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-xs shrink-0">{i+1}</span><span class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-200">{step}</span></div>' for i, step in enumerate(selection_process)])
    
    apply_steps_html = "".join([f'<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-300 leading-relaxed"><span class="w-5 h-5 rounded-md bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">{i+1}</span><span>{step}</span></li>' for i, step in enumerate(how_to_apply)])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - RozgarOne</title>
    <meta name="description" content="{short_title} recruitment at {company}. Check eligibility, salary ({salary_range}), age limit ({min_age}-{max_age} yrs), selection process and direct official apply online link.">
    <meta name="keywords" content="{company} careers, {short_title}, Amazon India jobs, Amazon WFH jobs, private jobs, online form 2026">
    <link rel="canonical" href="https://rozgarone.online/private-posts/{slug}">
    <link rel="icon" type="image/x-icon" href="../assets/favicon.ico">
    <link rel="stylesheet" href="../assets/tailwind.min.css">
    <style>
        .gradient-brand {{
            background: linear-gradient(135deg, #022c22 0%, #064e3b 50%, #0f172a 100%);
            color: #ffffff;
        }}
    </style>
</head>
<body class="bg-slate-50 dark:bg-slate-950 text-slate-900 dark:text-slate-100 font-sans antialiased min-h-screen flex flex-col">

    <!-- Top Corporate Header -->
    <header class="bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800 sticky top-0 z-50 shadow-2xs">
        <div class="max-w-5xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="../private-jobs.html" class="flex items-center gap-2">
                    <img src="../assets/logo-main.png" alt="RozgarOne" class="h-9 w-auto object-contain">
                    <span class="text-xs font-black tracking-wider uppercase px-2 py-0.5 rounded-md bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 border border-emerald-300 dark:border-emerald-800">Private Desk</span>
                </a>
            </div>
            <div class="flex items-center gap-2 sm:gap-3">
                <a href="../private-jobs.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors">
                    &larr; All Private Jobs
                </a>
                <a href="../index.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-100 hover:bg-slate-200 transition-colors">
                    Govt Portal
                </a>
            </div>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="flex-1 max-w-4xl mx-auto w-full px-4 sm:px-6 py-6 sm:py-8">

        <!-- Job Header Banner Card -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl sm:rounded-3xl p-5 sm:p-7 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-100 dark:border-slate-800 pb-5">
                <div class="flex items-center gap-4">
                    <img src="../assets/{logo_file}" alt="{company}" class="w-14 h-14 sm:w-16 sm:h-16 rounded-2xl p-1.5 bg-white border border-slate-200 dark:border-slate-700 object-contain shadow-xs">
                    <div>
                        <div class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 text-[11px] font-bold border border-emerald-200 dark:border-emerald-800 mb-1">
                            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                            Verified Official MNC Drive
                        </div>
                        <h1 class="text-lg sm:text-2xl font-black text-slate-900 dark:text-white leading-tight">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm font-semibold text-emerald-600 dark:text-emerald-400 mt-1">
                            {company} &bull; Total Vacancies: {vacancies}
                        </p>
                    </div>
                </div>
            </div>

            <!-- Key Metric Snapshot Pills -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 sm:gap-3 mt-5">
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Job Type</span>
                    <span class="text-xs sm:text-sm font-black text-slate-900 dark:text-white block mt-0.5">{job_type}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Salary / CTC</span>
                    <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400 block mt-0.5">{salary_range}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Location</span>
                    <span class="text-xs sm:text-sm font-black text-slate-900 dark:text-white block mt-0.5">{location}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Application Fee</span>
                    <span class="text-xs sm:text-sm font-black text-emerald-600 block mt-0.5">Rs 0 (Free)</span>
                </div>
            </div>
        </div>

        <!-- Section 1: Detailed Overview Table -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mb-4 flex items-center gap-2">
                <span class="w-1.5 h-5 bg-emerald-600 rounded-full"></span>
                Recruitment Details &amp; Eligibility
            </h2>

            <div class="overflow-x-auto">
                <table class="w-full text-xs sm:text-sm text-left border-collapse">
                    <tbody>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30 w-1/3">Company / Employer</th>
                            <td class="py-2.5 px-3 font-bold text-slate-900 dark:text-white">{company}</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Post / Role Name</th>
                            <td class="py-2.5 px-3 font-semibold text-slate-800 dark:text-slate-200">{short_title}</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Total Openings</th>
                            <td class="py-2.5 px-3 font-black text-emerald-600">{vacancies}</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Educational Qualification</th>
                            <td class="py-2.5 px-3 font-semibold text-slate-800 dark:text-slate-200">{qualification}</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Age Limit</th>
                            <td class="py-2.5 px-3 font-semibold text-slate-800 dark:text-slate-200">{min_age} to {max_age} Years ({age_rules})</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">In-Hand Monthly Pay</th>
                            <td class="py-2.5 px-3 font-bold text-emerald-600 dark:text-emerald-400">{in_hand}</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Application Mode</th>
                            <td class="py-2.5 px-3 font-semibold text-slate-800 dark:text-slate-200">Online Mode via Official Amazon Jobs Portal</td>
                        </tr>
                        <tr class="border-b border-slate-100 dark:border-slate-800">
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Application Fee</th>
                            <td class="py-2.5 px-3 font-bold text-emerald-600">{application_fee}</td>
                        </tr>
                        <tr>
                            <th class="py-2.5 px-3 font-bold text-slate-500 dark:text-slate-400 bg-slate-50/50 dark:bg-slate-800/30">Application Dates</th>
                            <td class="py-2.5 px-3 font-semibold text-slate-800 dark:text-slate-200">Starts: {start_date} | Last Date: {last_date}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Section 2: Kya Kaam Hoga (Day-to-day Job Role) -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mb-3 flex items-center gap-2">
                <span class="w-1.5 h-5 bg-emerald-600 rounded-full"></span>
                Job Description &amp; Kya Kaam Hoga (Role Responsibilities)
            </h2>
            <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-400 mb-4 font-medium">
                Here are the day-to-day work responsibilities you will be handling in this position at {company}:
            </p>
            <ul class="space-y-3">
                {kaam_html}
            </ul>
        </div>

        <!-- Section 3: Selection Process -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mb-3 flex items-center gap-2">
                <span class="w-1.5 h-5 bg-emerald-600 rounded-full"></span>
                Selection Process (Recruitment Stages)
            </h2>
            <div class="space-y-2.5">
                {selection_html}
            </div>
        </div>

        <!-- Section 4: How To Apply Step-by-Step -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mb-3 flex items-center gap-2">
                <span class="w-1.5 h-5 bg-emerald-600 rounded-full"></span>
                How to Apply (Online Application Steps)
            </h2>
            <ul class="space-y-3">
                {apply_steps_html}
            </ul>
        </div>

        <!-- Section 5: Official Action Links & Download PDF Handout -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 shadow-xs border border-slate-200 dark:border-slate-800 mb-6">
            <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mb-4 flex items-center gap-2">
                <span class="w-1.5 h-5 bg-emerald-600 rounded-full"></span>
                Important Official Links &amp; Handout
            </h2>

            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" class="flex items-center justify-between p-3.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold transition-all shadow-sm group">
                    <div>
                        <span class="text-[10px] text-emerald-100 block font-semibold">Official Careers</span>
                        <span class="text-xs sm:text-sm">Apply Online &rarr;</span>
                    </div>
                    <svg class="w-4 h-4 group-hover:translate-x-1 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                </a>

                <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="flex items-center justify-between p-3.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold transition-all shadow-sm group">
                    <div>
                        <span class="text-[10px] text-blue-100 block font-semibold">&#128065; Read Online</span>
                        <span class="text-xs sm:text-sm">View PDF (No Download)</span>
                    </div>
                    <svg class="w-4 h-4 group-hover:scale-110 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                </a>

                <a href="../assets/docs/{pdf_file}" download="{pdf_file}" class="flex items-center justify-between p-3.5 rounded-xl bg-slate-900 dark:bg-slate-800 hover:bg-slate-800 dark:hover:bg-slate-700 text-white font-bold transition-all shadow-sm group border border-slate-700">
                    <div>
                        <span class="text-[10px] text-emerald-400 block font-semibold">&#10003; Offline Copy</span>
                        <span class="text-xs sm:text-sm">Download PDF &darr;</span>
                    </div>
                    <svg class="w-4 h-4 group-hover:translate-y-0.5 transition-transform shrink-0 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
                </a>
            </div>

            <!-- Live In-Browser PDF Viewer (Read Online without Downloading) -->
            <details class="mt-4 rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden bg-slate-50 dark:bg-slate-800/40" open>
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

            <div class="mt-4 p-3.5 rounded-xl bg-amber-50 dark:bg-amber-950/40 border border-amber-200 dark:border-amber-900/60 text-xs text-amber-900 dark:text-amber-200">
                <span class="font-bold block mb-1">Official Company Portal:</span>
                For corporate announcements and global opportunities, visit <a href="{official_website}" target="_blank" rel="noopener" class="underline font-bold text-amber-950 dark:text-amber-100">{official_website}</a>. RozgarOne does not charge any placement fee. Never pay money to any middleman or third party.
            </div>
        </div>

    </main>

    <!-- Footer -->
    <footer class="bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800 py-6 text-center text-xs text-slate-500">
        <p>&copy; 2026 RozgarOne Private &amp; MNC Desk. All verified company recruitment postings are sourced directly from verified corporate portals.</p>
    </footer>

</body>
</html>"""
    return html

# Generate files
private_posts_dir = r"D:\bharat-job\frontend\private-posts"
posts_dir = r"D:\bharat-job\frontend\posts"
os.makedirs(private_posts_dir, exist_ok=True)
os.makedirs(posts_dir, exist_ok=True)

for job in all_amazon_jobs:
    html_content = create_corporate_post_page(job)
    
    # Save in frontend/private-posts
    path1 = os.path.join(private_posts_dir, job["slug"])
    with open(path1, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Save mirror in frontend/posts
    path2 = os.path.join(posts_dir, job["slug"])
    with open(path2, "w", encoding="utf-8") as f:
        f.write(html_content)

print(f"Generated {len(all_amazon_jobs)} Amazon India post pages in private-posts/ and posts/!")
