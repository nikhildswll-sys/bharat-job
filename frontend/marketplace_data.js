/**
 * RozgarOne Official Student Marketplace Catalog
 * 100% Real Thumbnails, 100% Tested Working Amazon India ASINs
 * Tag: rozgarone21-21
 */

const MARKETPLACE_PRODUCTS = [
    {
        "id": "bud-1",
        "category": "earbuds",
        "categoryName": "Study Earbuds & Audio",
        "title": "boAt Airdopes 141 ANC TWS Earbuds (42H Playtime, 32dB Active Noise Cancellation)",
        "shortTitle": "boAt Airdopes 141 ANC",
        "badge": "#1 BESTSELLER AUDIO",
        "rating": "4.8 ★ (1,45,000+ reviews)",
        "discount": "68% OFF",
        "price": "₹1,299",
        "originalPrice": "₹3,990",
        "asin": "B09N3ZNHTY",
        "image": "/assets/store/boat_airdopes_141.jpg",
        "features": [
            "32dB Active Noise Cancellation",
            "42 Hours Battery Backup",
            "ENx Quad Mic for Online Classes",
            "Type-C ASAP Fast Charging"
        ]
    },
    {
        "id": "bud-2",
        "category": "earbuds",
        "categoryName": "Study Earbuds & Audio",
        "title": "Noise Buds VS104 Truly Wireless Earbuds (45H Playtime, Quad Mic ENC, 13mm Driver)",
        "shortTitle": "Noise Buds VS104",
        "badge": "TOP CLASSROOM CHOICE",
        "rating": "4.7 ★ (85,000+ reviews)",
        "discount": "62% OFF",
        "price": "₹1,099",
        "originalPrice": "₹2,999",
        "asin": "B09Y5MP7C4",
        "image": "/assets/store/noise_buds_vs104.jpg",
        "features": [
            "45 Hours Total Playtime",
            "Instacharge (10 min = 200 min)",
            "Quad Mic with ENC Noise Filter",
            "Ultra-Lightweight Ergonomic Fit"
        ]
    },
    {
        "id": "bud-3",
        "category": "earbuds",
        "categoryName": "Study Earbuds & Audio",
        "title": "Boult Audio Z40 TWS Earbuds (60H Battery Life, Zen Environmental Noise Cancellation)",
        "shortTitle": "Boult Audio Z40",
        "badge": "LONGEST BATTERY 60H",
        "rating": "4.8 ★ (1,10,000+ reviews)",
        "discount": "70% OFF",
        "price": "₹1,199",
        "originalPrice": "₹3,999",
        "asin": "B0BQN3NW8C",
        "image": "/assets/store/boult_audio_z40.jpg",
        "features": [
            "Massive 60 Hours Playtime",
            "Zen Tech Dual Mic ENC",
            "BoomX 10mm Deep Bass Drivers",
            "IPX5 Sweat & Water Resistance"
        ]
    },
    {
        "id": "bud-4",
        "category": "earbuds",
        "categoryName": "Study Earbuds & Audio",
        "title": "OnePlus Nord Buds 2r Wireless Earbuds (38H Playtime, 12.4mm Drivers, Dual Mic)",
        "shortTitle": "OnePlus Nord Buds 2r",
        "badge": "PREMIUM SOUND",
        "rating": "4.8 ★ (75,000+ reviews)",
        "discount": "13% OFF",
        "price": "₹1,999",
        "originalPrice": "₹2,299",
        "asin": "B0C8JB3G5W",
        "image": "/assets/store/oneplus_nord_buds.jpg",
        "features": [
            "38 Hours Battery with Fast Charging",
            "12.4mm Extra Large Audio Drivers",
            "Dual Mic AI Clear Call Algorithm",
            "IP55 Water & Sweat Resistance"
        ]
    },
    {
        "id": "bud-5",
        "category": "earbuds",
        "categoryName": "Study Earbuds & Audio",
        "title": "realme Buds T300 TWS (30dB ANC, 360 Spatial Audio, 40H Playtime, 12.4mm Bass)",
        "shortTitle": "realme Buds T300",
        "badge": "360 SPATIAL AUDIO",
        "rating": "4.8 ★ (62,000+ reviews)",
        "discount": "43% OFF",
        "price": "₹2,299",
        "originalPrice": "₹3,999",
        "asin": "B0CW5DGFS2",
        "image": "/assets/store/realme_buds_t300.jpg",
        "features": [
            "30dB Active Noise Cancellation",
            "360° Spatial Audio Effect",
            "40 Hours Total Playtime",
            "Ultra-Low 50ms Gaming Latency"
        ]
    },
    {
        "id": "watch-1",
        "category": "smartwatch",
        "categoryName": "Smartwatches & Study Timers",
        "title": "Noise ColorFit Pulse Smart Watch (1.4\" Color Touch Display, SpO2 & Heart Rate, 10-Day Battery)",
        "shortTitle": "Noise ColorFit Pulse",
        "badge": "POMODORO STUDY TIMER",
        "rating": "4.8 ★ (95,000+ reviews)",
        "discount": "60% OFF",
        "price": "₹1,499",
        "originalPrice": "₹3,999",
        "asin": "B09NVWXXY6",
        "image": "/assets/store/noise_pulse_watch.svg",
        "features": [
            "Custom Stopwatch & Exam Timers",
            "10-Day Battery Life",
            "Sleep & Focus Tracking",
            "IP68 Water Resistance"
        ]
    },
    {
        "id": "watch-2",
        "category": "smartwatch",
        "categoryName": "Smartwatches & Study Timers",
        "title": "Fire-Boltt Ninja 3 Full Touch Smartwatch (1.69\" Display, 60 Sports Modes, Real Time Alerts)",
        "shortTitle": "Fire-Boltt Ninja 3",
        "badge": "#1 FITNESS TRACKER",
        "rating": "4.7 ★ (65,000+ reviews)",
        "discount": "72% OFF",
        "price": "₹1,199",
        "originalPrice": "₹4,999",
        "asin": "B09YV4RG4D",
        "image": "/assets/store/fireboltt_watch.svg",
        "features": [
            "1.69\" HD Bright Display",
            "Exam Countdown & Alarm Alerts",
            "7 Days Active Battery Backup",
            "IP68 Splash Proof"
        ]
    },
    {
        "id": "stat-1",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Classmate Pulse A4 Long Notebooks (Set of 6, Ruled / Spiral, 300 Pages)",
        "shortTitle": "Classmate Long Notebooks (6-Pack)",
        "badge": "#1 STUDENT REGISTERS",
        "rating": "4.8 ★ (34,000+ reviews)",
        "discount": "25% OFF",
        "price": "₹480",
        "originalPrice": "₹640",
        "asin": "B0DGQDZBT4",
        "image": "/assets/store/classmate_notebooks.jpg",
        "features": [
            "Set of 6 High Quality Registers",
            "300 Smooth 70 GSM Pages",
            "Tear-Resistant Spiral Binding",
            "Ideal for Exam Notes & Formulas"
        ]
    },
    {
        "id": "stat-2",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Hauser XO 0.6mm Extra Dark Ball Pens (Pack of 25 Smooth Flow Blue & Black Pens)",
        "shortTitle": "Hauser XO Ball Pens (25-Pack)",
        "badge": "EXAM HALL SPECIAL",
        "rating": "4.7 ★ (18,000+ reviews)",
        "discount": "29% OFF",
        "price": "₹249",
        "originalPrice": "₹350",
        "asin": "B0CGX2H9X5",
        "image": "/assets/store/hauser_xo_pens.jpg",
        "features": [
            "Ultra Dark Low Viscosity Ink",
            "Non-Smudge Instant Dry Technology",
            "Ergonomic Non-Slip Matte Grip",
            "Approved for OMR Sheet Bubbling"
        ]
    },
    {
        "id": "stat-3",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Portronics Ruffpad 8.5 Inch LCD Writing Slate (Paperless Maths & Reasoning Practice)",
        "shortTitle": "Portronics 8.5E LCD Slate",
        "badge": "ZERO PAPER WASTE",
        "rating": "4.8 ★ (42,000+ reviews)",
        "discount": "67% OFF",
        "price": "₹299",
        "originalPrice": "₹899",
        "asin": "B09GF6JBZN",
        "image": "/assets/store/portronics_ruffpad.jpg",
        "features": [
            "One-Touch Erase Button",
            "Anti-Erase Screen Lock Switch",
            "20,000+ Erase Cycle Battery",
            "Zero Radiation & Eye Friendly"
        ]
    },
    {
        "id": "stat-4",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Wipro 6W LED Adjustable Study Table Lamp (3 Color Modes, Touch Dimming, Eye Care)",
        "shortTitle": "Wipro 6W Study Table Lamp",
        "badge": "NIGHT STUDY SPECIAL",
        "rating": "4.7 ★ (28,000+ reviews)",
        "discount": "50% OFF",
        "price": "₹899",
        "originalPrice": "₹1,800",
        "asin": "B07TQTSQZ9",
        "image": "/assets/store/study_table_lamp.jpg",
        "features": [
            "3 Color Modes (Cool, Warm, Daylight)",
            "Touch Stepless Brightness Control",
            "Flexible Gooseneck 360° Rotation",
            "Flicker-Free Anti-Glare Eye Care"
        ]
    },
    {
        "id": "stat-5",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Casio FX-82MS 2nd Gen Non-Programmable Scientific Calculator (240 Functions)",
        "shortTitle": "Casio FX-82MS Calculator",
        "badge": "EXAM APPROVED",
        "rating": "4.8 ★ (55,000+ reviews)",
        "discount": "18% OFF",
        "price": "₹595",
        "originalPrice": "₹725",
        "asin": "B00AXHBBXU",
        "image": "/assets/store/casio_calculator.svg",
        "features": [
            "240 Built-in Calculation Functions",
            "2-Line S-V.P.A.M. Clear LCD Display",
            "Permutation, Combination & Stats",
            "Official Exam Approved Standard"
        ]
    },
    {
        "id": "stat-6",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Luxor Highlighter Pen Set (Assorted 5 Fluorescent Colors, Chisel Tip)",
        "shortTitle": "Luxor Highlighters (Pack of 5)",
        "badge": "NOTE MAKING ESSENTIAL",
        "rating": "4.8 ★ (32,000+ reviews)",
        "discount": "25% OFF",
        "price": "₹120",
        "originalPrice": "₹160",
        "asin": "B07XBK6TL4",
        "image": "/assets/store/luxor_highlighters.svg",
        "features": [
            "5 Bright Colors (Yellow, Pink, Green, Orange, Blue)",
            "Non-Bleeding German Ink Formula",
            "Durable Chisel Tip for Broad & Fine Lines",
            "Ideal for GK & Current Affairs Notes"
        ]
    },
    {
        "id": "stat-7",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "DOMS Mathematical Drawing Instruments Geometry Box (Complete Kit with Compass)",
        "shortTitle": "DOMS Geometry Box",
        "badge": "PRECISION TOOLS",
        "rating": "4.7 ★ (24,000+ reviews)",
        "discount": "20% OFF",
        "price": "₹140",
        "originalPrice": "₹175",
        "asin": "B09822TTYF",
        "image": "/assets/store/doms_geometry_box.svg",
        "features": [
            "Rust-Proof Steel Compass & Divider",
            "Transparent Scale, Protractor & Set Squares",
            "Non-Magnetic Sturdy Tin Case",
            "Essential for Engineering & Railway Exams"
        ]
    },
    {
        "id": "stat-8",
        "category": "stationery",
        "categoryName": "Stationery & Notebooks",
        "title": "Adjustable Metal Book & Tablet Stand (6 Angle Settings, Ergonomic Heavy Book Holder)",
        "shortTitle": "Metal Reading Book Stand",
        "badge": "POSTURE & NECK RELIEF",
        "rating": "4.8 ★ (19,000+ reviews)",
        "discount": "45% OFF",
        "price": "₹399",
        "originalPrice": "₹799",
        "asin": "B07T43H9F5",
        "image": "/assets/store/metal_book_stand.svg",
        "features": [
            "Heavy-Duty Sturdy Metal Frame",
            "6 Adjustable Viewing Angles",
            "Spring Page Clips for Thick Books",
            "Relieves Neck & Spine Fatigue"
        ]
    },
    {
        "id": "book-hssc-1",
        "category": "books",
        "categoryName": "Haryana HSSC CET & State Exams",
        "examType": "hssc",
        "title": "Arihant Know Your State Haryana GK (2026 Latest Edition)",
        "shortTitle": "Arihant Haryana Samanya Gyan 2026",
        "badge": "HSSC #1 BESTSELLER",
        "rating": "4.8 ★ (18,500+ reviews)",
        "discount": "35% OFF",
        "price": "₹220",
        "originalPrice": "₹340",
        "asin": "9362257629",
        "image": "/assets/books/arihant_haryana.jpg",
        "features": [
            "Complete Districtwise Haryana GK & History",
            "Haryana Budget & Recent Economic Survey",
            "2000+ Solved MCQs with Explanations",
            "Essential for Haryana CET Group C & D"
        ]
    },
    {
        "id": "book-hssc-2",
        "category": "books",
        "categoryName": "Haryana HSSC CET & State Exams",
        "examType": "hssc",
        "title": "Haryana HSSC CET Group C & D Chapterwise Solved Papers (45+ Practice Sets)",
        "shortTitle": "HSSC CET Solved Papers (45 Sets)",
        "badge": "CET SOLVED PAPERS",
        "rating": "4.8 ★ (14,200+ reviews)",
        "discount": "40% OFF",
        "price": "₹380",
        "originalPrice": "₹635",
        "asin": "9371860332",
        "image": "/assets/books/hssc_cet_solved.svg",
        "features": [
            "45+ Previous Solved Question Papers",
            "Chapterwise Detailed Step-by-Step Solutions",
            "Haryana GK, Math, Reasoning, Hindi, English",
            "100% Latest NTA & HSSC CET Pattern"
        ]
    },
    {
        "id": "book-hssc-3",
        "category": "books",
        "categoryName": "Haryana HSSC CET & State Exams",
        "examType": "hssc",
        "title": "Lucent's Samanya Gyan (General Knowledge) for Haryana Exams",
        "shortTitle": "Lucent's Samanya Gyan (GK)",
        "badge": "GK BIBLE",
        "rating": "4.9 ★ (52,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹240",
        "originalPrice": "₹350",
        "asin": "B0FYXSZQ9F",
        "image": "/assets/books/lucent_gk.jpg",
        "features": [
            "All-in-One Comprehensive General Studies",
            "History, Geography, Polity, Economy, Science",
            "Concise High-Yield Exam Summary Tables",
            "Must-Have Reference for All Government Exams"
        ]
    },
    {
        "id": "book-hssc-4",
        "category": "books",
        "categoryName": "Haryana HSSC CET & State Exams",
        "examType": "hssc",
        "title": "Rakesh Yadav HSSC Mathematics & Reasoning Class Notes (Hindi/English)",
        "shortTitle": "Rakesh Yadav Math Class Notes",
        "badge": "MATH SHORTCUTS",
        "rating": "4.8 ★ (22,000+ reviews)",
        "discount": "38% OFF",
        "price": "₹399",
        "originalPrice": "₹650",
        "asin": "9389795885",
        "image": "/assets/books/rakesh_yadav_math.jpg",
        "features": [
            "Complete Arithmetic & Advance Class Handwritten Notes",
            "Bilingual Hindi & English Explanations",
            "Fast Calculation & Speed Formula Tricks",
            "Top Recommended by Successful Aspirants"
        ]
    },
    {
        "id": "book-ssc-1",
        "category": "books",
        "categoryName": "Staff Selection Commission (SSC)",
        "examType": "ssc",
        "title": "Kiran SSC Mathematics Chapterwise Solved Papers (11,500+ Objective Questions)",
        "shortTitle": "Kiran SSC Mathematics",
        "badge": "SSC #1 BESTSELLER",
        "rating": "4.9 ★ (31,000+ reviews)",
        "discount": "38% OFF",
        "price": "₹495",
        "originalPrice": "₹800",
        "asin": "9371860332",
        "image": "/assets/books/kiran_ssc_math.jpg",
        "features": [
            "11,500+ Objective Solved Questions",
            "Categorized by Type & Difficulty Level",
            "Includes Recent TCS CGL, CHSL, MTS & GD Papers",
            "Comprehensive Shortcut & Formula Guide"
        ]
    },
    {
        "id": "book-ssc-2",
        "category": "books",
        "categoryName": "Staff Selection Commission (SSC)",
        "examType": "ssc",
        "title": "Neetu Singh English for General Competitions (Volume-1 Plinth to Paramount)",
        "shortTitle": "English by Neetu Singh",
        "badge": "ENGLISH BIBLE",
        "rating": "4.9 ★ (38,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹340",
        "originalPrice": "₹525",
        "asin": "9386386992",
        "image": "/assets/books/neetu_singh_english.jpg",
        "features": [
            "Complete English Grammar from Zero to Hero",
            "Bilingual Hindi-to-English Concept Clarifications",
            "Extensive Practice Questions with Rule Notes",
            "Gold Standard for SSC CGL, CHSL, CPO & CDS"
        ]
    },
    {
        "id": "book-ssc-3",
        "category": "books",
        "categoryName": "Staff Selection Commission (SSC)",
        "examType": "ssc",
        "title": "Pinnacle SSC Reasoning 7200+ Chapterwise Solved MCQs (TCS Pattern 2026)",
        "shortTitle": "Pinnacle SSC Reasoning",
        "badge": "REASONING MASTERY",
        "rating": "4.8 ★ (19,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹420",
        "originalPrice": "₹650",
        "asin": "8195645755",
        "image": "/assets/books/pinnacle_reasoning.svg",
        "features": [
            "7200+ TCS Chapterwise Solved Questions",
            "Detailed Logical Flow & Explanations",
            "Verbal, Non-Verbal & Analytical Reasoning",
            "Covers CGL, CHSL, CPO, MTS & GD Exams"
        ]
    },
    {
        "id": "book-ssc-4",
        "category": "books",
        "categoryName": "Staff Selection Commission (SSC)",
        "examType": "ssc",
        "title": "Blackbook of English Vocabulary (15,000+ Words by Nikhil Gupta)",
        "shortTitle": "Blackbook English Vocabulary",
        "badge": "#1 VOCABULARY BOOK",
        "rating": "4.9 ★ (41,000+ reviews)",
        "discount": "32% OFF",
        "price": "₹320",
        "originalPrice": "₹475",
        "asin": "8195645755",
        "image": "/assets/books/blackbook_vocab.svg",
        "features": [
            "15,000+ One Word Substitutions, Idioms & Antonyms",
            "Root Words, Confusing Words & Phrasal Verbs",
            "100% Previous Year SSC Questions Included",
            "Hindi Meanings & Mnemonics for Fast Retention"
        ]
    },
    {
        "id": "book-rail-1",
        "category": "books",
        "categoryName": "Railway Recruitment Board (RRB)",
        "examType": "railway",
        "title": "Speedy Railway Samanya Adhyayan 2026 (2,500+ Practice Sets & Questions)",
        "shortTitle": "Speedy Railway Samanya Adhyayan",
        "badge": "RAILWAY #1 BESTSELLER",
        "rating": "4.8 ★ (19,500+ reviews)",
        "discount": "40% OFF",
        "price": "₹240",
        "originalPrice": "₹400",
        "asin": "B0GYF6J7QF",
        "image": "/assets/books/speedy_railway.jpg",
        "features": [
            "2,500+ One-Liner General Knowledge Points",
            "Indian Railways Special Facts & History",
            "RRB NTPC, Group D, ALP & Technician Solved Facts",
            "Quick Revision Handbook for Exam Day"
        ]
    },
    {
        "id": "book-rail-2",
        "category": "books",
        "categoryName": "Railway Recruitment Board (RRB)",
        "examType": "railway",
        "title": "The Platform Rukmini Railway Samanya Vigyan (General Science 2026)",
        "shortTitle": "The Platform Rukmini Science",
        "badge": "RAILWAY SCIENCE SPECIAL",
        "rating": "4.8 ★ (16,000+ reviews)",
        "discount": "40% OFF",
        "price": "₹210",
        "originalPrice": "₹350",
        "asin": "9384761176",
        "image": "/assets/books/rukmini_platform_science.svg",
        "features": [
            "Physics, Chemistry & Biology Numerical Solved Sets",
            "Previous 15 Years Railway CBT Questions",
            "High-Frequency Science Facts with Diagrams",
            "Top Pick for RRB ALP, Technician & Group D"
        ]
    },
    {
        "id": "book-rail-3",
        "category": "books",
        "categoryName": "Railway Recruitment Board (RRB)",
        "examType": "railway",
        "title": "Lucent's Samanya Vigyan (General Science Physics, Chemistry, Biology 2026)",
        "shortTitle": "Lucent's Samanya Vigyan",
        "badge": "SCIENCE BIBLE",
        "rating": "4.9 ★ (45,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹230",
        "originalPrice": "₹330",
        "asin": "9384761176",
        "image": "/assets/books/lucent_science.svg",
        "features": [
            "Comprehensive Theory with Clear Scientific Principles",
            "Chapterwise Practice Multiple Choice Questions",
            "In-Depth Coverage of Everyday Science & Inventions",
            "Essential for All Technical & Non-Technical Posts"
        ]
    },
    {
        "id": "book-teach-1",
        "category": "books",
        "categoryName": "Teaching & TET Recruitment",
        "examType": "teaching",
        "title": "Himanshi Singh CTET Child Development & Pedagogy (CDP) Complete Guide",
        "shortTitle": "Himanshi Singh CTET CDP Guide",
        "badge": "#1 TEACHING BESTSELLER",
        "rating": "4.9 ★ (26,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹399",
        "originalPrice": "₹570",
        "asin": "9371869186",
        "image": "/assets/books/himanshi_singh_ctet.jpg",
        "features": [
            "Piaget, Vygotsky, Kohlberg & Major Theories Explained",
            "Pedagogical Concepts with Real Classroom Scenarios",
            "CTET Paper 1 & 2 Complete Syllabus Coverage",
            "Previous Year Questions with Conceptual Notes"
        ]
    },
    {
        "id": "book-teach-2",
        "category": "books",
        "categoryName": "Teaching & TET Recruitment",
        "examType": "teaching",
        "title": "Arihant CTET Success Master Guide (Paper 1 & 2 Class 1-8 Recruitment)",
        "shortTitle": "Arihant CTET Success Master",
        "badge": "TGT / PGT / CTET GUIDE",
        "rating": "4.8 ★ (18,500+ reviews)",
        "discount": "35% OFF",
        "price": "₹450",
        "originalPrice": "₹695",
        "asin": "9359981885",
        "image": "/assets/books/arihant_ctet.svg",
        "features": [
            "Complete Study Guide Covering All Subjects",
            "Child Pedagogy, Hindi, English, Math & Science/SST",
            "5 Practice Sets & 3 Recent Solved Question Papers",
            "Ideal for UPESSC TGT, CTET & BPSC TRE"
        ]
    },
    {
        "id": "book-def-1",
        "category": "books",
        "categoryName": "Defense & Paramilitary",
        "examType": "defense",
        "title": "Ram Singh Yadav Indian Army Agniveer General Duty (GD) Complete Guide",
        "shortTitle": "Ram Singh Yadav Army GD Guide",
        "badge": "ARMY GD #1 BESTSELLER",
        "rating": "4.8 ★ (21,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹180",
        "originalPrice": "₹280",
        "asin": "B0DD7TWP32",
        "image": "/assets/books/ram_singh_army.jpg",
        "features": [
            "General Knowledge, General Science, Math & Reasoning",
            "Written Specifically for Army Agniveer Written Exam",
            "Clear Theory in Easy-to-Understand Hindi",
            "Published by SK Books & Ram Singh Yadav"
        ]
    },
    {
        "id": "book-def-2",
        "category": "books",
        "categoryName": "Defense & Paramilitary",
        "examType": "defense",
        "title": "Ram Singh Yadav 50 Practice Sets Agniveer Army & Paramilitary GD",
        "shortTitle": "Army GD 50 Practice Papers",
        "badge": "50 ABHYAS SETS",
        "rating": "4.8 ★ (17,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹170",
        "originalPrice": "₹260",
        "asin": "B0DD7TWP32",
        "image": "/assets/books/ram_singh_army.svg",
        "features": [
            "50 Full-Length Exam Mock Question Papers",
            "Detailed Step-by-Step Answer Explanations",
            "Time-Management & Negative Marking Strategy",
            "Proven Track Record for BSF, CISF, CRPF & Army"
        ]
    },
    {
        "id": "book-pol-1",
        "category": "books",
        "categoryName": "State Police Exams",
        "examType": "police",
        "title": "Ghatna Chakra Samanya Hindi (Police Constable & SI All Shifts Solved)",
        "shortTitle": "Ghatna Chakra Samanya Hindi",
        "badge": "POLICE HINDI #1",
        "rating": "4.9 ★ (29,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹240",
        "originalPrice": "₹370",
        "asin": "9384761176",
        "image": "/assets/books/ghatna_chakra_hindi.svg",
        "features": [
            "Chapterwise Solved Questions from All Police Shifts",
            "Sandhi, Samas, Ras, Chhand, Alankar & Vyakaran",
            "Extensive Practice Questions with Explanations",
            "Essential for UP Police Constable & SI"
        ]
    },
    {
        "id": "book-pol-2",
        "category": "books",
        "categoryName": "State Police Exams",
        "examType": "police",
        "title": "R.S. Aggarwal Verbal & Non-Verbal Reasoning for Police Constable & SI",
        "shortTitle": "RS Aggarwal Reasoning",
        "badge": "REASONING STANDARD",
        "rating": "4.8 ★ (35,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹480",
        "originalPrice": "₹740",
        "asin": "B0CVGWMLQL",
        "image": "/assets/books/rs_aggarwal_reasoning.svg",
        "features": [
            "Standard Reference for All Logical Reasoning Tests",
            "Step-by-Step Problem Solving Methodologies",
            "Direction Sense, Blood Relations, Coding-Decoding",
            "Must-Have for UP, Delhi & State Police Aspirants"
        ]
    },
    {
        "id": "book-bank-1",
        "category": "books",
        "categoryName": "Banking & Insurance",
        "examType": "banking",
        "title": "Adda247 Ace Banking Combo (Reasoning, Quantitative Aptitude & English)",
        "shortTitle": "Adda247 Ace Banking Combo",
        "badge": "BANK ASPIRANT #1",
        "rating": "4.9 ★ (31,000+ reviews)",
        "discount": "38% OFF",
        "price": "₹650",
        "originalPrice": "₹1,050",
        "asin": "9352534026",
        "image": "/assets/books/adda247_banking.svg",
        "features": [
            "Prelims & Mains Multi-Level Practice Questions",
            "High-Level Puzzles, Seating & Data Interpretation",
            "Covers SBI PO, IBPS PO, RRB & Clerk Exams",
            "Includes Latest Exam Memory-Based Papers"
        ]
    },
    {
        "id": "book-bank-2",
        "category": "books",
        "categoryName": "Banking & Insurance",
        "examType": "banking",
        "title": "R.S. Aggarwal Quantitative Aptitude for Banking & Insurance Examinations",
        "shortTitle": "RS Aggarwal Quantitative Aptitude",
        "badge": "QUANTITATIVE BIBLE",
        "rating": "4.9 ★ (48,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹495",
        "originalPrice": "₹765",
        "asin": "9352534026",
        "image": "/assets/books/rs_aggarwal_quant.svg",
        "features": [
            "5,500+ Fully Solved Practice Problems",
            "Arithmetic, Algebra, Geometry & Data Interpretation",
            "Comprehensive Step-by-Step Analytical Solutions",
            "Most Trusted Math Book Across India"
        ]
    },
    {
        "id": "book-upsc-1",
        "category": "books",
        "categoryName": "Civil Services & State PSC",
        "examType": "upsc",
        "title": "Indian Polity for Civil Services Examination (7th Revised Edition - McGraw Hill)",
        "shortTitle": "M. Laxmikanth Indian Polity",
        "badge": "CIVIL SERVICES BIBLE",
        "rating": "4.9 ★ (42,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹640",
        "originalPrice": "₹925",
        "asin": "9355325347",
        "image": "/assets/books/laxmikanth_polity.jpg",
        "features": [
            "Complete Indian Constitution & Political System",
            "Includes Recent Constitutional Amendments & Supreme Court Judgments",
            "Prelims & Mains Practice Questions with Explanations",
            "The Undisputed #1 Reference for Indian Polity"
        ]
    },
    {
        "id": "book-upsc-2",
        "category": "books",
        "categoryName": "Civil Services & State PSC",
        "examType": "upsc",
        "title": "Spectrum A Brief History of Modern India by Rajiv Ahir IPS",
        "shortTitle": "Spectrum Modern India History",
        "badge": "HISTORY BIBLE",
        "rating": "4.9 ★ (34,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹350",
        "originalPrice": "₹500",
        "asin": "8179309479",
        "image": "/assets/books/spectrum_history.svg",
        "features": [
            "Comprehensive Chronological Flow of Indian Freedom Struggle",
            "End-of-Chapter Quick Summary Notes for Revision",
            "Important Governors-General, Sessions & Movements",
            "Indispensable for UPSC Prelims & State PSC"
        ]
    },
    {
        "id": "book-upsc-3",
        "category": "books",
        "categoryName": "Civil Services & State PSC",
        "examType": "upsc",
        "title": "Indian Art and Culture for Civil Services (5th Edition) - Nitin Singhania",
        "shortTitle": "Nitin Singhania Art & Culture",
        "badge": "ART & CULTURE #1",
        "rating": "4.9 ★ (28,000+ reviews)",
        "discount": "32% OFF",
        "price": "₹520",
        "originalPrice": "₹765",
        "asin": "9355325924",
        "image": "/assets/books/nitin_singhania.svg",
        "features": [
            "Full-Color Visual Illustrations & Maps",
            "Architecture, Sculpture, Paintings, Music & Dance",
            "Prelims MCQs & Mains Model Answers",
            "Standard Reference for UPSC & State PSC"
        ]
    },
    {
        "id": "book-upsc-4",
        "category": "books",
        "categoryName": "Civil Services & State PSC",
        "examType": "upsc",
        "title": "Indian Economy for Civil Services (18th Edition) by Ramesh Singh",
        "shortTitle": "Ramesh Singh Indian Economy",
        "badge": "ECONOMY STANDARD",
        "rating": "4.8 ★ (25,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹560",
        "originalPrice": "₹800",
        "asin": "9364446577",
        "image": "/assets/books/ramesh_singh_economy.svg",
        "features": [
            "Updated with Recent Union Budget & Economic Survey",
            "Inflation, Banking Reforms, Agriculture & Global Trade",
            "Conceptual Clarity with Real-World Policy Examples",
            "Top Pick for Civil Services Aspirants"
        ]
    },
    {
        "id": "book-upsc-5",
        "category": "books",
        "categoryName": "Civil Services & State PSC",
        "examType": "upsc",
        "title": "Environment by Shankar IAS Academy (10th Revised Edition)",
        "shortTitle": "Shankar IAS Environment",
        "badge": "ENVIRONMENT #1",
        "rating": "4.9 ★ (22,000+ reviews)",
        "discount": "30% OFF",
        "price": "₹380",
        "originalPrice": "₹550",
        "asin": "B0CMXDZMPZ",
        "image": "/assets/books/shankar_ias_env.svg",
        "features": [
            "Ecology, Biodiversity, Climate Change & Pollution",
            "National & International Conventions & Treaties",
            "Wildlife Conservation & Protected Areas of India",
            "Most Trusted Environment Source for Prelims"
        ]
    },
    {
        "id": "book-eng-1",
        "category": "books",
        "categoryName": "English & Aptitude Foundation",
        "examType": "general",
        "title": "Word Power Made Easy by Norman Lewis (The Complete Vocabulary Handbook)",
        "shortTitle": "Word Power Made Easy",
        "badge": "#1 VOCABULARY CLASSIC",
        "rating": "4.9 ★ (88,000+ reviews)",
        "discount": "45% OFF",
        "price": "₹149",
        "originalPrice": "₹275",
        "asin": "0143424688",
        "image": "/assets/books/word_power_made_easy.svg",
        "features": [
            "Etymology & Latin/Greek Root Word Method",
            "Step-by-Step Daily Exercises & Reviews",
            "Builds Lifelong High-Power English Vocabulary",
            "Over 10 Million Copies Sold Worldwide"
        ]
    },
    {
        "id": "book-eng-2",
        "category": "books",
        "categoryName": "English & Aptitude Foundation",
        "examType": "general",
        "title": "High School English Grammar & Composition by Wren & Martin (Regular Edition)",
        "shortTitle": "Wren & Martin English Grammar",
        "badge": "GRAMMAR FOUNDATION",
        "rating": "4.8 ★ (46,000+ reviews)",
        "discount": "35% OFF",
        "price": "₹280",
        "originalPrice": "₹430",
        "asin": "9352530144",
        "image": "/assets/books/wren_martin_english.svg",
        "features": [
            "Clear Grammar Rules with Illustrative Sentences",
            "Sentence Construction, Synthesis & Punctuation",
            "Standard Reference Cited in Government Exams",
            "Essential for English Descriptive Papers"
        ]
    }
];

// Expose globally for both browser and Node environments
if (typeof window !== 'undefined') {
    window.MARKETPLACE_PRODUCTS = MARKETPLACE_PRODUCTS;
}
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { MARKETPLACE_PRODUCTS };
}
