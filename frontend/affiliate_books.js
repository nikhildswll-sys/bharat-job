/**
 * RozgarOne Official Amazon Associates Affiliate Recommendation Engine
 * Tag: rozgarone21-21
 * Curated high-converting exam preparation books for 4,000+ Govt Vacancies
 */

(function() {
    'use strict';

    const AMAZON_TAG = 'rozgarone21-21';

    // Helper to generate Amazon affiliate search / product URL
    function getAmazonUrl(query) {
        return `https://www.amazon.in/s?k=${encodeURIComponent(query)}&tag=${AMAZON_TAG}`;
    }

    // High-converting exam books database
    const EXAM_BOOKS_DB = {
        railway: {
            categoryName: "Railway (RRB NTPC, ALP, Group D, Technician, JE)",
            books: [
                {
                    title: "Kiran RRB Mathematics Chapterwise Solved Papers (1996-2026)",
                    author: "Kiran Institute of Career Excellence",
                    rating: "4.8 ★ (12,400+ reviews)",
                    badge: "Best Seller",
                    discount: "Up to 35% Off",
                    searchQuery: "Kiran RRB Mathematics solved papers"
                },
                {
                    title: "Speedy Railway Samanya Gyan (General Knowledge) 2026",
                    author: "Speedy Publication",
                    rating: "4.7 ★ (8,900+ reviews)",
                    badge: "Must Have",
                    discount: "Up to 40% Off",
                    searchQuery: "Speedy Railway Samanya Gyan 2026"
                },
                {
                    title: "Rukmini The Platform Railway Samanya Vigyan (General Science)",
                    author: "Rukmini Prakashan Patna",
                    rating: "4.8 ★ (6,500+ reviews)",
                    badge: "Top Choice",
                    discount: "Up to 30% Off",
                    searchQuery: "Rukmini Platform Railway science"
                },
                {
                    title: "Youth Competition Times RRB Non-Technical Practice Work Book",
                    author: "YCT Expert Team",
                    rating: "4.6 ★ (4,100+ reviews)",
                    badge: "Solved Papers",
                    discount: "Up to 35% Off",
                    searchQuery: "YCT RRB NTPC solved papers"
                }
            ]
        },

        ssc: {
            categoryName: "Staff Selection Commission (SSC CGL, CHSL, GD, MTS, CPO)",
            books: [
                {
                    title: "Kiran SSC Mathematics Chapterwise Solved Papers 1999-2026",
                    author: "Kiran Publication",
                    rating: "4.9 ★ (28,000+ reviews)",
                    badge: "#1 Best Seller",
                    discount: "Up to 38% Off",
                    searchQuery: "Kiran SSC Mathematics chapterwise"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (45,000+ reviews)",
                    badge: "All-Time Best",
                    discount: "Up to 30% Off",
                    searchQuery: "Lucent Samanya Gyan Hindi 2026"
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    author: "KD Campus • Neetu Singh",
                    rating: "4.9 ★ (34,000+ reviews)",
                    badge: "Top English Book",
                    discount: "Up to 35% Off",
                    searchQuery: "Neetu Singh English volume 1"
                },
                {
                    title: "Pinnacle SSC Reasoning 6800+ TCS MCQ Chapterwise Book",
                    author: "Pinnacle Publications",
                    rating: "4.8 ★ (9,800+ reviews)",
                    badge: "TCS Pattern",
                    discount: "Up to 40% Off",
                    searchQuery: "Pinnacle SSC Reasoning 6800"
                }
            ]
        },

        police: {
            categoryName: "State Police (UP Police, Delhi Police, Bihar, Haryana Constable/SI)",
            books: [
                {
                    title: "Rakesh Yadav Police Constable Math & Reasoning Formula Book",
                    author: "Rakesh Yadav Readers Publication",
                    rating: "4.8 ★ (15,200+ reviews)",
                    badge: "Best Seller",
                    discount: "Up to 35% Off",
                    searchQuery: "Rakesh Yadav Police Math"
                },
                {
                    title: "Ghatna Chakra UP Police & State Police Samanya Hindi & GS",
                    author: "Samvidhan & Samanya Hindi Expert Team",
                    rating: "4.8 ★ (11,000+ reviews)",
                    badge: "Top Rated",
                    discount: "Up to 30% Off",
                    searchQuery: "Ghatna Chakra Police Constable"
                },
                {
                    title: "Arihant UP Police Constable 15 Practice Sets & Solved Papers",
                    author: "Arihant Experts",
                    rating: "4.7 ★ (8,300+ reviews)",
                    badge: "Practice Sets",
                    discount: "Up to 40% Off",
                    searchQuery: "Arihant Police Constable practice sets"
                },
                {
                    title: "Lucent's Vastunishth Samanya Gyan (Objective GK MCQs)",
                    author: "Lucent Publication",
                    rating: "4.9 ★ (19,500+ reviews)",
                    badge: "High Score",
                    discount: "Up to 30% Off",
                    searchQuery: "Lucent objective general knowledge hindi"
                }
            ]
        },

        teaching: {
            categoryName: "Teaching Exams (CTET, UPTET, BPSC TRE, DSSSB, Super TET)",
            books: [
                {
                    title: "Himanshi Singh CTET Child Development & Pedagogy (CDP)",
                    author: "Lets LEARN • Himanshi Singh",
                    rating: "4.9 ★ (22,000+ reviews)",
                    badge: "#1 Best Seller",
                    discount: "Up to 30% Off",
                    searchQuery: "Himanshi Singh CTET CDP book"
                },
                {
                    title: "Arihant CTET Success Master Paper-I & Paper-II Complete Guide",
                    author: "Arihant Experts",
                    rating: "4.8 ★ (14,600+ reviews)",
                    badge: "Complete Syllabus",
                    discount: "Up to 35% Off",
                    searchQuery: "Arihant CTET success master"
                },
                {
                    title: "Youth Competition Times Teaching Exam Solved Question Papers",
                    author: "YCT Editorial Board",
                    rating: "4.7 ★ (7,200+ reviews)",
                    badge: "Previous Years",
                    discount: "Up to 40% Off",
                    searchQuery: "Youth competition teaching exam"
                },
                {
                    title: "BPSC TRE Teacher Recruitment Solved Papers & Practice Sets",
                    author: "Kiran Institute of Career Excellence",
                    rating: "4.7 ★ (5,400+ reviews)",
                    badge: "BPSC Special",
                    discount: "Up to 35% Off",
                    searchQuery: "Kiran BPSC Teacher exam book"
                }
            ]
        },

        defense: {
            categoryName: "Defense & Armed Forces (Army Agniveer, NDA, CDS, Navy, Airforce)",
            books: [
                {
                    title: "Ram Singh Yadav Indian Army Agniveer General Duty (GD) Book",
                    author: "SK Books • Ram Singh Yadav",
                    rating: "4.8 ★ (18,000+ reviews)",
                    badge: "#1 Army GD Book",
                    discount: "Up to 30% Off",
                    searchQuery: "Ram Singh Yadav Army GD book"
                },
                {
                    title: "Arihant Indian Army Agniveer Rally Exam Solved Papers",
                    author: "Arihant Experts",
                    rating: "4.7 ★ (9,100+ reviews)",
                    badge: "Agniveer Special",
                    discount: "Up to 35% Off",
                    searchQuery: "Arihant Army Agniveer GD"
                },
                {
                    title: "Pathfinder for NDA & NA Entrance Examination",
                    author: "Arihant Experts",
                    rating: "4.9 ★ (16,500+ reviews)",
                    badge: "NDA Bible",
                    discount: "Up to 38% Off",
                    searchQuery: "Pathfinder NDA NA Arihant"
                },
                {
                    title: "Indian Navy Agniveer MR & SSR Complete Guide",
                    author: "Disha Experts",
                    rating: "4.6 ★ (4,200+ reviews)",
                    badge: "Navy Choice",
                    discount: "Up to 30% Off",
                    searchQuery: "Indian Navy Agniveer SSR MR book"
                }
            ]
        },

        banking: {
            categoryName: "Banking & Insurance (IBPS PO/Clerk, SBI, RBI Grade B)",
            books: [
                {
                    title: "Adda247 Ace Reasoning & Quantitative Aptitude for Banking",
                    author: "Adda247 Team",
                    rating: "4.8 ★ (13,000+ reviews)",
                    badge: "Bank Aspirant #1",
                    discount: "Up to 35% Off",
                    searchQuery: "Adda247 Ace Banking books"
                },
                {
                    title: "Fast Track Objective Arithmetic by Rajesh Verma",
                    author: "Arihant Publication",
                    rating: "4.8 ★ (21,000+ reviews)",
                    badge: "Speed Math",
                    discount: "Up to 35% Off",
                    searchQuery: "Fast Track Objective Arithmetic Rajesh Verma"
                },
                {
                    title: "Disha 101 Speed Tests for IBPS / SBI Bank PO Exam",
                    author: "Disha Experts",
                    rating: "4.7 ★ (6,800+ reviews)",
                    badge: "Mock Tests",
                    discount: "Up to 40% Off",
                    searchQuery: "Disha 101 Speed Tests Bank PO"
                },
                {
                    title: "Banking Awareness for SBI/IBPS/RBI Exams 2026",
                    author: "Arihant Experts",
                    rating: "4.7 ★ (9,400+ reviews)",
                    badge: "GK & Banking",
                    discount: "Up to 30% Off",
                    searchQuery: "Arihant Banking Awareness 2026"
                }
            ]
        },

        upsc: {
            categoryName: "Civil Services & State PSC (UPSC CSE, UPPSC, BPSC, RAS, HPSC)",
            books: [
                {
                    title: "Indian Polity for Civil Services Examination (7th Edition)",
                    author: "M. Laxmikanth • McGraw Hill",
                    rating: "4.9 ★ (36,000+ reviews)",
                    badge: "Polity Bible",
                    discount: "Up to 30% Off",
                    searchQuery: "M Laxmikanth Indian Polity latest edition"
                },
                {
                    title: "A Brief History of Modern India (Spectrum)",
                    author: "Rajiv Ahir (IPS)",
                    rating: "4.9 ★ (27,000+ reviews)",
                    badge: "Modern History #1",
                    discount: "Up to 32% Off",
                    searchQuery: "Spectrum Modern India Rajiv Ahir"
                },
                {
                    title: "Disha 29 Years UPSC IAS Prelims Topic-wise Solved Papers",
                    author: "Mrunal Patel • Disha",
                    rating: "4.9 ★ (18,000+ reviews)",
                    badge: "Mrunal Patel",
                    discount: "Up to 35% Off",
                    searchQuery: "Disha 29 years UPSC solved papers Mrunal"
                },
                {
                    title: "Certificate Physical and Human Geography (GC Leong)",
                    author: "Goh Cheng Leong",
                    rating: "4.8 ★ (15,000+ reviews)",
                    badge: "Geography Must",
                    discount: "Up to 25% Off",
                    searchQuery: "GC Leong Geography"
                }
            ]
        },

        general: {
            categoryName: "All Government Exams (General Knowledge, Math & Reasoning)",
            books: [
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (45,000+ reviews)",
                    badge: "#1 Best Seller",
                    discount: "Up to 30% Off",
                    searchQuery: "Lucent Samanya Gyan Hindi 2026"
                },
                {
                    title: "Kiran Chapterwise Solved Papers for Competitive Exams",
                    author: "Kiran Institute of Career Excellence",
                    rating: "4.8 ★ (22,000+ reviews)",
                    badge: "Top Choice",
                    discount: "Up to 35% Off",
                    searchQuery: "Kiran competitive exams solved papers"
                },
                {
                    title: "Fast Track Objective Arithmetic by Rajesh Verma",
                    author: "Arihant Publication",
                    rating: "4.8 ★ (21,000+ reviews)",
                    badge: "Speed Math",
                    discount: "Up to 35% Off",
                    searchQuery: "Fast Track Objective Arithmetic Rajesh Verma"
                },
                {
                    title: "Disha 10,000+ Objective General Studies MCQs",
                    author: "Disha Experts",
                    rating: "4.7 ★ (8,900+ reviews)",
                    badge: "10,000 MCQs",
                    discount: "Up to 40% Off",
                    searchQuery: "Disha 10000 objective general studies"
                }
            ]
        }
    };

    // Detect category from page title and URL
    function detectExamCategory() {
        const text = (document.title + ' ' + window.location.pathname).toLowerCase();
        
        if (text.includes('rrb') || text.includes('railway') || text.includes('ntpc') || text.includes('alp') || text.includes('group-d') || text.includes('technician')) {
            return 'railway';
        }
        if (text.includes('ssc') || text.includes('cgl') || text.includes('chsl') || text.includes('mts') || text.includes('gd-constable')) {
            return 'ssc';
        }
        if (text.includes('police') || text.includes('constable') || text.includes('sub-inspector') || text.includes('daroga') || text.includes('home-guard')) {
            return 'police';
        }
        if (text.includes('ctet') || text.includes('uptet') || text.includes('tgt') || text.includes('pgt') || text.includes('prt') || text.includes('teacher') || text.includes('bpsc-tre') || text.includes('dsssb')) {
            return 'teaching';
        }
        if (text.includes('army') || text.includes('agniveer') || text.includes('navy') || text.includes('airforce') || text.includes('nda') || text.includes('cds') || text.includes('military')) {
            return 'defense';
        }
        if (text.includes('bank') || text.includes('ibps') || text.includes('sbi') || text.includes('rbi') || text.includes('po') || text.includes('clerk')) {
            return 'banking';
        }
        if (text.includes('upsc') || text.includes('ias') || text.includes('civil-service') || text.includes('uppsc') || text.includes('bpsc') || text.includes('hpsc') || text.includes('ras')) {
            return 'upsc';
        }

        return 'general';
    }

    // Render Amazon Affiliate Recommended Books Widget
    function injectRecommendedBooks() {
        // Only run on post pages or pages with main tables
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarAmazonBooksWidget')) return;

        const catKey = detectExamCategory();
        const data = EXAM_BOOKS_DB[catKey] || EXAM_BOOKS_DB.general;

        const section = document.createElement('section');
        section.id = 'rozgarAmazonBooksWidget';
        section.className = 'mt-8 bg-gradient-to-br from-amber-500/5 via-white to-amber-500/10 dark:from-slate-900 dark:via-slate-900 dark:to-amber-950/20 border-2 border-amber-400/50 dark:border-amber-500/40 rounded-3xl p-5 sm:p-7 shadow-sm';

        section.innerHTML = `
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-amber-200/80 dark:border-slate-800">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-6 rounded bg-amber-500 inline-block shadow-xs"></span>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2 py-0.5 rounded font-mono">Exam Preparation Kit</span>
                            <span class="text-[11px] font-bold text-amber-700 dark:text-amber-400">Amazon Verified 2026</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-slate-900 dark:text-white tracking-tight mt-0.5">
                            📚 Best Recommended Books &amp; Solved Papers for This Exam
                        </h3>
                    </div>
                </div>
                <a href="${getAmazonUrl(data.categoryName + ' books 2026')}" target="_blank" rel="sponsored nofollow noopener"
                   class="inline-flex items-center gap-1.5 text-xs font-black text-slate-950 bg-amber-400 hover:bg-amber-500 px-4 py-2 rounded-xl shadow-xs transition-transform hover:scale-105 active:scale-95 shrink-0">
                    <span>View More on Amazon &rarr;</span>
                </a>
            </div>

            <!-- Books Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                ${data.books.map(b => `
                    <div class="bg-white dark:bg-slate-800/90 border border-neutral-200 dark:border-slate-700 rounded-2xl p-4 flex flex-col justify-between hover:shadow-md hover:border-amber-400 transition-all group">
                        <div>
                            <div class="flex items-center justify-between gap-2 mb-2">
                                <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300">
                                    ${b.badge}
                                </span>
                                <span class="text-[10px] font-extrabold text-emerald-600 dark:text-emerald-400">
                                    ${b.discount}
                                </span>
                            </div>

                            <div class="flex items-center justify-center h-28 bg-slate-50 dark:bg-slate-900/60 rounded-xl mb-3 text-3xl group-hover:scale-105 transition-transform">
                                📖
                            </div>

                            <h4 class="text-xs sm:text-sm font-black text-slate-900 dark:text-white group-hover:text-amber-600 dark:group-hover:text-amber-400 transition-colors line-clamp-2 leading-snug mb-1">
                                ${b.title}
                            </h4>
                            <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate">
                                ${b.author}
                            </p>
                            <p class="text-[10px] text-amber-600 dark:text-amber-400 font-bold mt-1">
                                ${b.rating}
                            </p>
                        </div>

                        <div class="mt-3 pt-2.5 border-t border-neutral-100 dark:border-slate-700/60">
                            <a href="${getAmazonUrl(b.searchQuery)}" target="_blank" rel="sponsored nofollow noopener"
                               class="w-full py-2 px-3 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 hover:from-amber-500 hover:to-orange-600 text-slate-950 font-black text-xs flex items-center justify-center gap-1.5 shadow-xs transition-transform group-hover:scale-[1.02] active:scale-95">
                                <span>Check Price on Amazon</span>
                                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                            </a>
                        </div>
                    </div>
                `).join('')}
            </div>

            <!-- Amazon Mandatory Compliance Disclosure -->
            <div class="mt-4 pt-3 border-t border-amber-200/60 dark:border-slate-800 text-center">
                <p class="text-[10px] text-slate-400 dark:text-slate-500 font-medium">
                    Disclaimer: RozgarOne participates in the Amazon Associates Program. As an Amazon Associate, we earn from qualifying purchases at zero extra cost to you.
                </p>
            </div>
        `;

        // Inject right before CANDIDATE UTILITY TOOLS section or at bottom of main container
        const targetSection = document.querySelector('section.mt-8') || document.querySelector('section:last-of-type') || document.body;
        if (targetSection && targetSection.parentNode) {
            targetSection.parentNode.insertBefore(section, targetSection);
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
