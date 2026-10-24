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
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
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
                    title: "Rakesh Yadav Quick Math & Formula Class Notes (Arithmetic + Advance)",
                    shortTitle: "RAKESH YADAV ADVANCE MATH",
                    publisher: "Rakesh Yadav Publication",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SHORTCUT TRICKS",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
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
                    title: "Speedy Railway Samanya Vigyan (General Science 2026 Edition)",
                    shortTitle: "SPEEDY RAILWAY SCIENCE SPECIAL",
                    publisher: "Speedy Publication",
                    rating: "4.8 ★ (16,000+ reviews)",
                    badge: "SCIENCE SPECIAL",
                    discount: "40% OFF",
                    asin: "B0GYF6J7QF",
                    coverImg: "/assets/books/speedy_railway.jpg",
                    gradient: ["#0f766e", "#134e4a"]
                },
                {
                    title: "Kiran RRB NTPC & Group D Mathematics Chapterwise Solved Papers",
                    shortTitle: "KIRAN RAILWAY MATH SOLVED",
                    publisher: "Kiran Institute Experts",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "CBT SOLVED MCQS",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
                },
                {
                    title: "Lucent's Railway General Knowledge (Comprehensive Theory & Facts)",
                    shortTitle: "LUCENT RAILWAY GK SPECIAL",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "TOP CHOICE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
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
                    shortTitle: "ARIHANT TEACHER SUCCESS MASTER",
                    publisher: "Arihant Publications",
                    rating: "4.8 ★ (18,500+ reviews)",
                    badge: "TGT / PGT GUIDE",
                    discount: "35% OFF",
                    asin: "9362257629",
                    coverImg: "/assets/books/arihant_haryana.jpg",
                    gradient: ["#047857", "#064e3b"]
                },
                {
                    title: "Kiran BPSC Teacher, UP TGT & CTET Solved Question Papers",
                    shortTitle: "KIRAN TEACHING SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "PRACTICE WORKBOOK",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
                },
                {
                    title: "Neetu Singh English & Hindi Language Pedagogy for Teaching Competitions",
                    shortTitle: "ENGLISH FOR TEACHERS (NEETU SINGH)",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "LANGUAGE MASTERY",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"]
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
                    coverImg: "/assets/books/ram_singh_army.jpg",
                    gradient: ["#4d7c0f", "#14532d"]
                },
                {
                    title: "Kiran Paramilitary, BSF & Defense Constable Chapterwise Solved Papers",
                    shortTitle: "KIRAN DEFENSE SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "SOLVED PAPERS",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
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
                    title: "Aditya Publication Vastunishth Samanya Hindi (Police Constable & SI Special)",
                    shortTitle: "ADITYA SAMANYA HINDI",
                    publisher: "Aditya Publication",
                    rating: "4.9 ★ (29,000+ reviews)",
                    badge: "POLICE HINDI #1",
                    discount: "35% OFF",
                    asin: "9362257629",
                    coverImg: "/assets/books/arihant_haryana.jpg",
                    gradient: ["#047857", "#064e3b"]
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
                    title: "Kiran Police Constable & SI All Shifts Chapterwise Solved Papers",
                    shortTitle: "KIRAN POLICE SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "ALL SHIFTS SOLVED",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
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
                    title: "Kiran & Adda247 Reasoning & Quantitative Aptitude for Banking & LIC",
                    shortTitle: "BANKING QUANT & REASONING",
                    publisher: "Banking Exam Expert Team",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "BANK ASPIRANT #1",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"]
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
                    title: "Rakesh Yadav Fast Arithmetic & Data Interpretation Class Notes",
                    shortTitle: "RAKESH YADAV ARITHMETIC",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SPEED CALCULATION",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"]
                },
                {
                    title: "Lucent's Banking & Financial Awareness 2026 (Economy & Current Affairs)",
                    shortTitle: "BANKING & GENERAL AWARENESS",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "FINANCIAL GK",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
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
                    asin: "9364447670",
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
                    asin: "9364447670",
                    coverImg: "/assets/books/laxmikanth_polity.jpg",
                    gradient: ["#7c2d12", "#431407"]
                },
                {
                    title: "Lucent's General Studies & Prelims Factbook 2026 Edition",
                    shortTitle: "LUCENT PRELIMS FACTBOOK",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "PRELIMS FACTBOOK",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"]
                },
                {
                    title: "Kiran Chapterwise 25 Years Solved Question Papers for Civil Services",
                    shortTitle: "KIRAN UPSC SOLVED PAPERS",
                    publisher: "Kiran Institute Experts",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "PREVIOUS YEARS",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#6b21a8", "#3b0764"]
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
    // MARKETPLACE PROMOTIONS DATA FOR IN-BETWEEN SECTIONS
    // -------------------------------------------------------------
    const STUDY_EARBUDS = [
        {
            title: "boAt Airdopes 141 ANC TWS Earbuds (32dB Active Noise Cancellation, 42H Battery)",
            shortTitle: "boAt Airdopes 141 ANC",
            badge: "#1 BESTSELLER AUDIO",
            rating: "4.8 ★ (1,45,000+ reviews)",
            price: "₹1,299",
            originalPrice: "₹3,990",
            discount: "68% OFF",
            features: "32dB ANC • 42H Battery • ENx Quad Mic",
            asin: "B09N3ZNHTY",
            image: "/assets/store/boat_airdopes_141.jpg"
        },
        {
            title: "Noise Buds VS104 Truly Wireless (45H Playtime, Quad Mic ENC, Instacharge)",
            shortTitle: "Noise Buds VS104",
            badge: "TOP CLASSROOM CHOICE",
            rating: "4.7 ★ (85,000+ reviews)",
            price: "₹1,099",
            originalPrice: "₹2,999",
            discount: "62% OFF",
            features: "45H Playtime • Instacharge 10m=200m • Quad Mic",
            asin: "B0GWDB5JTG",
            image: "/assets/store/noise_buds_vs104.jpg"
        },
        {
            title: "Boult Audio Z40 TWS (60H Battery Life, Zen Environmental Noise Cancellation)",
            shortTitle: "Boult Audio Z40",
            badge: "60H LONGEST BATTERY",
            rating: "4.8 ★ (1,10,000+ reviews)",
            price: "₹1,199",
            originalPrice: "₹3,999",
            discount: "70% OFF",
            features: "60 Hours Playtime • Zen Dual Mic • IPX5",
            asin: "B0GKXZZ5N8",
            image: "/assets/store/boult_audio_z40.jpg"
        },
        {
            title: "boAt Airdopes 131 (Dual Mic AI Clear Call, 38H Playtime, 12.4mm Driver)",
            shortTitle: "boAt Airdopes 131",
            badge: "ONEPLUS AUDIO",
            rating: "4.9 ★ (72,000+ reviews)",
            price: "₹1,799",
            originalPrice: "₹2,299",
            discount: "22% OFF",
            features: "60H Playback • ASAP Charge • 13mm Drivers",
            asin: "B086PKMZ21",
            image: "/assets/store/oneplus_nord_buds.jpg"
        }
    ];

    const STATIONERY_KIT = [
        {
            title: "Classmate Pulse A4 Long Notebooks (Set of 6, Ruled / Spiral, 300 Pages)",
            shortTitle: "Classmate A4 Registers (Set of 6)",
            badge: "#1 STUDENT REGISTERS",
            rating: "4.8 ★ (34,000+ reviews)",
            price: "₹480",
            originalPrice: "₹640",
            discount: "25% OFF",
            features: "6 Large Registers • Smooth 70 GSM Paper",
            asin: "B0DGQDZBT4",
            image: "/assets/store/classmate_notebooks.jpg"
        },
        {
            title: "Hauser XO 0.6mm Extra Dark Ball Pens (Pack of 50 Smooth Flow Pens)",
            shortTitle: "Hauser XO Smooth Pens (Pack of 50)",
            badge: "EXAM HALL ESSENTIAL",
            rating: "4.7 ★ (28,000+ reviews)",
            price: "₹299",
            originalPrice: "₹500",
            discount: "40% OFF",
            features: "50 Pens Bucket • Ultra Smooth German Ink",
            asin: "9389986443",
            image: "/assets/store/hauser_xo_pens.jpg"
        },
        {
            title: "Portronics Ruffpad 8.5 Inch LCD Writing Slate (Paperless Rough Work)",
            shortTitle: "Portronics Ruffpad 8.5\" LCD Slate",
            badge: "PAPERLESS MATH WORK",
            rating: "4.8 ★ (42,000+ reviews)",
            price: "₹299",
            originalPrice: "₹899",
            discount: "67% OFF",
            features: "Instant Clear Button • Save Rough Paper",
            asin: "9389986451",
            image: "/assets/store/portronics_ruffpad.jpg"
        },
        {
            title: "Classmate Long Exercise Notebooks (Pack of 6) (3 Color Modes, Flexible Gooseneck)",
            shortTitle: "Classmate Exercise Books (6-Pack)",
            badge: "DAILY ROUGH REGISTERS",
            rating: "4.7 ★ (19,000+ reviews)",
            price: "₹360",
            originalPrice: "₹450",
            discount: "20% OFF",
            features: "Eco-friendly Chlorine-Free Paper • 240 Pages",
            asin: "B00LZLPDGE",
            image: "/assets/store/classmate_notebooks.jpg"
        }
    ];

    // -------------------------------------------------------------
    // HELPER: FIND OFFICIAL LINKS TABLE
    // -------------------------------------------------------------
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
    // SECTION 1: MID-POST TWS EARBUDS DEAL BANNER
    // Injected immediately after Dates / Fees / Age Grid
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
        section.className = 'my-8 bg-gradient-to-br from-indigo-950 via-slate-900 to-slate-950 text-white border-2 border-indigo-500/50 rounded-3xl p-5 sm:p-7 shadow-2xl relative overflow-hidden';

        section.innerHTML = `
            <!-- Header Strip -->
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-indigo-500 text-white flex items-center justify-center font-black text-xl shadow-lg shrink-0">
                        🎧
                    </div>
                    <div>
                        <div class="flex items-center gap-2 flex-wrap">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-indigo-500 text-white px-2.5 py-0.5 rounded font-mono shadow-sm">STUDY FOCUS TECH</span>
                            <span class="text-[11px] font-bold text-amber-400">Up to 70% OFF &bull; Active Noise Cancellation</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-white tracking-tight mt-0.5">
                            Best Wireless Study Earbuds for Online Classes &amp; Mock Tests
                        </h3>
                    </div>
                </div>
                <div class="flex items-center gap-2 shrink-0">
                    <a href="/marketplace" class="bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold px-3.5 py-2 rounded-xl transition-all flex items-center gap-1 shadow-sm">
                        <span>🛍️ Visit Store</span> &rarr;
                    </a>
                </div>
            </div>

            <!-- Product Cards Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
                ${STUDY_EARBUDS.map(item => {
                    const buyUrl = getProductUrl(item.asin);
                    return `
                        <div class="bg-slate-900/90 border border-slate-800 hover:border-indigo-400 rounded-2xl p-4 flex flex-col justify-between hover:shadow-2xl transition-all group hover:-translate-y-1">
                            <div>
                                <div class="flex items-center justify-between gap-2 mb-2.5">
                                    <span class="text-[9px] font-black uppercase tracking-wider px-2 py-0.5 rounded bg-indigo-400/20 text-indigo-300 font-mono border border-indigo-400/30">
                                        ${item.badge}
                                    </span>
                                    <span class="text-[10px] font-black text-emerald-400 bg-emerald-950/60 border border-emerald-500/30 px-2 py-0.5 rounded font-mono">
                                        ${item.discount}
                                    </span>
                                </div>

                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block relative aspect-square max-h-40 w-full mx-auto mb-3 rounded-xl overflow-hidden shadow-lg border border-slate-700/80 group-hover:scale-105 group-hover:border-indigo-400 transition-all bg-white flex items-center justify-center p-2">
                                    <img src="${item.image}" 
                                         alt="${item.title}" 
                                         class="w-full h-full object-contain" 
                                         loading="lazy" />
                                </a>

                                <h4 class="font-bold text-xs sm:text-sm text-slate-100 group-hover:text-indigo-300 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${item.title}
                                    </a>
                                </h4>

                                <p class="text-[10px] text-slate-400 mb-2 truncate">
                                    ⚡ ${item.features}
                                </p>

                                <div class="flex items-baseline gap-2 mb-2">
                                    <span class="text-base font-black text-white font-mono">${item.price}</span>
                                    <span class="text-xs text-slate-500 line-through font-mono">${item.originalPrice}</span>
                                    <span class="text-[10px] text-amber-300 ml-auto font-bold">${item.rating}</span>
                                </div>
                            </div>

                            <div class="mt-2 pt-2.5 border-t border-slate-800">
                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="w-full flex items-center justify-center gap-1.5 py-2 px-3 rounded-xl bg-gradient-to-r from-indigo-500 to-blue-600 hover:from-indigo-400 hover:to-blue-500 text-white font-black text-xs shadow-md shadow-indigo-500/20 active:scale-95 transition-all text-center">
                                    <svg class="w-3.5 h-3.5 fill-current shrink-0" viewBox="0 0 24 24"><path d="M15.93 17.09c-2.82 2.08-6.9 3.19-10.45 3.19-4.94 0-9.4-2.14-12.82-5.71-.27-.28-.05-.65.31-.44 4.09 2.37 9.04 3.79 14.15 3.79 3.15 0 6.64-.63 9.87-1.95.49-.2.9.36.44.71l-1.5 1.41zm1.25-1.97c-.36-.46-2.37-.22-3.28-.11-.28.03-.32-.2-.07-.38 1.63-1.14 4.31-.81 4.62-.42.31.38-.08 3.08-1.63 4.34-.24.2-.43.09-.3-.17.43-.88 1.02-2.8 1.02-2.8l-.36-.46z"/></svg>
                                    <span>Buy on Amazon</span>
                                </a>
                            </div>
                        </div>
                    `;
                }).join('')}
            </div>

            <!-- Footer Strip -->
            <div class="mt-4 pt-3 border-t border-slate-800/80 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-400 gap-2">
                <span class="flex items-center gap-1.5">
                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
                    Amazon Prime Delivery &bull; 100% Original Products &bull; Pay on Delivery Available
                </span>
                <span class="text-[10px] font-mono text-slate-500">
                    Tag: ${AMAZON_TAG}
                </span>
            </div>
        `;

        datesGrid.parentNode.insertBefore(section, datesGrid.nextSibling);
    }

    // -------------------------------------------------------------
    // SECTION 2: EXAM-MATCHED BOOKS RECOMMENDATION WIDGET
    // Injected immediately before the Official Links Table
    // -------------------------------------------------------------
    function injectRecommendedBooks() {
        if (!window.location.pathname.includes('/posts/')) return;
        
        const existing = document.getElementById('rozgarAmazonBooksWidget');
        if (existing) existing.remove();

        const catKey = detectExamCategory();
        const data = EXAM_BOOKS_DB[catKey] || EXAM_BOOKS_DB.general;

        const section = document.createElement('section');
        section.id = 'rozgarAmazonBooksWidget';
        section.className = 'my-8 bg-gradient-to-br from-amber-500/5 via-slate-900 to-indigo-950/40 text-white border-2 border-amber-400/60 rounded-3xl p-5 sm:p-7 shadow-2xl relative overflow-hidden';

        section.innerHTML = `
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-amber-400 text-slate-950 flex items-center justify-center font-black text-xl shadow-lg shrink-0">
                        📚
                    </div>
                    <div>
                        <div class="flex items-center gap-2 flex-wrap">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2.5 py-0.5 rounded font-mono shadow-sm">${data.tagLabel}</span>
                            <span class="text-[11px] font-bold text-amber-400">Direct Amazon Delivery &bull; 2026 Edition</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-white tracking-tight mt-0.5">
                            ${data.headerTitle}
                        </h3>
                    </div>
                </div>
                <div class="flex items-center gap-2 shrink-0">
                    <a href="/marketplace" class="bg-amber-400 hover:bg-amber-300 text-slate-950 text-xs font-black px-3.5 py-2 rounded-xl transition-all flex items-center gap-1 shadow-sm">
                        <span>🛍️ View All 50+ Books</span> &rarr;
                    </a>
                </div>
            </div>

            <!-- Books Cards Grid with Real Cover Photos & CSS 3D Fallback -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
                ${data.books.map(b => {
                    const directUrl = getProductUrl(b.asin);
                    return `
                        <div class="bg-slate-900 border border-slate-800 hover:border-amber-400 rounded-2xl p-4 flex flex-col justify-between hover:shadow-2xl transition-all group hover:-translate-y-1">
                            <div>
                                <!-- Top Badges -->
                                <div class="flex items-center justify-between gap-2 mb-3">
                                    <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded bg-amber-400/20 text-amber-300 font-mono border border-amber-400/30">
                                        ${b.badge}
                                    </span>
                                    <span class="text-[11px] font-black text-emerald-400 bg-emerald-950/60 border border-emerald-500/30 px-2 py-0.5 rounded">
                                        ${b.discount}
                                    </span>
                                </div>

                                <!-- REAL BOOK COVER THUMBNAIL (With CSS 3D Fallback) -->
                                <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block relative aspect-[3/4] max-h-56 w-full mx-auto mb-3.5 rounded-xl overflow-hidden shadow-xl border border-slate-700/80 group-hover:scale-105 group-hover:border-amber-400 transition-all bg-slate-950 flex items-center justify-center">
                                    
                                    ${b.coverImg ? `
                                    <img src="${b.coverImg}" 
                                         alt="${b.title}" 
                                         class="w-full h-full object-cover rounded-xl" 
                                         loading="lazy" 
                                         onerror="this.style.display='none'; if(this.nextElementSibling) this.nextElementSibling.style.display='flex';" />
                                    ` : ''}

                                    <!-- CSS 3D Fallback -->
                                    <div class="w-full h-full flex flex-col justify-between p-3.5 text-center text-white select-none rounded-xl"
                                         style="${b.coverImg ? 'display:none;' : 'display:flex;'} background: linear-gradient(135deg, ${b.gradient[0]}, ${b.gradient[1]});">
                                        
                                        <div class="absolute left-0 top-0 bottom-0 w-3 bg-black/40 border-r border-white/20"></div>

                                        <div class="ml-2 inline-block px-2 py-0.5 rounded bg-amber-400 text-slate-950 text-[9px] font-black uppercase tracking-wider shadow">
                                            ${b.badge}
                                        </div>

                                        <div class="ml-2 my-auto">
                                            <span class="block text-[9px] font-bold text-amber-300 uppercase tracking-widest leading-none mb-1">2026 EDITION</span>
                                            <h5 class="text-xs sm:text-sm font-black text-white leading-snug drop-shadow-sm line-clamp-3">${b.shortTitle}</h5>
                                        </div>

                                        <div class="ml-2 border-t border-white/20 pt-1.5 flex items-center justify-between text-[10px] text-slate-200">
                                            <span class="font-bold text-amber-300">★ 4.9 RATED</span>
                                            <span class="font-mono text-emerald-300">${b.discount}</span>
                                        </div>
                                    </div>
                                </a>

                                <h4 class="font-bold text-sm text-slate-100 group-hover:text-amber-400 transition-colors line-clamp-2 leading-snug mb-1.5">
                                    <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${b.title}
                                    </a>
                                </h4>

                                <div class="text-[11px] text-slate-400 flex items-center gap-1.5 mb-2">
                                    <span>${b.publisher}</span>
                                    <span>&bull;</span>
                                    <span class="text-amber-300 font-semibold">${b.rating}</span>
                                </div>
                            </div>

                            <div class="mt-3 pt-3 border-t border-slate-800">
                                <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="w-full flex items-center justify-center gap-2 py-2.5 px-3 rounded-xl bg-gradient-to-r from-amber-400 to-yellow-500 hover:from-amber-300 hover:to-yellow-400 text-slate-950 font-black text-xs shadow-lg shadow-amber-400/20 active:scale-95 transition-all text-center">
                                    <svg class="w-4 h-4 fill-current shrink-0" viewBox="0 0 24 24">
                                        <path d="M15.93 17.09c-2.82 2.08-6.9 3.19-10.45 3.19-4.94 0-9.4-2.14-12.82-5.71-.27-.28-.05-.65.31-.44 4.09 2.37 9.04 3.79 14.15 3.79 3.15 0 6.64-.63 9.87-1.95.49-.2.9.36.44.71l-1.5 1.41zm1.25-1.97c-.36-.46-2.37-.22-3.28-.11-.28.03-.32-.2-.07-.38 1.63-1.14 4.31-.81 4.62-.42.31.38-.08 3.08-1.63 4.34-.24.2-.43.09-.3-.17.43-.88 1.02-2.8 1.02-2.8l-.36-.46z"/>
                                    </svg>
                                    <span>Buy This Book on Amazon</span>
                                </a>
                                <p class="text-[10px] text-slate-400 text-center mt-1.5 flex items-center justify-center gap-1">
                                    <svg class="w-3 h-3 text-emerald-400 shrink-0" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path></svg>
                                    <span>Direct Product &bull; Pay on Delivery</span>
                                </p>
                            </div>
                        </div>
                    `;
                }).join('')}
            </div>

            <!-- Amazon Associates Compliance Disclosure -->
            <div class="mt-5 pt-3.5 border-t border-slate-800/80 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-400 gap-2">
                <span class="flex items-center gap-1.5">
                    <span class="w-1.5 h-1.5 rounded-full bg-amber-400"></span>
                    As an Amazon Associate, RozgarOne earns from qualifying purchases. Price &amp; stock subject to Amazon.in.
                </span>
                <span class="text-[10px] font-mono text-slate-500">
                    Affiliate Tracking ID: ${AMAZON_TAG} &bull; 100% Genuine Books
                </span>
            </div>
        `;

        // Insert right before the Official Links table / section
        const linksTable = findOfficialLinksTable();
        if (linksTable) {
            const container = linksTable.closest('section') || linksTable.parentElement;
            if (container && container.parentNode) {
                container.parentNode.insertBefore(section, container);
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
    // SECTION 3: EXAM-DAY STATIONERY & STUDY DESK KIT
    // Injected immediately after the Official Links Table
    // -------------------------------------------------------------
    function injectPreLinksStationeryKitPromo() {
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarStationeryKitPromo')) return;

        const linksTable = findOfficialLinksTable();
        const anchorNode = linksTable ? (linksTable.closest('section') || linksTable.parentElement) : null;

        const section = document.createElement('section');
        section.id = 'rozgarStationeryKitPromo';
        section.className = 'my-8 bg-gradient-to-br from-emerald-950 via-slate-900 to-slate-950 text-white border-2 border-emerald-500/50 rounded-3xl p-5 sm:p-7 shadow-2xl relative overflow-hidden';

        section.innerHTML = `
            <!-- Header Strip -->
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-emerald-500 text-slate-950 flex items-center justify-center font-black text-xl shadow-lg shrink-0">
                        📝
                    </div>
                    <div>
                        <div class="flex items-center gap-2 flex-wrap">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-emerald-400 text-slate-950 px-2.5 py-0.5 rounded font-mono shadow-sm">EXAM DAY &amp; STUDY ESSENTIALS</span>
                            <span class="text-[11px] font-bold text-emerald-300">Fast Amazon Delivery &bull; Verified Student Packs</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-white tracking-tight mt-0.5">
                            Registers, Smooth Flow Pens &amp; Calculation Slates for Exam Prep
                        </h3>
                    </div>
                </div>
                <div class="flex items-center gap-2 shrink-0">
                    <a href="/marketplace" class="bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-black px-3.5 py-2 rounded-xl transition-all flex items-center gap-1 shadow-sm">
                        <span>🛍️ Visit Student Store</span> &rarr;
                    </a>
                </div>
            </div>

            <!-- Product Cards Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
                ${STATIONERY_KIT.map(item => {
                    const buyUrl = getProductUrl(item.asin);
                    return `
                        <div class="bg-slate-900/90 border border-slate-800 hover:border-emerald-400 rounded-2xl p-4 flex flex-col justify-between hover:shadow-2xl transition-all group hover:-translate-y-1">
                            <div>
                                <div class="flex items-center justify-between gap-2 mb-2.5">
                                    <span class="text-[9px] font-black uppercase tracking-wider px-2 py-0.5 rounded bg-emerald-400/20 text-emerald-300 font-mono border border-emerald-400/30">
                                        ${item.badge}
                                    </span>
                                    <span class="text-[10px] font-black text-emerald-400 bg-emerald-950/60 border border-emerald-500/30 px-2 py-0.5 rounded font-mono">
                                        ${item.discount}
                                    </span>
                                </div>

                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block relative aspect-square max-h-40 w-full mx-auto mb-3 rounded-xl overflow-hidden shadow-lg border border-slate-700/80 group-hover:scale-105 group-hover:border-emerald-400 transition-all bg-white flex items-center justify-center p-2">
                                    <img src="${item.image}" 
                                         alt="${item.title}" 
                                         class="w-full h-full object-contain" 
                                         loading="lazy" />
                                </a>

                                <h4 class="font-bold text-xs sm:text-sm text-slate-100 group-hover:text-emerald-300 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${item.title}
                                    </a>
                                </h4>

                                <p class="text-[10px] text-slate-400 mb-2 truncate">
                                    📦 ${item.features}
                                </p>

                                <div class="flex items-baseline gap-2 mb-2">
                                    <span class="text-base font-black text-white font-mono">${item.price}</span>
                                    <span class="text-xs text-slate-500 line-through font-mono">${item.originalPrice}</span>
                                    <span class="text-[10px] text-amber-300 ml-auto font-bold">${item.rating}</span>
                                </div>
                            </div>

                            <div class="mt-2 pt-2.5 border-t border-slate-800">
                                <a href="${buyUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="w-full flex items-center justify-center gap-1.5 py-2 px-3 rounded-xl bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-slate-950 font-black text-xs shadow-md shadow-emerald-500/20 active:scale-95 transition-all text-center">
                                    <svg class="w-3.5 h-3.5 fill-current shrink-0" viewBox="0 0 24 24"><path d="M15.93 17.09c-2.82 2.08-6.9 3.19-10.45 3.19-4.94 0-9.4-2.14-12.82-5.71-.27-.28-.05-.65.31-.44 4.09 2.37 9.04 3.79 14.15 3.79 3.15 0 6.64-.63 9.87-1.95.49-.2.9.36.44.71l-1.5 1.41zm1.25-1.97c-.36-.46-2.37-.22-3.28-.11-.28.03-.32-.2-.07-.38 1.63-1.14 4.31-.81 4.62-.42.31.38-.08 3.08-1.63 4.34-.24.2-.43.09-.3-.17.43-.88 1.02-2.8 1.02-2.8l-.36-.46z"/></svg>
                                    <span>Buy on Amazon</span>
                                </a>
                            </div>
                        </div>
                    `;
                }).join('')}
            </div>

            <!-- Footer Strip -->
            <div class="mt-4 pt-3 border-t border-slate-800/80 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-400 gap-2">
                <span class="flex items-center gap-1.5">
                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
                    Direct Amazon Delivery &bull; Pay on Delivery &bull; Easy Returns
                </span>
                <span class="text-[10px] font-mono text-slate-500">
                    Tag: ${AMAZON_TAG}
                </span>
            </div>
        `;

        if (anchorNode && anchorNode.parentNode) {
            anchorNode.parentNode.insertBefore(section, anchorNode.nextSibling);
        } else {
            const main = document.querySelector('main') || document.body;
            main.appendChild(section);
        }
    }

    // -------------------------------------------------------------
    // SECTION 4: LISTING PAGES PROMOTIONAL BANNER
    // Runs on category listing pages (latest-jobs, admit-card, results, etc.)
    // -------------------------------------------------------------
    function injectListingPagePromo() {
        if (window.location.pathname.includes('/posts/')) return;
        if (window.location.pathname.includes('/marketplace')) return;
        if (document.getElementById('rozgarListingMarketplacePromo')) return;

        const main = document.querySelector('main');
        if (!main) return;

        // Find injection point after header / advisory
        const targetNode = main.querySelector('.p-4.bg-slate-50') || 
                           main.querySelector('.p-4') || 
                           main.firstElementChild;

        const promo = document.createElement('div');
        promo.id = 'rozgarListingMarketplacePromo';
        promo.className = 'mb-8 bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 border-2 border-indigo-500/40 rounded-3xl p-5 text-white shadow-xl relative overflow-hidden';

        promo.innerHTML = `
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 mb-4 border-b border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-amber-400 text-slate-950 flex items-center justify-center font-black text-xl shadow-lg shrink-0">
                        🛍️
                    </div>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">STUDENT STORE</span>
                            <span class="text-[11px] font-bold text-amber-300">50+ Exam Books, ANC Earbuds &amp; Stationery</span>
                        </div>
                        <h3 class="text-sm sm:text-base font-black text-white mt-0.5">
                            Exam Preparation Deals &bull; Verified Amazon Prime Best Deals
                        </h3>
                    </div>
                </div>
                <a href="/marketplace" class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-xs shadow-md transition-all self-start md:self-auto shrink-0">
                    <span>Explore Full Marketplace</span> &rarr;
                </a>
            </div>

            <!-- Mini 4-Item Reel -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
                <a href="${getProductUrl('B09N3ZNHTY')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-slate-950/60 hover:bg-slate-800/80 border border-slate-800 hover:border-amber-400/60 rounded-xl p-2.5 transition-all group flex items-center gap-2.5">
                    <img src="/assets/store/boat_airdopes_141.jpg" alt="boAt 141" class="w-11 h-11 object-contain rounded-lg bg-white p-1 shrink-0" />
                    <div class="min-w-0">
                        <span class="text-[9px] font-bold text-amber-400 block truncate">boAt Airdopes 141 ANC</span>
                        <div class="flex items-center gap-1 text-[11px] font-black text-white font-mono">
                            <span>₹1,299</span>
                            <span class="text-[9px] text-emerald-400 font-bold">68% OFF</span>
                        </div>
                    </div>
                </a>

                <a href="${getProductUrl('9371860340')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-slate-950/60 hover:bg-slate-800/80 border border-slate-800 hover:border-amber-400/60 rounded-xl p-2.5 transition-all group flex items-center gap-2.5">
                    <img src="/assets/books/kiran_ssc_math.jpg" alt="Kiran Math" class="w-11 h-11 object-cover rounded-lg bg-slate-900 shrink-0" />
                    <div class="min-w-0">
                        <span class="text-[9px] font-bold text-amber-400 block truncate">Kiran SSC Math 11.5K+</span>
                        <div class="flex items-center gap-1 text-[11px] font-black text-white font-mono">
                            <span>₹540</span>
                            <span class="text-[9px] text-emerald-400 font-bold">38% OFF</span>
                        </div>
                    </div>
                </a>

                <a href="${getProductUrl('B0DGQDZBT4')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-slate-950/60 hover:bg-slate-800/80 border border-slate-800 hover:border-amber-400/60 rounded-xl p-2.5 transition-all group flex items-center gap-2.5">
                    <img src="/assets/store/classmate_notebooks.jpg" alt="Classmate Registers" class="w-11 h-11 object-contain rounded-lg bg-white p-1 shrink-0" />
                    <div class="min-w-0">
                        <span class="text-[9px] font-bold text-amber-400 block truncate">Classmate 6 Registers</span>
                        <div class="flex items-center gap-1 text-[11px] font-black text-white font-mono">
                            <span>₹480</span>
                            <span class="text-[9px] text-emerald-400 font-bold">25% OFF</span>
                        </div>
                    </div>
                </a>

                <a href="${getProductUrl('9389986443')}" target="_blank" rel="sponsored nofollow noopener" 
                   class="bg-slate-950/60 hover:bg-slate-800/80 border border-slate-800 hover:border-amber-400/60 rounded-xl p-2.5 transition-all group flex items-center gap-2.5">
                    <img src="/assets/store/hauser_xo_pens.jpg" alt="Hauser XO Pens" class="w-11 h-11 object-contain rounded-lg bg-white p-1 shrink-0" />
                    <div class="min-w-0">
                        <span class="text-[9px] font-bold text-amber-400 block truncate">Hauser XO 50 Pens</span>
                        <div class="flex items-center gap-1 text-[11px] font-black text-white font-mono">
                            <span>₹299</span>
                            <span class="text-[9px] text-emerald-400 font-bold">40% OFF</span>
                        </div>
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

    // -------------------------------------------------------------
    // RUN ALL PROMOTIONS (IN-BETWEEN SECTIONS)
    // -------------------------------------------------------------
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
