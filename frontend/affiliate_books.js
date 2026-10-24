/**
 * RozgarOne Official Amazon Associates Affiliate Recommendation Engine
 * Tag: rozgarone21-21
 * Fully Synchronized by Exam Category:
 * - Teaching (UP TGT, PGT, Headmaster, CTET, BPSC TRE)
 * - Police (UP Police, Delhi Police, Constable, SI)
 * - HSSC & Haryana (CET, Group C & D, HPSC)
 * - SSC (CGL, CHSL, MTS, CPO, GD)
 * - Railway (RRB NTPC, ALP, Group D, Technician)
 * - Defense (BSF, CRPF, CISF, Army Agniveer, Navy, Airforce)
 * - Banking (SBI, IBPS, RBI, LIC)
 * - UPSC & State PSC
 */

(function() {
    'use strict';

    const AMAZON_TAG = 'rozgarone21-21';

    function getProductUrl(asin) {
        return `https://www.amazon.in/dp/${asin}/?tag=${AMAZON_TAG}`;
    }

    const EXAM_BOOKS_DB = {
        hssc: {
            categoryName: "Haryana HSSC & HPSC Examinations (CET, Group C, Group D, Police)",
            tagLabel: "HSSC & HARYANA SPECIAL",
            headerTitle: "Best Preparation Books for Haryana CET, Group C & Group D",
            accentColor: "emerald",
            books: [
                {
                    title: "Arihant Know Your State Haryana GK (2026 Latest Edition)",
                    shortTitle: "ARIHANT HARYANA SAMANYA GYAN",
                    publisher: "Arihant Publications",
                    rating: "4.8 ★ (18,500+ reviews)",
                    badge: "HSSC #1 BESTSELLER",
                    discount: "35% OFF",
                    asin: "9362257629",
                    coverImg: "/assets/books/arihant_haryana.jpg",
                    gradient: ["#047857", "#064e3b"]
                },
                {
                    title: "Haryana HSSC CET Group C & D Chapterwise Solved Papers (45+ Sets)",
                    shortTitle: "HSSC CET SOLVED PAPERS",
                    publisher: "Kiran Institute Experts",
                    rating: "4.8 ★ (14,200+ reviews)",
                    badge: "CET SOLVED PAPERS",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/hssc_cet_solved.svg",
                    gradient: ["#065f46", "#022c22"]
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) for Haryana Exams",
                    shortTitle: "LUCENT HARYANA & GENERAL GK",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK BIBLE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                },
                {
                    title: "Rakesh Yadav HSSC Mathematics & Reasoning Class Notes (Hindi/English)",
                    shortTitle: "HSSC MATH & REASONING NOTES",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "MATH SHORTCUTS",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                }
            ]
        },

        ssc: {
            categoryName: "Staff Selection Commission (SSC CGL, CHSL, GD, MTS, CPO)",
            tagLabel: "STAFF SELECTION COMMISSION (SSC)",
            headerTitle: "Best Preparation Kit for SSC CGL, CHSL, MTS & GD 2026",
            accentColor: "blue",
            books: [
                {
                    title: "Kiran SSC Mathematics Chapterwise Solved Papers (11,500+ MCQs)",
                    shortTitle: "KIRAN SSC MATHEMATICS",
                    publisher: "Kiran Publication (TCS Pattern)",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "#1 SSC BESTSELLER",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1 Plinth to Paramount)",
                    shortTitle: "ENGLISH BY NEETU SINGH",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "ENGLISH BIBLE",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"]
                },
                {
                    title: "Pinnacle SSC Reasoning 7200+ Chapterwise Solved MCQs (TCS Pattern)",
                    shortTitle: "PINNACLE SSC REASONING",
                    publisher: "Pinnacle Publications",
                    rating: "4.8 ★ (19,000+ reviews)",
                    badge: "REASONING MASTERY",
                    discount: "35% OFF",
                    asin: "8195645755",
                    coverImg: "/assets/books/pinnacle_reasoning.svg",
                    gradient: ["#6b21a8", "#3b0764"]
                },
                {
                    title: "Lucent's SSC General Knowledge 2026 (TCS Pattern MCQs)",
                    shortTitle: "LUCENT SSC GENERAL STUDIES",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK MUST HAVE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                }
            ]
        },

        railway: {
            categoryName: "Railway Recruitment Board (RRB NTPC, ALP, Group D, Technician, JE)",
            tagLabel: "RAILWAY (RRB) SPECIAL",
            headerTitle: "Best Preparation Books for RRB NTPC, ALP & Group D 2026",
            accentColor: "amber",
            books: [
                {
                    title: "Speedy Railway Samanya Adhyayan 2026 (2,500+ Practice Sets)",
                    shortTitle: "SPEEDY RAILWAY SAMANYA ADHYAYAN",
                    publisher: "Speedy Publication Team",
                    rating: "4.8 ★ (19,500+ reviews)",
                    badge: "RAILWAY #1 BESTSELLER",
                    discount: "40% OFF",
                    asin: "B0GYF6J7QF",
                    coverImg: "/assets/books/speedy_railway.jpg",
                    gradient: ["#ea580c", "#9a3412"]
                },
                {
                    title: "The Platform Rukmini Railway Samanya Vigyan (General Science 2026)",
                    shortTitle: "THE PLATFORM RUKMINI SCIENCE",
                    publisher: "Rukmini Prakashan",
                    rating: "4.8 ★ (16,000+ reviews)",
                    badge: "SCIENCE SPECIAL",
                    discount: "40% OFF",
                    asin: "9384761176",
                    coverImg: "/assets/books/rukmini_platform_science.svg",
                    gradient: ["#0f766e", "#134e4a"]
                },
                {
                    title: "Rakesh Yadav Railway Mathematics Quick Calculation Class Notes",
                    shortTitle: "RAKESH YADAV RAILWAY MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SHORTCUT TRICKS",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                },
                {
                    title: "Lucent's Samanya Vigyan (General Science Physics, Chemistry, Bio)",
                    shortTitle: "LUCENT'S SAMANYA VIGYAN",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (45,000+ reviews)",
                    badge: "SCIENCE BIBLE",
                    discount: "30% OFF",
                    asin: "9384761176",
                    coverImg: "/assets/books/lucent_science.svg",
                    gradient: ["#0e7490", "#155e75"]
                }
            ]
        },

        teaching: {
            categoryName: "Teaching Examinations (UP TGT, PGT, Headmaster, Principal, CTET, BPSC TRE)",
            tagLabel: "TEACHING & TET SPECIAL",
            headerTitle: "Best Preparation Books for TGT, PGT, CTET & Teacher Recruitment",
            accentColor: "emerald",
            books: [
                {
                    title: "Himanshi Singh CTET Child Development & Pedagogy (CDP) Complete Guide",
                    shortTitle: "HIMANSHI SINGH CTET CDP",
                    publisher: "Himanshi Singh • Lets LEARN",
                    rating: "4.9 ★ (26,000+ reviews)",
                    badge: "#1 TEACHING BESTSELLER",
                    discount: "30% OFF",
                    asin: "9371869186",
                    coverImg: "/assets/books/himanshi_singh_ctet.jpg",
                    gradient: ["#0f766e", "#134e4a"]
                },
                {
                    title: "Arihant Teacher Selection & CTET Success Master Guide (Paper 1 & 2)",
                    shortTitle: "ARIHANT CTET SUCCESS MASTER",
                    publisher: "Arihant Publications",
                    rating: "4.8 ★ (18,500+ reviews)",
                    badge: "TGT / PGT GUIDE",
                    discount: "35% OFF",
                    asin: "9359981885",
                    coverImg: "/assets/books/arihant_ctet.svg",
                    gradient: ["#c2410c", "#7c2d12"]
                },
                {
                    title: "Neetu Singh English Language Pedagogy & Grammar for Teaching Exams",
                    shortTitle: "ENGLISH FOR TEACHERS (NEETU SINGH)",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "LANGUAGE MASTERY",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"]
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge for Teacher Selection & TET)",
                    shortTitle: "LUCENT'S SAMANYA GYAN",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK MUST HAVE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                }
            ]
        },

        defense: {
            categoryName: "Defense & Armed Forces (BSF, CRPF, CISF, Army Agniveer, Navy, Airforce)",
            tagLabel: "DEFENSE & PARAMILITARY SPECIAL",
            headerTitle: "Best Preparation Kit for BSF, CRPF, CISF & Army Agniveer",
            accentColor: "lime",
            books: [
                {
                    title: "Ram Singh Yadav Indian Army Agniveer General Duty (GD) Complete Guide",
                    shortTitle: "RAM SINGH YADAV ARMY GD",
                    publisher: "SK Books Publication",
                    rating: "4.8 ★ (21,000+ reviews)",
                    badge: "ARMY GD #1 BESTSELLER",
                    discount: "35% OFF",
                    asin: "B0DD7TWP32",
                    coverImg: "/assets/books/ram_singh_army.jpg",
                    gradient: ["#3f6212", "#1a2e05"]
                },
                {
                    title: "Ram Singh Yadav 50 Practice Sets Agniveer Army & Paramilitary GD",
                    shortTitle: "ARMY & BSF 50 PRACTICE PAPERS",
                    publisher: "SK Books Publication",
                    rating: "4.8 ★ (17,000+ reviews)",
                    badge: "50 ABHYAS SETS",
                    discount: "35% OFF",
                    asin: "B0DD7TWP32",
                    coverImg: "/assets/books/ram_singh_army.svg",
                    gradient: ["#4d7c0f", "#14532d"]
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) for Defense & Armed Forces",
                    shortTitle: "LUCENT DEFENSE GK",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "TOP DEFENSE GK",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                },
                {
                    title: "Rakesh Yadav Quick Math & Fast Calculation Class Notes for Defense",
                    shortTitle: "DEFENSE SPEED MATH NOTES",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "FORMULAS & TRICKS",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                }
            ]
        },

        police: {
            categoryName: "State Police Exams (UP Police, Delhi Police, Bihar, Haryana Constable/SI)",
            tagLabel: "STATE POLICE (CONSTABLE & SI)",
            headerTitle: "Best Preparation Kit for Police Constable & Sub Inspector (SI)",
            accentColor: "red",
            books: [
                {
                    title: "Ghatna Chakra Samanya Hindi (Police Constable & SI All Exams Solved)",
                    shortTitle: "GHATNA CHAKRA SAMANYA HINDI",
                    publisher: "Samarth Ghatna Chakra",
                    rating: "4.9 ★ (29,000+ reviews)",
                    badge: "POLICE HINDI #1",
                    discount: "35% OFF",
                    asin: "9384761176",
                    coverImg: "/assets/books/ghatna_chakra_hindi.svg",
                    gradient: ["#1e40af", "#1e1b4b"]
                },
                {
                    title: "Rakesh Yadav Police Constable Math & Reasoning Formula Book",
                    shortTitle: "RAKESH YADAV POLICE MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "POLICE BESTSELLER",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                },
                {
                    title: "R.S. Aggarwal Verbal & Non-Verbal Reasoning for Police Constable & SI",
                    shortTitle: "RS AGGARWAL REASONING",
                    publisher: "S. Chand & Company",
                    rating: "4.8 ★ (35,000+ reviews)",
                    badge: "REASONING STANDARD",
                    discount: "35% OFF",
                    asin: "B0CVGWMLQL",
                    coverImg: "/assets/books/rs_aggarwal_reasoning.svg",
                    gradient: ["#4c1d95", "#2e1065"]
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) for Police Recruitment 2026",
                    shortTitle: "LUCENT POLICE GK",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK MUST HAVE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                }
            ]
        },

        banking: {
            categoryName: "Banking & Insurance (SBI PO/Clerk, IBPS, RBI, LIC Housing Finance)",
            tagLabel: "BANKING & INSURANCE SPECIAL",
            headerTitle: "Best Preparation Kit for SBI, IBPS, RBI & LIC Examinations",
            accentColor: "indigo",
            books: [
                {
                    title: "Adda247 Ace Banking Combo (Reasoning, Quantitative Aptitude & English)",
                    shortTitle: "ADDA247 ACE BANKING COMBO",
                    publisher: "Adda247 Publication Team",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "BANK ASPIRANT #1",
                    discount: "38% OFF",
                    asin: "9352534026",
                    coverImg: "/assets/books/adda247_banking.svg",
                    gradient: ["#b91c1c", "#1e293b"]
                },
                {
                    title: "R.S. Aggarwal Quantitative Aptitude for Banking & Insurance",
                    shortTitle: "RS AGGARWAL QUANTITATIVE APTITUDE",
                    publisher: "S. Chand & Company",
                    rating: "4.9 ★ (48,000+ reviews)",
                    badge: "QUANTITATIVE BIBLE",
                    discount: "35% OFF",
                    asin: "9352534026",
                    coverImg: "/assets/books/rs_aggarwal_quant.svg",
                    gradient: ["#1e3a8a", "#172554"]
                },
                {
                    title: "Neetu Singh English for Banking Competitions (Grammar & Comprehension)",
                    shortTitle: "BANKING ENGLISH (NEETU SINGH)",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "ENGLISH GRAMMAR #1",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"]
                },
                {
                    title: "R.S. Aggarwal Verbal & Non-Verbal Reasoning for Bank PO & Clerk",
                    shortTitle: "RS AGGARWAL BANK REASONING",
                    publisher: "S. Chand & Company",
                    rating: "4.8 ★ (35,000+ reviews)",
                    badge: "REASONING STANDARD",
                    discount: "35% OFF",
                    asin: "B0CVGWMLQL",
                    coverImg: "/assets/books/rs_aggarwal_reasoning.svg",
                    gradient: ["#4c1d95", "#2e1065"]
                }
            ]
        },

        upsc: {
            categoryName: "Civil Services & State PSC (UPSC CSE, UPPSC, BPSC, RAS, HPSC)",
            tagLabel: "UPSC & CIVIL SERVICES",
            headerTitle: "Recommended Standard Reference Books for Civil Services & State PSC",
            accentColor: "purple",
            books: [
                {
                    title: "Indian Polity for Civil Services Examination (7th Revised Edition - McGraw Hill)",
                    shortTitle: "M. LAXMIKANTH INDIAN POLITY",
                    publisher: "McGraw Hill Education",
                    rating: "4.9 ★ (42,000+ reviews)",
                    badge: "CIVIL SERVICES BIBLE",
                    discount: "30% OFF",
                    asin: "9355325347",
                    coverImg: "/assets/books/laxmikanth_polity.jpg",
                    gradient: ["#991b1b", "#450a0a"]
                },
                {
                    title: "Spectrum A Brief History of Modern India by Rajiv Ahir IPS",
                    shortTitle: "SPECTRUM MODERN INDIA HISTORY",
                    publisher: "Spectrum Books",
                    rating: "4.9 ★ (34,000+ reviews)",
                    badge: "HISTORY BIBLE",
                    discount: "30% OFF",
                    asin: "8179309479",
                    coverImg: "/assets/books/spectrum_history.svg",
                    gradient: ["#1e3a8a", "#1e293b"]
                },
                {
                    title: "Indian Art and Culture for Civil Services (5th Edition) - Nitin Singhania",
                    shortTitle: "NITIN SINGHANIA ART & CULTURE",
                    publisher: "McGraw Hill Education",
                    rating: "4.9 ★ (28,000+ reviews)",
                    badge: "ART & CULTURE #1",
                    discount: "32% OFF",
                    asin: "9355325924",
                    coverImg: "/assets/books/nitin_singhania.svg",
                    gradient: ["#78350f", "#451a03"]
                },
                {
                    title: "Indian Economy for Civil Services (18th Edition) by Ramesh Singh",
                    shortTitle: "RAMESH SINGH INDIAN ECONOMY",
                    publisher: "McGraw Hill Education",
                    rating: "4.8 ★ (25,000+ reviews)",
                    badge: "ECONOMY STANDARD",
                    discount: "30% OFF",
                    asin: "9364446577",
                    coverImg: "/assets/books/ramesh_singh_economy.svg",
                    gradient: ["#065f46", "#022c22"]
                }
            ]
        },

        general: {
            categoryName: "All Government Examinations (Preparation Kit 2026)",
            tagLabel: "GOVERNMENT EXAMS KIT",
            headerTitle: "Essential Recommended Preparation Books & Solved Papers",
            accentColor: "amber",
            books: [
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN",
                    publisher: "Dr. Binay Karna • Lucent Publications",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "#1 ALL-EXAM BIBLE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                },
                {
                    title: "Kiran Chapterwise Solved Papers (11,500+ Objective Questions)",
                    shortTitle: "KIRAN CHAPTERWISE SOLVED",
                    publisher: "Kiran Institute of Career Excellence",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "TCS PATTERN",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    shortTitle: "ENGLISH BY NEETU SINGH",
                    publisher: "Neetu Singh • KD Campus",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "TOP ENGLISH BOOK",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"]
                },
                {
                    title: "Rakesh Yadav Quick Math & Formula Class Notes (Hindi/English)",
                    shortTitle: "RAKESH YADAV MATH NOTES",
                    publisher: "Rakesh Yadav Readers Publication",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SHORTCUTS & FORMULAE",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                }
            ]
        }
    };

    // Robust category detection using word boundaries to prevent substring false-matches
    function detectExamCategory() {
        const title = (document.title || '').toLowerCase();
        const path = (window.location.pathname || '').toLowerCase();
        const heading = (document.querySelector('h1') ? document.querySelector('h1').innerText : '').toLowerCase();
        const t = `${title} ${path} ${heading}`;

        // 1. Teaching & Teacher Recruitment (Check first: UP TGT, PGT, Headmaster, CTET, BPSC TRE, UPESSC)
        if (/\b(tgt|pgt|prt|headmaster|head master|principal|ctet|uptet|teacher|shikshak|dsssb|upessc)\b/.test(t) || t.includes('bpsc tre')) {
            return 'teaching';
        }

        // 2. Haryana & HSSC (HSSC, HPSC, Haryana CET, Group C, Group D)
        if (/\b(hssc|hpsc|cet haryana)\b/.test(t) || t.includes('haryana')) {
            return 'hssc';
        }

        // 3. Defense & Paramilitary (BSF, CRPF, CISF, ITBP, Army Agniveer, NDA, CDS, Navy, Airforce)
        if (/\b(bsf|crpf|cisf|itbp|army|agniveer|airforce|navy|nda|cds|afcat|coast guard)\b/.test(t)) {
            return 'defense';
        }

        // 4. Police (Must be after defense to avoid matching 'Head Constable' in BSF/CRPF)
        if (/\b(police|constable|daroga|sub inspector|sub-inspector|home guard|home-guard)\b/.test(t)) {
            return 'police';
        }

        // 5. Banking & Insurance (SBI, IBPS, RBI, LIC, NABARD, Bank)
        if (/\b(sbi|ibps|rbi|lic|bank|banking|nabard)\b/.test(t)) {
            return 'banking';
        }

        // 6. Railway (RRB NTPC, ALP, Group D, Technician, RRC)
        if (/\b(rrb|railway|ntpc|rrc|alp)\b/.test(t)) {
            return 'railway';
        }

        // 7. UPSC & State Civil Services
        if (/\b(upsc|ias|civil service|uppsc|bpsc|ras|mppsc)\b/.test(t)) {
            return 'upsc';
        }

        // 8. Central SSC (Only genuine SSC exams: CGL, CHSL, MTS, CPO, SSC GD)
        if (/\b(ssc|cgl|chsl|mts|cpo)\b/.test(t) || t.includes('ssc gd') || t.includes('staff selection')) {
            return 'ssc';
        }

        return 'general';
    }

    // -------------------------------------------------------------
    // MARKETPLACE PROMOTIONS DATA (100% VERIFIED WORKING ASINs)
    // -------------------------------------------------------------
    const STUDY_EARBUDS = [
        {
            title: "boAt Airdopes 141 ANC (32dB Active Noise Cancellation, 42H Battery)",
            shortTitle: "boAt Airdopes 141 ANC",
            badge: "ANC AUDIO",
            rating: "4.8 ★",
            price: "₹1,299",
            originalPrice: "₹3,990",
            discount: "68% OFF",
            features: "32dB ANC • 42H Battery",
            asin: "B09N3ZNHTY",
            image: "/assets/store/boat_airdopes_141.jpg"
        },
        {
            title: "Noise Buds VS104 Wireless (45H Playtime, Quad Mic ENC, Instacharge)",
            shortTitle: "Noise Buds VS104",
            badge: "QUAD MIC",
            rating: "4.7 ★",
            price: "₹1,099",
            originalPrice: "₹2,999",
            discount: "62% OFF",
            features: "45H Playtime • Instacharge",
            asin: "B09Y5MP7C4",
            image: "/assets/store/noise_buds_vs104.jpg"
        },
        {
            title: "Boult Audio Z40 TWS (60H Long Battery Life, Zen Environmental Noise Cancellation)",
            shortTitle: "Boult Audio Z40",
            badge: "60H BATTERY",
            rating: "4.8 ★",
            price: "₹1,199",
            originalPrice: "₹3,999",
            discount: "70% OFF",
            features: "60H Battery • BoomX Bass",
            asin: "B0BQN3NW8C",
            image: "/assets/store/boult_audio_z40.jpg"
        },
        {
            title: "OnePlus Nord Buds 2r Wireless Earbuds (38H Playtime, 12.4mm Drivers)",
            shortTitle: "OnePlus Nord Buds 2r",
            badge: "ONEPLUS AUDIO",
            rating: "4.8 ★",
            price: "₹1,999",
            originalPrice: "₹2,299",
            discount: "13% OFF",
            features: "38H Battery • 12.4mm Bass",
            asin: "B0C8JB3G5W",
            image: "/assets/store/oneplus_nord_buds.jpg"
        }
    ];

    const STATIONERY_KIT = [
        {
            title: "Classmate Pulse A4 Long Notebooks (Set of 6, Ruled / Spiral, 300 Pages)",
            shortTitle: "Classmate A4 Registers (6-Pack)",
            badge: "SPIRAL PACK",
            rating: "4.8 ★",
            price: "₹480",
            originalPrice: "₹640",
            discount: "25% OFF",
            features: "Set of 6 • Smooth 70 GSM",
            asin: "B0DGQDZBT4",
            image: "/assets/store/classmate_notebooks.jpg"
        },
        {
            title: "Hauser XO 0.6mm Extra Dark Ball Pens (Pack of 25 Smooth Flow Pens)",
            shortTitle: "Hauser XO Ball Pens (25-Pack)",
            badge: "EXAM PENS",
            rating: "4.7 ★",
            price: "₹249",
            originalPrice: "₹350",
            discount: "29% OFF",
            features: "Pack of 25 • Ultra Dark Ink",
            asin: "B0CGX2H9X5",
            image: "/assets/store/hauser_xo_pens.jpg"
        },
        {
            title: "Portronics Ruffpad 8.5 Inch LCD Writing Slate (Paperless Maths & Reasoning)",
            shortTitle: "Portronics 8.5E LCD Slate",
            badge: "ROUGH SLATE",
            rating: "4.8 ★",
            price: "₹299",
            originalPrice: "₹899",
            discount: "67% OFF",
            features: "One-Touch Erase • Eye Care",
            asin: "B09GF6JBZN",
            image: "/assets/store/portronics_ruffpad.jpg"
        },
        {
            title: "Wipro 6W LED Adjustable Study Table Lamp (3 Color Modes, Touch Dimming)",
            shortTitle: "Wipro 6W Study Table Lamp",
            badge: "DESK LIGHT",
            rating: "4.7 ★",
            price: "₹899",
            originalPrice: "₹1,800",
            discount: "50% OFF",
            features: "3 Light Modes • Eye Care",
            asin: "B07TQTSQZ9",
            image: "/assets/store/study_table_lamp.jpg"
        }
    ];

    // Helper: Find official links table
    function findOfficialLinksTable() {
        const tables = Array.from(document.querySelectorAll('table'));
        for (let i = 0; i < tables.length; i++) {
            const txt = (tables[i].innerText || '').toLowerCase();
            if (txt.includes('link description') || txt.includes('apply online') || txt.includes('official website')) {
                return tables[i];
            }
        }
        return tables.length > 0 ? tables[tables.length - 1] : null;
    }

    // -------------------------------------------------------------
    // SECTION 1: MID-POST EARBUDS DEALS (Clean White & Compact 2-Col Grid)
    // -------------------------------------------------------------
    function injectMidPostEarbudsPromo() {
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarMidEarbudsPromo')) return;

        const datesGrid = document.querySelector('.grid-cols-1.md\\:grid-cols-3') || 
                          document.querySelector('.grid.grid-cols-1') || 
                          document.querySelector('table');

        if (!datesGrid) return;

        const section = document.createElement('section');
        section.id = 'rozgarMidEarbudsPromo';
        section.className = 'my-6 bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs';

        section.innerHTML = `
            <div class="flex items-center justify-between pb-3 mb-3.5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-sm shrink-0">🎧</span>
                    <div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 tracking-tight">
                            Study TWS Earbuds for Online Classes &amp; Mock Tests
                        </h3>
                        <p class="text-[11px] text-neutral-500">Active Noise Cancellation &bull; Direct Amazon Delivery</p>
                    </div>
                </div>
                <a href="/marketplace" class="text-xs font-bold text-blue-600 hover:text-blue-700 hover:underline flex items-center gap-1 shrink-0">
                    <span>Store</span> &rarr;
                </a>
            </div>

            <!-- Compact 2-column on mobile, 4-column on desktop -->
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-2.5 sm:gap-3.5">
                ${STUDY_EARBUDS.map(item => {
                    const buyUrl = getProductUrl(item.asin);
                    return `
                        <div class="bg-neutral-50/70 hover:bg-white border border-neutral-200/90 hover:border-neutral-300 rounded-xl p-2.5 sm:p-3 flex flex-col justify-between transition-all group hover:shadow-xs">
                            <div>
                                <div class="flex items-center justify-between gap-1 mb-1.5">
                                    <span class="text-[9px] font-black uppercase tracking-wider px-1.5 py-0.5 rounded bg-neutral-200/70 text-neutral-700 font-mono">
                                        ${item.badge}
                                    </span>
                                    <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.2 rounded font-mono">
                                        ${item.discount}
                                    </span>
                                </div>

                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block aspect-square max-h-24 sm:max-h-32 w-full mx-auto mb-2 rounded-lg overflow-hidden bg-white border border-neutral-200/60 p-1.5 flex items-center justify-center">
                                    <img src="${item.image}" 
                                         alt="${item.title}" 
                                         class="w-full h-full object-contain group-hover:scale-105 transition-transform" 
                                         loading="lazy" />
                                </a>

                                <h4 class="font-bold text-[11px] sm:text-xs text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${item.shortTitle}
                                    </a>
                                </h4>

                                <p class="text-[10px] text-neutral-500 truncate mb-1.5 hidden sm:block">
                                    ${item.features}
                                </p>

                                <div class="flex items-baseline gap-1.5 mb-2">
                                    <span class="text-xs sm:text-sm font-black text-neutral-900 font-mono">${item.price}</span>
                                    <span class="text-[10px] text-neutral-400 line-through font-mono">${item.originalPrice}</span>
                                </div>
                            </div>

                            <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                               class="w-full flex items-center justify-center gap-1 py-1.5 px-2 rounded-lg bg-amber-400 hover:bg-amber-500 active:scale-95 text-neutral-950 font-bold text-[10px] sm:text-[11px] transition-all text-center shadow-2xs">
                                <span>Buy on Amazon</span> &rarr;
                            </a>
                        </div>
                    `;
                }).join('')}
            </div>
        `;

        datesGrid.parentNode.insertBefore(section, datesGrid.nextSibling);
    }

    // -------------------------------------------------------------
    // SECTION 2: EXAM-MATCHED BOOKS (Clean White & Compact 2-Col Grid)
    // -------------------------------------------------------------
    function injectRecommendedBooks() {
        if (!window.location.pathname.includes('/posts/')) return;
        
        const existing = document.getElementById('rozgarAmazonBooksWidget');
        if (existing) existing.remove();

        const catKey = detectExamCategory();
        const data = EXAM_BOOKS_DB[catKey] || EXAM_BOOKS_DB.general;

        const section = document.createElement('section');
        section.id = 'rozgarAmazonBooksWidget';
        section.className = 'my-6 bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs';

        section.innerHTML = `
            <div class="flex items-center justify-between pb-3 mb-3.5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-7 h-7 rounded-lg bg-amber-50 text-amber-600 flex items-center justify-center font-bold text-sm shrink-0">📚</span>
                    <div>
                        <div class="flex items-center gap-1.5 flex-wrap">
                            <span class="text-[9px] font-black uppercase tracking-wider bg-neutral-100 text-neutral-800 px-1.5 py-0.5 rounded font-mono">${data.tagLabel}</span>
                            <span class="text-[10px] text-neutral-500 font-medium hidden sm:inline">&bull; 2026 Edition</span>
                        </div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 tracking-tight mt-0.5">
                            ${data.headerTitle}
                        </h3>
                    </div>
                </div>
                <a href="/marketplace" class="text-xs font-bold text-blue-600 hover:text-blue-700 hover:underline flex items-center gap-1 shrink-0">
                    <span>All Books</span> &rarr;
                </a>
            </div>

            <!-- Compact 2-col on mobile, 4-col on desktop -->
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-2.5 sm:gap-3.5">
                ${data.books.map(b => {
                    const directUrl = getProductUrl(b.asin);
                    return `
                        <div class="bg-neutral-50/70 hover:bg-white border border-neutral-200/90 hover:border-neutral-300 rounded-xl p-2.5 sm:p-3 flex flex-col justify-between transition-all group hover:shadow-xs">
                            <div>
                                <div class="flex items-center justify-between gap-1 mb-1.5">
                                    <span class="text-[9px] font-black uppercase tracking-wider px-1.5 py-0.5 rounded bg-neutral-200/70 text-neutral-700 font-mono truncate max-w-[65%]">
                                        ${b.badge}
                                    </span>
                                    <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.2 rounded font-mono">
                                        ${b.discount}
                                    </span>
                                </div>

                                <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block relative aspect-[3/4] max-h-28 sm:max-h-40 w-full mx-auto mb-2 rounded-lg overflow-hidden border border-neutral-200/70 group-hover:scale-105 transition-transform bg-white flex items-center justify-center p-1">
                                    
                                    ${b.coverImg ? `
                                    <img src="${b.coverImg}" 
                                         alt="${b.title}" 
                                         class="w-full h-full object-contain rounded-md" 
                                         loading="lazy" 
                                         onerror="this.src='/assets/books/lucent_gk.jpg';" />
                                    ` : `
                                    <img src="/assets/books/lucent_gk.jpg" alt="${b.title}" class="w-full h-full object-contain" />
                                    `}
                                </a>

                                <h4 class="font-bold text-[11px] sm:text-xs text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${b.shortTitle || b.title}
                                    </a>
                                </h4>

                                <div class="text-[10px] text-neutral-500 mb-2 truncate">
                                    <span>${b.publisher}</span>
                                </div>
                            </div>

                            <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener" 
                               class="w-full flex items-center justify-center gap-1 py-1.5 px-2 rounded-lg bg-amber-400 hover:bg-amber-500 active:scale-95 text-neutral-950 font-bold text-[10px] sm:text-[11px] transition-all text-center shadow-2xs">
                                <span>Buy on Amazon</span> &rarr;
                            </a>
                        </div>
                    `;
                }).join('')}
            </div>

            <div class="mt-3 pt-2.5 border-t border-neutral-100 flex items-center justify-between text-[10px] text-neutral-400">
                <span>As an Amazon Associate, RozgarOne earns from qualifying purchases.</span>
                <span class="font-mono">Tag: ${AMAZON_TAG}</span>
            </div>
        `;

        const linksTable = findOfficialLinksTable();
        if (linksTable) {
            const container = linksTable.closest('section') || linksTable.parentElement;
            if (container && container.parentNode) {
                // Insert directly BELOW the Official Verification Links table
                container.parentNode.insertBefore(section, container.nextSibling);
                return;
            }
        }

        const postArticle = document.querySelector('article') || document.querySelector('.prose') || document.getElementById('postContent') || document.querySelector('main');
        if (postArticle) {
            postArticle.appendChild(section);
        } else {
            document.body.appendChild(section);
        }
    }

    // -------------------------------------------------------------
    // SECTION 3: EXAM-DAY STATIONERY KIT (Clean White & Compact 2-Col Grid)
    // -------------------------------------------------------------
    function injectPreLinksStationeryKitPromo() {
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarStationeryKitPromo')) return;

        const linksTable = findOfficialLinksTable();
        const anchorNode = linksTable ? (linksTable.closest('section') || linksTable.parentElement) : null;

        const section = document.createElement('section');
        section.id = 'rozgarStationeryKitPromo';
        section.className = 'my-6 bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs';

        section.innerHTML = `
            <div class="flex items-center justify-between pb-3 mb-3.5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center font-bold text-sm shrink-0">📝</span>
                    <div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 tracking-tight">
                            Exam Stationery, Registers &amp; Rough Work Slates
                        </h3>
                        <p class="text-[11px] text-neutral-500">Fast Amazon Delivery &bull; Verified Student Packs</p>
                    </div>
                </div>
                <a href="/marketplace" class="text-xs font-bold text-blue-600 hover:text-blue-700 hover:underline flex items-center gap-1 shrink-0">
                    <span>Store</span> &rarr;
                </a>
            </div>

            <!-- Compact 2-col on mobile, 4-col on desktop -->
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-2.5 sm:gap-3.5">
                ${STATIONERY_KIT.map(item => {
                    const buyUrl = getProductUrl(item.asin);
                    return `
                        <div class="bg-neutral-50/70 hover:bg-white border border-neutral-200/90 hover:border-neutral-300 rounded-xl p-2.5 sm:p-3 flex flex-col justify-between transition-all group hover:shadow-xs">
                            <div>
                                <div class="flex items-center justify-between gap-1 mb-1.5">
                                    <span class="text-[9px] font-black uppercase tracking-wider px-1.5 py-0.5 rounded bg-neutral-200/70 text-neutral-700 font-mono">
                                        ${item.badge}
                                    </span>
                                    <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.2 rounded font-mono">
                                        ${item.discount}
                                    </span>
                                </div>

                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block aspect-square max-h-24 sm:max-h-32 w-full mx-auto mb-2 rounded-lg overflow-hidden bg-white border border-neutral-200/60 p-1.5 flex items-center justify-center">
                                    <img src="${item.image}" 
                                         alt="${item.title}" 
                                         class="w-full h-full object-contain group-hover:scale-105 transition-transform" 
                                         loading="lazy" />
                                </a>

                                <h4 class="font-bold text-[11px] sm:text-xs text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${item.shortTitle}
                                    </a>
                                </h4>

                                <p class="text-[10px] text-neutral-500 truncate mb-1.5 hidden sm:block">
                                    ${item.features}
                                </p>

                                <div class="flex items-baseline gap-1.5 mb-2">
                                    <span class="text-xs sm:text-sm font-black text-neutral-900 font-mono">${item.price}</span>
                                    <span class="text-[10px] text-neutral-400 line-through font-mono">${item.originalPrice}</span>
                                </div>
                            </div>

                            <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                               class="w-full flex items-center justify-center gap-1 py-1.5 px-2 rounded-lg bg-amber-400 hover:bg-amber-500 active:scale-95 text-neutral-950 font-bold text-[10px] sm:text-[11px] transition-all text-center shadow-2xs">
                                <span>Buy on Amazon</span> &rarr;
                            </a>
                        </div>
                    `;
                }).join('')}
            </div>
        `;

        const booksSection = document.getElementById('rozgarAffiliateBooksPromo');
        if (booksSection && booksSection.parentNode) {
            booksSection.parentNode.insertBefore(section, booksSection.nextSibling);
        } else if (anchorNode && anchorNode.parentNode) {
            anchorNode.parentNode.insertBefore(section, anchorNode.nextSibling);
        } else {
            const main = document.querySelector('main') || document.body;
            main.appendChild(section);
        }
    }

    // -------------------------------------------------------------
    // SECTION 4: LISTING PAGES PROMO (Clean White Minimalist)
    // -------------------------------------------------------------
    function injectListingPagePromo() {
        if (window.location.pathname.includes('/posts/')) return;
        if (window.location.pathname.includes('/marketplace')) return;
        if (document.getElementById('rozgarListingMarketplacePromo')) return;

        const main = document.querySelector('main');
        if (!main) return;

        const targetNode = main.querySelector('.p-4.bg-slate-50') || 
                           main.querySelector('.p-4') || 
                           main.firstElementChild;

        const promo = document.createElement('div');
        promo.id = 'rozgarListingMarketplacePromo';
        promo.className = 'mb-6 bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs';

        promo.innerHTML = `
            <div class="flex items-center justify-between pb-3 mb-3.5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-7 h-7 rounded-lg bg-amber-50 text-amber-600 flex items-center justify-center font-bold text-sm shrink-0">🛍️</span>
                    <div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 tracking-tight">
                            RozgarOne Student Store &bull; 100+ Exam Books &amp; Study Tech
                        </h3>
                        <p class="text-[11px] text-neutral-500">Verified Direct Amazon India Delivery &bull; Pay on Delivery</p>
                    </div>
                </div>
                <a href="/marketplace" class="text-xs font-bold text-blue-600 hover:text-blue-700 hover:underline flex items-center gap-1 shrink-0">
                    <span>Explore 100+ Products</span> &rarr;
                </a>
            </div>

            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
                <a href="${getProductUrl('B09N3ZNHTY')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-neutral-50 hover:bg-neutral-100/80 border border-neutral-200/80 rounded-xl p-2 transition-all flex items-center gap-2">
                    <img src="/assets/store/boat_airdopes_141.jpg" alt="boAt 141" class="w-10 h-10 object-contain rounded-lg bg-white p-1 shrink-0 border border-neutral-200/50" />
                    <div class="min-w-0">
                        <span class="text-[10px] font-bold text-neutral-900 block truncate">boAt 141 ANC</span>
                        <span class="text-[10px] font-black text-neutral-900 font-mono">₹1,299 <span class="text-emerald-700 font-normal">68% off</span></span>
                    </div>
                </a>

                <a href="${getProductUrl('9371860340')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-neutral-50 hover:bg-neutral-100/80 border border-neutral-200/80 rounded-xl p-2 transition-all flex items-center gap-2">
                    <img src="/assets/books/kiran_ssc_math.jpg" alt="Kiran Math" class="w-10 h-10 object-contain rounded-lg bg-white p-0.5 shrink-0 border border-neutral-200/50" />
                    <div class="min-w-0">
                        <span class="text-[10px] font-bold text-neutral-900 block truncate">Kiran SSC Math</span>
                        <span class="text-[10px] font-black text-neutral-900 font-mono">₹540 <span class="text-emerald-700 font-normal">38% off</span></span>
                    </div>
                </a>

                <a href="${getProductUrl('B0DGQDZBT4')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-neutral-50 hover:bg-neutral-100/80 border border-neutral-200/80 rounded-xl p-2 transition-all flex items-center gap-2">
                    <img src="/assets/store/classmate_notebooks.jpg" alt="Classmate Registers" class="w-10 h-10 object-contain rounded-lg bg-white p-1 shrink-0 border border-neutral-200/50" />
                    <div class="min-w-0">
                        <span class="text-[10px] font-bold text-neutral-900 block truncate">Classmate 6 Reg</span>
                        <span class="text-[10px] font-black text-neutral-900 font-mono">₹480 <span class="text-emerald-700 font-normal">25% off</span></span>
                    </div>
                </a>

                <a href="${getProductUrl('9389986443')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-neutral-50 hover:bg-neutral-100/80 border border-neutral-200/80 rounded-xl p-2 transition-all flex items-center gap-2">
                    <img src="/assets/store/hauser_xo_pens.jpg" alt="Hauser XO Pens" class="w-10 h-10 object-contain rounded-lg bg-white p-1 shrink-0 border border-neutral-200/50" />
                    <div class="min-w-0">
                        <span class="text-[10px] font-bold text-neutral-900 block truncate">Hauser 50 Pens</span>
                        <span class="text-[10px] font-black text-neutral-900 font-mono">₹299 <span class="text-emerald-700 font-normal">40% off</span></span>
                    </div>
                </a>
            </div>
        `;

        if (targetNode && targetNode.nextSibling) {
            main.insertBefore(promo, targetNode.nextSibling);
        } else {
            main.insertBefore(promo, main.firstChild);
        }
    }

    // Run all promos
    function runAllPromotions() {
        if (window.location.pathname.includes('/posts/')) {
            injectMidPostEarbudsPromo();
            injectRecommendedBooks();
            injectPreLinksStationeryKitPromo();
        } else {
            injectListingPagePromo();
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', runAllPromotions);
    } else {
        runAllPromotions();
    }
})();
