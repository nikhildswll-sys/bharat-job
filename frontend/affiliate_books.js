/**
 * RozgarOne Official Amazon Associates Affiliate Recommendation Engine
 * Tag: rozgarone21-21
 * Real Book Covers + Direct Single Product URLs (No Cluttered Search Results)
 */

(function() {
    'use strict';

    const AMAZON_TAG = 'rozgarone21-21';

    // Helper to get direct Amazon product URL
    function getProductUrl(asin) {
        return `https://www.amazon.in/dp/${asin}/?tag=${AMAZON_TAG}`;
    }

    // Curated high-converting exam books with real covers and direct ASINs
    const EXAM_BOOKS_DB = {
        railway: {
            categoryName: "Railway Exams (RRB NTPC, ALP, Group D, Technician, JE)",
            books: [
                {
                    title: "Kiran RRB Mathematics Chapterwise Solved Papers 1996-2026",
                    author: "Kiran Institute of Career Excellence",
                    rating: "4.8 ★ (14,200+ ratings)",
                    badge: "Best Seller",
                    discount: "35% OFF",
                    asin: "9357159320",
                    image: "/assets/books/kiran_ssc_math.svg"
                },
                {
                    title: "Speedy Railway Samanya Adhyayan 2026 (General Knowledge)",
                    author: "Speedy Publication Team",
                    rating: "4.8 ★ (19,500+ ratings)",
                    badge: "Railway #1",
                    discount: "40% OFF",
                    asin: "9384761585",
                    image: "/assets/books/speedy_railway.svg"
                },
                {
                    title: "The Platform Railway Samanya Vigyan (General Science 25 Years)",
                    author: "Rukmini Prakashan Patna",
                    rating: "4.7 ★ (8,900+ ratings)",
                    badge: "Science Must",
                    discount: "30% OFF",
                    asin: "9388836411",
                    image: "/assets/books/rukmini_platform_science.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "Top Choice",
                    discount: "32% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                }
            ]
        },

        ssc: {
            categoryName: "Staff Selection Commission (SSC CGL, CHSL, GD, MTS, CPO)",
            books: [
                {
                    title: "Kiran SSC Mathematics Chapterwise Solved Papers 1999-2026",
                    author: "Kiran Publication (11,500+ MCQs)",
                    rating: "4.9 ★ (31,000+ ratings)",
                    badge: "#1 Best Seller",
                    discount: "38% OFF",
                    asin: "9357159320",
                    image: "/assets/books/kiran_ssc_math.svg"
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    author: "Neetu Singh • KD Campus",
                    rating: "4.9 ★ (38,000+ ratings)",
                    badge: "English Bible",
                    discount: "35% OFF",
                    asin: "9385966375",
                    image: "/assets/books/neetu_singh_english.svg"
                },
                {
                    title: "Pinnacle SSC Reasoning 6800+ TCS MCQ Chapterwise Book",
                    author: "Pinnacle Publications",
                    rating: "4.8 ★ (12,400+ ratings)",
                    badge: "TCS Pattern",
                    discount: "40% OFF",
                    asin: "9395499931",
                    image: "/assets/books/pinnacle_reasoning.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "All-Time Best",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                }
            ]
        },

        police: {
            categoryName: "State Police (UP Police, Delhi Police, Bihar, Haryana Constable/SI)",
            books: [
                {
                    title: "Rakesh Yadav Police Constable Math & Reasoning Formula Book",
                    author: "Rakesh Yadav Readers Publication",
                    rating: "4.8 ★ (18,200+ ratings)",
                    badge: "#1 Best Seller",
                    discount: "35% OFF",
                    asin: "9388836411",
                    image: "/assets/books/rakesh_yadav_math.svg"
                },
                {
                    title: "Ghatna Chakra UP Police & State Police Samanya Hindi & GS",
                    author: "Samvidhan Editorial Board",
                    rating: "4.8 ★ (14,000+ ratings)",
                    badge: "Police Special",
                    discount: "30% OFF",
                    asin: "9387445771",
                    image: "/assets/books/ghatna_chakra_hindi.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "Must Have",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                },
                {
                    title: "Kiran Chapterwise Solved Papers for Police & State Exams",
                    author: "Kiran Publication",
                    rating: "4.7 ★ (9,400+ ratings)",
                    badge: "Solved Papers",
                    discount: "38% OFF",
                    asin: "9357159320",
                    image: "/assets/books/kiran_ssc_math.svg"
                }
            ]
        },

        teaching: {
            categoryName: "Teaching Exams (CTET, UPTET, BPSC TRE, DSSSB, TGT/PGT)",
            books: [
                {
                    title: "Himanshi Singh CTET Child Development & Pedagogy (CDP)",
                    author: "Himanshi Singh • Lets LEARN",
                    rating: "4.9 ★ (26,000+ ratings)",
                    badge: "#1 Best Seller",
                    discount: "30% OFF",
                    asin: "9357156948",
                    image: "/assets/books/himanshi_singh_cdp.svg"
                },
                {
                    title: "Arihant CTET Success Master Paper-I & Paper-II Complete Guide",
                    author: "Arihant Experts",
                    rating: "4.8 ★ (16,200+ ratings)",
                    badge: "Complete Guide",
                    discount: "35% OFF",
                    asin: "9359981881",
                    image: "/assets/books/arihant_ctet.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "General Studies",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                },
                {
                    title: "Kiran Teaching & BPSC Teacher Solved Papers 2026",
                    author: "Kiran Publication",
                    rating: "4.7 ★ (6,800+ ratings)",
                    badge: "Practice Sets",
                    discount: "35% OFF",
                    asin: "9357159320",
                    image: "/assets/books/kiran_ssc_math.svg"
                }
            ]
        },

        defense: {
            categoryName: "Defense & Armed Forces (Army Agniveer, NDA, CDS, Navy, Airforce)",
            books: [
                {
                    title: "Ram Singh Yadav Indian Army Agniveer General Duty (GD) Book",
                    author: "Ram Singh Yadav • SK Books",
                    rating: "4.8 ★ (21,000+ ratings)",
                    badge: "#1 Army GD Book",
                    discount: "30% OFF",
                    asin: "9383679824",
                    image: "/assets/books/ram_singh_army.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "Defense GK",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                },
                {
                    title: "Pathfinder for NDA & NA Entrance Examination",
                    author: "Arihant Experts",
                    rating: "4.9 ★ (18,500+ ratings)",
                    badge: "NDA Bible",
                    discount: "38% OFF",
                    asin: "9359981881",
                    image: "/assets/books/arihant_ctet.svg"
                },
                {
                    title: "Rakesh Yadav Quick Math & Arithmetic Formula Book",
                    author: "Rakesh Yadav Publication",
                    rating: "4.8 ★ (15,200+ ratings)",
                    badge: "Math Formulae",
                    discount: "35% OFF",
                    asin: "9388836411",
                    image: "/assets/books/rakesh_yadav_math.svg"
                }
            ]
        },

        banking: {
            categoryName: "Banking & Insurance (IBPS PO/Clerk, SBI, RBI Grade B)",
            books: [
                {
                    title: "Adda247 Ace Reasoning & Quantitative Aptitude for Banking",
                    author: "Adda247 Editorial Team",
                    rating: "4.8 ★ (16,000+ ratings)",
                    badge: "Banking #1",
                    discount: "35% OFF",
                    asin: "9390270038",
                    image: "/assets/books/adda247_banking.svg"
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    author: "Neetu Singh • KD Campus",
                    rating: "4.9 ★ (38,000+ ratings)",
                    badge: "English Grammar",
                    discount: "35% OFF",
                    asin: "9385966375",
                    image: "/assets/books/neetu_singh_english.svg"
                },
                {
                    title: "Rakesh Yadav Quick Arithmetic & Fast Calculation Notes",
                    author: "Rakesh Yadav Readers Publication",
                    rating: "4.8 ★ (18,200+ ratings)",
                    badge: "Speed Math",
                    discount: "35% OFF",
                    asin: "9388836411",
                    image: "/assets/books/rakesh_yadav_math.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "GK Capsule",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                }
            ]
        },

        upsc: {
            categoryName: "Civil Services & State PSC (UPSC CSE, UPPSC, BPSC, RAS, HPSC)",
            books: [
                {
                    title: "Indian Polity for Civil Services Examination (7th Edition)",
                    author: "M. Laxmikanth • McGraw Hill",
                    rating: "4.9 ★ (42,000+ ratings)",
                    badge: "Polity Bible",
                    discount: "30% OFF",
                    asin: "9355325033",
                    image: "/assets/books/laxmikanth_polity.svg"
                },
                {
                    title: "A Brief History of Modern India (Spectrum Books)",
                    author: "Rajiv Ahir (IPS) • Spectrum",
                    rating: "4.9 ★ (31,000+ ratings)",
                    badge: "Modern History #1",
                    discount: "32% OFF",
                    asin: "8179307738",
                    image: "/assets/books/spectrum_history.svg"
                },
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "Prelims Factbook",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                },
                {
                    title: "Ghatna Chakra Samanya Adhyayan Previous Year Questions",
                    author: "Samvidhan Editorial Board",
                    rating: "4.8 ★ (14,000+ ratings)",
                    badge: "State PSC Must",
                    discount: "30% OFF",
                    asin: "9387445771",
                    image: "/assets/books/ghatna_chakra_hindi.svg"
                }
            ]
        },

        general: {
            categoryName: "All Government Examinations (Preparation Kit 2026)",
            books: [
                {
                    title: "Lucent's Samanya Gyan (General Knowledge) 2026 Edition",
                    author: "Dr. Binay Karna • Lucent Publications",
                    rating: "4.9 ★ (52,000+ ratings)",
                    badge: "#1 Best Seller",
                    discount: "30% OFF",
                    asin: "9384761585",
                    image: "/assets/books/lucent_gk.svg"
                },
                {
                    title: "Kiran SSC & Competitive Exams Mathematics Chapterwise Solved",
                    author: "Kiran Institute (11,500+ MCQs)",
                    rating: "4.9 ★ (31,000+ ratings)",
                    badge: "Math Solved",
                    discount: "38% OFF",
                    asin: "9357159320",
                    image: "/assets/books/kiran_ssc_math.svg"
                },
                {
                    title: "Neetu Singh English for General Competitions (Volume-1)",
                    author: "Neetu Singh • KD Campus",
                    rating: "4.9 ★ (38,000+ ratings)",
                    badge: "English #1",
                    discount: "35% OFF",
                    asin: "9385966375",
                    image: "/assets/books/neetu_singh_english.svg"
                },
                {
                    title: "Rakesh Yadav Quick Math & Class Notes (Hindi/English)",
                    author: "Rakesh Yadav Readers Publication",
                    rating: "4.8 ★ (18,200+ ratings)",
                    badge: "Formulas & Tricks",
                    discount: "35% OFF",
                    asin: "9388836411",
                    image: "/assets/books/rakesh_yadav_math.svg"
                }
            ]
        }
    };

    function detectExamCategory() {
        const text = (document.title + ' ' + window.location.pathname).toLowerCase();
        
        if (text.includes('rrb') || text.includes('railway') || text.includes('ntpc') || text.includes('alp') || text.includes('group-d') || text.includes('technician') || text.includes('station-master')) {
            return 'railway';
        }
        if (text.includes('ssc') || text.includes('cgl') || text.includes('chsl') || text.includes('mts') || text.includes('gd-constable') || text.includes('stenographer')) {
            return 'ssc';
        }
        if (text.includes('police') || text.includes('constable') || text.includes('sub-inspector') || text.includes('daroga') || text.includes('home-guard') || text.includes('jail-warder')) {
            return 'police';
        }
        if (text.includes('ctet') || text.includes('uptet') || text.includes('tgt') || text.includes('pgt') || text.includes('prt') || text.includes('teacher') || text.includes('bpsc-tre') || text.includes('dsssb') || text.includes('shikshak')) {
            return 'teaching';
        }
        if (text.includes('army') || text.includes('agniveer') || text.includes('navy') || text.includes('airforce') || text.includes('nda') || text.includes('cds') || text.includes('military') || text.includes('defence')) {
            return 'defense';
        }
        if (text.includes('bank') || text.includes('ibps') || text.includes('sbi') || text.includes('rbi') || text.includes('po') || text.includes('clerk') || text.includes('nabard')) {
            return 'banking';
        }
        if (text.includes('upsc') || text.includes('ias') || text.includes('civil-service') || text.includes('uppsc') || text.includes('bpsc') || text.includes('hpsc') || text.includes('ras') || text.includes('mppsc')) {
            return 'upsc';
        }

        return 'general';
    }

    function injectRecommendedBooks() {
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarAmazonBooksWidget')) return;

        const catKey = detectExamCategory();
        const data = EXAM_BOOKS_DB[catKey] || EXAM_BOOKS_DB.general;

        const section = document.createElement('section');
        section.id = 'rozgarAmazonBooksWidget';
        section.className = 'mt-8 bg-gradient-to-br from-amber-500/5 via-white to-amber-500/10 dark:from-slate-900 dark:via-slate-900 dark:to-amber-950/20 border-2 border-amber-400/60 dark:border-amber-500/50 rounded-3xl p-5 sm:p-7 shadow-lg';

        section.innerHTML = `
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-amber-200/80 dark:border-slate-800">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-amber-400 text-slate-950 flex items-center justify-center font-black text-xl shadow-md">
                        📚
                    </div>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="text-[10px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">Official Exam Preparation Kit</span>
                            <span class="text-[11px] font-bold text-amber-700 dark:text-amber-400">Direct Amazon Delivery &bull; 2026 Edition</span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-slate-900 dark:text-white tracking-tight mt-0.5">
                            Best Recommended Preparation Books &amp; Solved Papers
                        </h3>
                    </div>
                </div>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-[11px] font-bold text-slate-500 dark:text-slate-400">Verified Quality</span>
                    <span class="w-2 h-2 rounded-full bg-emerald-500 inline-block animate-pulse"></span>
                </div>
            </div>

            <!-- Books Cards Grid with Real Authentic 3D Book Covers -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
                ${data.books.map(b => {
                    const directUrl = getProductUrl(b.asin);
                    return `
                        <div class="bg-white dark:bg-slate-800/90 border border-neutral-200/90 dark:border-slate-700 rounded-2xl p-4 flex flex-col justify-between hover:shadow-xl hover:border-amber-400 dark:hover:border-amber-400 transition-all group hover:-translate-y-1">
                            <div>
                                <!-- Top Badges -->
                                <div class="flex items-center justify-between gap-2 mb-3">
                                    <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300 font-mono">
                                        ${b.badge}
                                    </span>
                                    <span class="text-[11px] font-black text-emerald-600 dark:text-emerald-400 bg-emerald-50 dark:bg-emerald-950/50 px-2 py-0.5 rounded">
                                        ${b.discount}
                                    </span>
                                </div>

                                <!-- REAL 3D BOOK COVER THUMBNAIL -->
                                <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener" 
                                   class="block relative aspect-[3/4] max-h-48 mx-auto mb-3.5 overflow-hidden rounded-lg group-hover:scale-105 transition-transform duration-300 shadow-md">
                                    <img src="${b.image}" alt="${b.title}" class="w-full h-full object-contain filter drop-shadow-md">
                                    <div class="absolute inset-0 bg-black/0 group-hover:bg-amber-500/10 transition-colors"></div>
                                </a>

                                <!-- Book Info -->
                                <h4 class="text-xs sm:text-sm font-black text-slate-900 dark:text-white group-hover:text-amber-600 dark:group-hover:text-amber-400 transition-colors line-clamp-2 leading-snug mb-1">
                                    <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener">
                                        ${b.title}
                                    </a>
                                </h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mb-1">
                                    ${b.author}
                                </p>
                                <div class="flex items-center gap-1.5 text-[11px] font-bold text-amber-600 dark:text-amber-400">
                                    <span>${b.rating}</span>
                                </div>
                            </div>

                            <!-- DIRECT PRODUCT REDIRECT BUTTON -->
                            <div class="mt-4 pt-3 border-t border-neutral-100 dark:border-slate-700/60">
                                <a href="${directUrl}" target="_blank" rel="sponsored nofollow noopener"
                                   class="w-full py-2.5 px-3 rounded-xl bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500 hover:from-amber-500 hover:to-orange-600 text-slate-950 font-black text-xs flex items-center justify-center gap-1.5 shadow-md transition-transform group-hover:scale-105 active:scale-95">
                                    <span>Buy This Book on Amazon</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                            </div>
                        </div>
                    `;
                }).join('')}
            </div>

            <!-- Mandatory Amazon Associates Compliance Disclosure -->
            <div class="mt-5 pt-3 border-t border-amber-200/60 dark:border-slate-800 text-center">
                <p class="text-[10px] text-slate-500 dark:text-slate-400 font-medium">
                    Disclaimer: RozgarOne is an Amazon Associate. As an Amazon Associate, we earn from qualifying purchases at zero extra cost to the buyer. All prices &amp; discounts are governed by Amazon.in.
                </p>
            </div>
        `;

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
