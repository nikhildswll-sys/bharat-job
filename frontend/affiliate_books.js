/**
 * RozgarOne Official Amazon Associates Deals Engine
 * Tag: rozgarone21-21
 * Focused on Verified Earbuds Deals until user provides custom book/item links
 */

(function() {
    'use strict';

    const AMAZON_TAG = 'rozgarone21-21';

    function getProductUrl(asin) {
        return `https://www.amazon.in/dp/${asin}/?tag=${AMAZON_TAG}`;
    }

    // -------------------------------------------------------------
    // VERIFIED STUDY EARBUDS DEALS (100% TESTED WORKING ASINs)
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

    // Helper: Find official links table
    function findOfficialLinksTable() {
        const tables = Array.from(document.querySelectorAll('table'));
        for (const t of tables) {
            const txt = (t.innerText || '').toLowerCase();
            if (txt.includes('apply online') || txt.includes('notification') || txt.includes('official website') || txt.includes('access link')) {
                return t;
            }
        }
        return tables.length > 0 ? tables[tables.length - 1] : null;
    }

    // -------------------------------------------------------------
    // POST PAGE: EARBUDS DEALS (Inserted Below Verification Links Table)
    // -------------------------------------------------------------
    function injectPostEarbudsPromo() {
        if (!window.location.pathname.includes('/posts/')) return;
        if (document.getElementById('rozgarEarbudsPromo')) return;

        const section = document.createElement('section');
        section.id = 'rozgarEarbudsPromo';
        section.className = 'my-6 bg-white border border-neutral-200 rounded-2xl p-4 sm:p-5 shadow-xs';

        section.innerHTML = `
            <div class="flex items-center justify-between pb-3 mb-3.5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-sm shrink-0">🎧</span>
                    <div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 tracking-tight">
                            Recommended Study Earbuds for Online Classes &amp; Lectures
                        </h3>
                        <p class="text-[11px] text-neutral-500">Active Noise Cancellation &bull; Direct Amazon Prime Delivery</p>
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

            <div class="mt-3 pt-2.5 border-t border-neutral-100 flex items-center justify-between text-[10px] text-neutral-400">
                <span>As an Amazon Associate, RozgarOne earns from qualifying purchases.</span>
                <span class="font-mono">Tag: ${AMAZON_TAG}</span>
            </div>
        `;

        const linksTable = findOfficialLinksTable();
        if (linksTable) {
            const container = linksTable.closest('section') || linksTable.parentElement;
            if (container && container.parentNode) {
                // Placed directly BELOW the verification links table
                container.parentNode.insertBefore(section, container.nextSibling);
                return;
            }
        }

        const main = document.querySelector('main') || document.body;
        main.appendChild(section);
    }

    // -------------------------------------------------------------
    // LISTING PAGES PROMO (Clean White Minimalist)
    // -------------------------------------------------------------
    function injectListingPagePromo() {
        const isListing = window.location.pathname.includes('latest-jobs') || 
                          window.location.pathname.includes('admit-card') || 
                          window.location.pathname.includes('results');
        if (!isListing) return;
        if (document.getElementById('rozgarListingInlinePromo')) return;

        const main = document.querySelector('main') || document.querySelector('.container') || document.querySelector('section');
        if (!main) return;

        const rows = main.querySelectorAll('a, .job-card, tr');
        const targetNode = rows.length > 8 ? rows[7] : null;

        const promo = document.createElement('div');
        promo.id = 'rozgarListingInlinePromo';
        promo.className = 'my-4 bg-white border border-neutral-200/90 rounded-2xl p-3.5 shadow-2xs';
        promo.innerHTML = `
            <div class="flex items-center justify-between gap-3 mb-2.5">
                <div class="flex items-center gap-2">
                    <span class="text-xs">🎧</span>
                    <span class="text-xs font-bold text-neutral-900">Study Earbuds for Online Classes</span>
                    <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.5 rounded">Up to 68% OFF</span>
                </div>
                <a href="/marketplace" class="text-xs font-bold text-blue-600 hover:underline">View All &rarr;</a>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
                ${STUDY_EARBUDS.map(item => `
                    <a href="${getProductUrl(item.asin)}" target="_blank" rel="sponsored nofollow noopener" 
                       class="flex items-center gap-2 p-2 rounded-xl bg-neutral-50/80 hover:bg-white border border-neutral-200/60 hover:border-neutral-300 transition-all">
                        <img src="${item.image}" alt="${item.shortTitle}" class="w-10 h-10 object-contain rounded-lg shrink-0 bg-white p-0.5">
                        <div class="min-w-0">
                            <span class="block text-[11px] font-bold text-neutral-900 truncate">${item.shortTitle}</span>
                            <span class="text-[10px] font-mono text-neutral-900 font-bold">${item.price} <span class="text-emerald-700">${item.discount}</span></span>
                        </div>
                    </a>
                `).join('')}
            </div>
        `;

        if (targetNode && targetNode.nextSibling) {
            main.insertBefore(promo, targetNode.nextSibling);
        } else {
            main.insertBefore(promo, main.firstChild);
        }
    }

    // Run promotions
    function runAllPromotions() {
        if (window.location.pathname.includes('/posts/')) {
            injectPostEarbudsPromo();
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
