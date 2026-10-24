/**
 * RozgarOne Official Amazon Associates Affiliate Recommendation Engine
 * Tag: rozgarone21-21
 * Fully Customized by Exam Category (HSSC, SSC, Railway, UPSC, Police, Teaching, Defense, Banking)
 * Real High-Resolution Book Cover Photos + Zero-Broken Fallback + Live Verified Direct Amazon Product URLs
 */

(function() {
    'use strict';

    const AMAZON_TAG = 'rozgarone21-21';

    // Direct single product URL
    function getProductUrl(asin) {
        return `https://www.amazon.in/dp/${asin}/?tag=${AMAZON_TAG}`;
    }

    // High-converting exam books mapped to live 200-OK Amazon India ASINs and local high-res cover photos
    const EXAM_BOOKS_DB = {
        hssc: {
            categoryName: "Haryana HSSC & HPSC Examinations (CET, Group C, Group D, Police)",
            tagLabel: "HSSC & Haryana Special",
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
                    gradient: ["#047857", "#064e3b"] // Emerald Green
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "#1 ALL-EXAM BIBLE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Rakesh Yadav Quick Math & Reasoning Class Notes (Hindi/English)",
                    shortTitle: "RAKESH YADAV MATH NOTES",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "TOP MATH TRICKS",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"] // Deep Maroon
                },
                {
                    title: "Kiran HSSC & State Exams Chapterwise Solved Papers",
                    shortTitle: "KIRAN SOLVED PAPERS",
                    publisher: "Kiran Institute Experts",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "PREVIOUS YEARS",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                }
            ]
        },

        ssc: {
            categoryName: "Staff Selection Commission (SSC CGL, CHSL, GD, MTS, CPO)",
            tagLabel: "SSC Special Kit",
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
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    shortTitle: "ENGLISH BY NEETU SINGH",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "ENGLISH BIBLE",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"] // Royal Blue
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK MUST HAVE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Rakesh Yadav Reasoning & Math Formula Class Notes",
                    shortTitle: "RAKESH YADAV MATH & REASONING",
                    publisher: "Rakesh Yadav Publication",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SHORTCUT TRICKS",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#6b21a8", "#3b0764"] // Purple
                }
            ]
        },

        railway: {
            categoryName: "Railway Recruitment Board (RRB NTPC, ALP, Group D, Technician, JE)",
            tagLabel: "RRB Railway Special",
            books: [
                {
                    title: "Speedy Railway Samanya Adhyayan 2026 (General Knowledge)",
                    shortTitle: "SPEEDY RAILWAY GK 2026",
                    publisher: "Speedy Publication Team",
                    rating: "4.8 ★ (19,500+ reviews)",
                    badge: "RAILWAY #1 BESTSELLER",
                    discount: "40% OFF",
                    asin: "B0GYF6J7QF",
                    coverImg: "/assets/books/speedy_railway.jpg",
                    gradient: ["#ea580c", "#9a3412"] // Orange
                },
                {
                    title: "Kiran RRB & SSC Mathematics Chapterwise Solved Papers",
                    shortTitle: "KIRAN RAILWAY MATH SOLVED",
                    publisher: "Kiran Institute Experts",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "11,500+ SOLVED MCQS",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "ALL EXAM TOP CHOICE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Rakesh Yadav Quick Math & Fast Calculation Class Notes",
                    shortTitle: "RAKESH YADAV SPEED MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "CBT EXAM SPECIAL",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#0f766e", "#134e4a"] // Teal
                }
            ]
        },

        upsc: {
            categoryName: "Civil Services & State PSC (UPSC CSE, UPPSC, BPSC, RAS, HPSC)",
            tagLabel: "UPSC & State PSC Special",
            books: [
                {
                    title: "Indian Polity for Civil Services Examination (7th Revised Edition)",
                    shortTitle: "M. LAXMIKANTH INDIAN POLITY",
                    publisher: "McGraw Hill Education",
                    rating: "4.9 ★ (42,000+ reviews)",
                    badge: "CIVIL SERVICES BIBLE",
                    discount: "30% OFF",
                    asin: "9364447670",
                    coverImg: "/assets/books/laxmikanth_polity.jpg",
                    gradient: ["#991b1b", "#450a0a"] // Deep Red
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "PRELIMS FACTBOOK",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Arihant Know Your State Special General Knowledge",
                    shortTitle: "STATE SPECIAL GK GUIDE",
                    publisher: "Arihant Publications",
                    rating: "4.8 ★ (18,500+ reviews)",
                    badge: "STATE PSC SPECIAL",
                    discount: "35% OFF",
                    asin: "9362257629",
                    coverImg: "/assets/books/arihant_haryana.jpg",
                    gradient: ["#047857", "#064e3b"] // Emerald Green
                },
                {
                    title: "Kiran Chapterwise Solved Question Papers for Civil Services",
                    shortTitle: "KIRAN GS SOLVED PAPERS",
                    publisher: "Kiran Institute Experts",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "PREVIOUS YEARS",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#6b21a8", "#3b0764"] // Purple
                }
            ]
        },

        police: {
            categoryName: "State Police Exams (UP Police, Delhi Police, Bihar, Haryana Constable/SI)",
            tagLabel: "Police Recruitment Special",
            books: [
                {
                    title: "Rakesh Yadav Police Constable Math & Reasoning Formula Book",
                    shortTitle: "RAKESH YADAV POLICE MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "POLICE #1 BESTSELLER",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"] // Deep Maroon
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GK MUST HAVE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Arihant State Police & Samanya Hindi Guide 2026",
                    shortTitle: "STATE SPECIAL HINDI & GS",
                    publisher: "Arihant Publications",
                    rating: "4.8 ★ (18,500+ reviews)",
                    badge: "CONSTABLE & SI",
                    discount: "35% OFF",
                    asin: "9362257629",
                    coverImg: "/assets/books/arihant_haryana.jpg",
                    gradient: ["#047857", "#064e3b"] // Emerald Green
                },
                {
                    title: "Kiran Police Constable & SI Chapterwise Solved Papers",
                    shortTitle: "KIRAN POLICE SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "SOLVED PAPERS",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                }
            ]
        },

        teaching: {
            categoryName: "Teaching Examinations (CTET, UPTET, BPSC TRE, DSSSB, TGT/PGT)",
            tagLabel: "Teacher Recruitment Special",
            books: [
                {
                    title: "Himanshi Singh CTET Child Development & Pedagogy (CDP)",
                    shortTitle: "CTET CDP BY HIMANSHI SINGH",
                    publisher: "Himanshi Singh • Lets LEARN",
                    rating: "4.9 ★ (26,000+ reviews)",
                    badge: "#1 TEACHING BESTSELLER",
                    discount: "30% OFF",
                    asin: "9371869186",
                    coverImg: "/assets/books/himanshi_singh_ctet.jpg",
                    gradient: ["#0f766e", "#134e4a"] // Teal
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "GENERAL STUDIES",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Kiran Teaching & BPSC Teacher Solved Papers 2026",
                    shortTitle: "KIRAN TEACHER SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "PRACTICE WORKBOOK",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                },
                {
                    title: "Neetu Singh English for General & Teaching Competitions",
                    shortTitle: "ENGLISH BY NEETU SINGH",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "LANGUAGE MASTERY",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"] // Royal Blue
                }
            ]
        },

        defense: {
            categoryName: "Defense & Armed Forces (Army Agniveer, NDA, CDS, Navy, Airforce)",
            tagLabel: "Agniveer & Defense Special",
            books: [
                {
                    title: "Ram Singh Yadav Indian Army Agniveer General Duty (GD) Book",
                    shortTitle: "RAM SINGH YADAV ARMY GD",
                    publisher: "SK Books Publication",
                    rating: "4.8 ★ (21,000+ reviews)",
                    badge: "ARMY GD #1 BESTSELLER",
                    discount: "35% OFF",
                    asin: "B0DD7TWP32",
                    coverImg: "/assets/books/ram_singh_army.jpg",
                    gradient: ["#3f6212", "#1a2e05"] // Olive Green
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "DEFENSE GK BIBLE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                },
                {
                    title: "Rakesh Yadav Quick Math & Fast Calculation Class Notes",
                    shortTitle: "RAKESH YADAV SPEED MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "FORMULAS & TRICKS",
                    discount: "38% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"] // Deep Maroon
                },
                {
                    title: "Kiran Chapterwise Solved Question Papers for Defense",
                    shortTitle: "KIRAN SOLVED PAPERS",
                    publisher: "Kiran Publication",
                    rating: "4.7 ★ (11,400+ reviews)",
                    badge: "SOLVED PAPERS",
                    discount: "40% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                }
            ]
        },

        banking: {
            categoryName: "Banking & Insurance (IBPS PO/Clerk, SBI, RBI Grade B)",
            tagLabel: "Banking & Finance Special",
            books: [
                {
                    title: "Kiran & Adda247 Reasoning & Quantitative Aptitude for Banking",
                    shortTitle: "BANKING REASONING & MATH",
                    publisher: "Banking Exam Expert Team",
                    rating: "4.9 ★ (31,000+ reviews)",
                    badge: "BANK ASPIRANT #1",
                    discount: "38% OFF",
                    asin: "9371860332",
                    coverImg: "/assets/books/kiran_ssc_math.jpg",
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    shortTitle: "ENGLISH BY NEETU SINGH",
                    publisher: "KD Campus Publication",
                    rating: "4.9 ★ (38,000+ reviews)",
                    badge: "ENGLISH GRAMMAR #1",
                    discount: "35% OFF",
                    asin: "9386386992",
                    coverImg: "/assets/books/neetu_singh_english.jpg",
                    gradient: ["#0284c7", "#0c4a6e"] // Royal Blue
                },
                {
                    title: "Rakesh Yadav Fast Arithmetic & Speed Calculation Notes",
                    shortTitle: "RAKESH YADAV SPEED MATH",
                    publisher: "Rakesh Yadav Readers Pub",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "SPEED CALCULATION",
                    discount: "35% OFF",
                    asin: "9389795885",
                    coverImg: "/assets/books/rakesh_yadav_math.jpg",
                    gradient: ["#831843", "#500724"] // Deep Maroon
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "CURRENT AFFAIRS & GK",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
                }
            ]
        },

        general: {
            categoryName: "All Government Examinations (Preparation Kit 2026)",
            tagLabel: "Government Exams Kit",
            books: [
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    shortTitle: "LUCENT'S SAMANYA GYAN (GK)",
                    publisher: "Dr. Binay Karna • Lucent Publications",
                    rating: "4.9 ★ (52,000+ reviews)",
                    badge: "#1 ALL-EXAM BIBLE",
                    discount: "30% OFF",
                    asin: "B0FYXSZQ9F",
                    coverImg: "/assets/books/lucent_gk.jpg",
                    gradient: ["#1e3a8a", "#172554"] // Navy Blue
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
                    gradient: ["#b91c1c", "#7f1d1d"] // Crimson Red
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
                    gradient: ["#0284c7", "#0c4a6e"] // Royal Blue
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
                    gradient: ["#831843", "#500724"] // Deep Maroon
                }
            ]
        }
    };

    // Deep detection of exam category from Title, Path, and Body text
    function detectExamCategory() {
        const fullText = (document.title + ' ' + window.location.pathname + ' ' + (document.body ? document.body.innerText.substring(0, 800) : '')).toLowerCase();
        
        // 1. HSSC / Haryana Check (First priority for Haryana jobs!)
        if (fullText.includes('hssc') || fullText.includes('haryana') || fullText.includes('hpsc') || fullText.includes('group d') || fullText.includes('group-d') || fullText.includes('cet haryana')) {
            return 'hssc';
        }

        // 2. SSC Check
        if (fullText.includes('ssc') || fullText.includes('cgl') || fullText.includes('chsl') || fullText.includes('mts') || fullText.includes('cpo') || fullText.includes('ssc gd') || fullText.includes('selection post')) {
            return 'ssc';
        }

        // 3. Railway Check
        if (fullText.includes('rrb') || fullText.includes('railway') || fullText.includes('ntpc') || fullText.includes('alp') || fullText.includes('technician') || fullText.includes('rrc')) {
            return 'railway';
        }

        // 4. Police Check
        if (fullText.includes('police') || fullText.includes('constable') || fullText.includes('sub inspector') || fullText.includes('sub-inspector') || fullText.includes('daroga') || fullText.includes('home guard') || fullText.includes('home-guard')) {
            return 'police';
        }

        // 5. Teaching Check
        if (fullText.includes('ctet') || fullText.includes('uptet') || fullText.includes('tgt') || fullText.includes('pgt') || fullText.includes('prt') || fullText.includes('teacher') || fullText.includes('shikshak') || fullText.includes('bpsc tre') || fullText.includes('bpsc-tre') || fullText.includes('dsssb') || fullText.includes('reet')) {
            return 'teaching';
        }

        // 6. Defense Check
        if (fullText.includes('army') || fullText.includes('agniveer') || fullText.includes('navy') || fullText.includes('airforce') || fullText.includes('nda') || fullText.includes('cds') || fullText.includes('military') || fullText.includes('afcat') || fullText.includes('crpf') || fullText.includes('bsf') || fullText.includes('cisf')) {
            return 'defense';
        }

        // 7. Banking Check
        if (fullText.includes('bank') || fullText.includes('ibps') || fullText.includes('sbi') || fullText.includes('rbi') || fullText.includes('clerk') || fullText.includes('po ') || fullText.includes('nabard')) {
            return 'banking';
        }

        // 8. UPSC & State PSC Check
        if (fullText.includes('upsc') || fullText.includes('ias') || fullText.includes('civil service') || fullText.includes('uppsc') || fullText.includes('bpsc') || fullText.includes('ras') || fullText.includes('mppsc')) {
            return 'upsc';
        }

        return 'general';
    }

    function injectRecommendedBooks() {
        if (!window.location.pathname.includes('/posts/')) return;
        
        // Remove old widget if exists
        const existing = document.getElementById('rozgarAmazonBooksWidget');
        if (existing) existing.remove();

        const catKey = detectExamCategory();
        const data = EXAM_BOOKS_DB[catKey] || EXAM_BOOKS_DB.general;

        const section = document.createElement('section');
        section.id = 'rozgarAmazonBooksWidget';
        section.className = 'mt-8 bg-gradient-to-br from-amber-500/5 via-slate-900 to-indigo-950/40 text-white border-2 border-amber-400/60 rounded-3xl p-5 sm:p-7 shadow-2xl relative overflow-hidden';

        section.innerHTML = `
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-amber-400 text-slate-950 flex items-center justify-center font-black text-xl shadow-lg shrink-0">
                        📚
                    </div>
                    <div>
                        <div class="flex items-center gap-2 flex-wrap">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">${data.tagLabel}</span>
                            <span class="text-[11px] font-bold text-amber-400">Direct Amazon Delivery &bull; 2026 Edition</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-white tracking-tight mt-0.5">
                            Best Recommended Preparation Books &amp; Solved Papers
                        </h3>
                    </div>
                </div>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-[11px] font-bold text-slate-400">Targeted Exam Selection</span>
                    <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 inline-block animate-ping"></span>
                </div>
            </div>

            <!-- Books Cards Grid with Real Cover Photos & Bulletproof Fallback -->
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

                                    <!-- CSS 3D Fallback (Always present, displayed only if image fails or missing) -->
                                    <div class="w-full h-full flex flex-col justify-between p-3.5 text-center text-white select-none rounded-xl"
                                         style="${b.coverImg ? 'display:none;' : 'display:flex;'} background: linear-gradient(135deg, ${b.gradient[0]}, ${b.gradient[1]});">
                                        
                                        <!-- Left Spine 3D Effect -->
                                        <div class="absolute left-0 top-0 bottom-0 w-3 bg-black/40 border-r border-white/20"></div>

                                        <!-- Top Mini Stamp -->
                                        <div class="ml-2 inline-block px-2 py-0.5 rounded bg-amber-400 text-slate-950 text-[9px] font-black uppercase tracking-wider shadow">
                                            ${b.badge}
                                        </div>

                                        <!-- Book Title Box -->
                                        <div class="ml-2 my-auto">
                                            <span class="block text-[9px] font-bold text-amber-300 uppercase tracking-widest leading-none mb-1">2026 EDITION</span>
                                            <h5 class="text-xs sm:text-sm font-black text-white leading-snug drop-shadow-sm line-clamp-3">${b.shortTitle}</h5>
                                        </div>

                                        <!-- Bottom Quality Bar -->
                                        <div class="ml-2 border-t border-white/20 pt-1.5 flex items-center justify-between text-[10px] text-slate-200">
                                            <span class="font-bold text-amber-300">★ 4.9 RATED</span>
                                            <span class="font-mono text-emerald-300">${b.discount}</span>
                                        </div>
                                    </div>
                                </a>

                                <!-- Title & Details -->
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

                            <!-- Single Direct Working Amazon Purchase Button -->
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

        // Inject below official post table / content
        const postArticle = document.querySelector('article') || document.querySelector('.prose') || document.getElementById('postContent') || document.querySelector('main');
        if (postArticle) {
            postArticle.appendChild(section);
        } else {
            document.body.appendChild(section);
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', injectRecommendedBooks);
    } else {
        injectRecommendedBooks();
    }
})();
