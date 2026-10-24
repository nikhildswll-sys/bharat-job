/**
 * RozgarOne Smart Ads & Monetization Engine (v3.0)
 * 15 Creative Ad Formats + Smart Frequency Capping / Snooze Engine
 * Google AdSense & Native High-CTR Placements
 * Controlled via RozgarOne Admin Console (/admin.html)
 */

(function() {
    'use strict';

    // ----------------------------------------------------
    // Frequency Capping & Smart Snooze Engine
    // ----------------------------------------------------
    function getPageViewCount() {
        try {
            let count = parseInt(sessionStorage.getItem('rozgar_pv_count') || '0', 10);
            count++;
            sessionStorage.setItem('rozgar_pv_count', count.toString());
            return count;
        } catch(e) {
            return 1;
        }
    }

    const currentPv = getPageViewCount();

    function getAdConfig() {
        try {
            const saved = localStorage.getItem('rozgar_custom_ads');
            if (saved) {
                const parsed = JSON.parse(saved);
                return Object.assign({}, window.ROZGAR_DEFAULT_ADS, parsed, {
                    slots: Object.assign({}, (window.ROZGAR_DEFAULT_ADS && window.ROZGAR_DEFAULT_ADS.slots) || {}, parsed.slots || {})
                });
            }
        } catch(e) {}
        return window.ROZGAR_ADS_CONFIG || window.ROZGAR_DEFAULT_ADS || null;
    }

    /**
     * Smart Snooze: If user cuts/closes an ad, do NOT harass them repeatedly.
     * Snooze floating/intrusive ads for snoozeMinutes (default 10 min) OR snoozePageViews (default 4 page views).
     * After snooze expires, polite ads can appear again without being annoying.
     */
    window.rozgarSnoozeFloatingAds = function(slotName) {
        try {
            const config = getAdConfig();
            const freq = (config && config.frequency) || {};
            const snoozeMinutes = freq.snoozeMinutes !== undefined ? freq.snoozeMinutes : 10;
            const snoozePageViews = freq.snoozePageViews !== undefined ? freq.snoozePageViews : 4;

            const snoozeUntil = Date.now() + (snoozeMinutes * 60 * 1000);
            localStorage.setItem('rozgar_ads_snooze_until', snoozeUntil.toString());
            sessionStorage.setItem('rozgar_snooze_target_pv', (currentPv + snoozePageViews).toString());

            if (slotName) {
                sessionStorage.setItem('rozgar_closed_' + slotName, 'true');
            }
        } catch(e) {}
    };

    function isFloatingAdSnoozed(slotName) {
        try {
            // Check specific slot session dismissal
            if (slotName && sessionStorage.getItem('rozgar_closed_' + slotName) === 'true') {
                return true;
            }

            // Check global snooze timer
            const snoozeUntil = parseInt(localStorage.getItem('rozgar_ads_snooze_until') || '0', 10);
            if (Date.now() < snoozeUntil) {
                return true; // Still within cooldown window
            }

            // Check page view target
            const targetPv = parseInt(sessionStorage.getItem('rozgar_snooze_target_pv') || '0', 10);
            if (currentPv < targetPv) {
                return true; // Still within page views cooldown
            }
        } catch(e) {}
        return false;
    }

    // Helper to safely navigate to target URL on touch / mobile
    window.rozgarAdNavigate = function(url, e) {
        if (e && e.target && e.target.closest('button, .rozgar-ad-close, .rozgar-ad-btn-toggle')) {
            // Clicked on a close / minimize button, do not navigate
            return;
        }
        if (url && url !== '#') {
            window.open(url, '_blank', 'noopener,noreferrer');
        }
    };

    // ----------------------------------------------------
    // Main Initialization
    // ----------------------------------------------------
    function initAds() {
        const config = getAdConfig();
        if (!config || !config.enabled) return;

        const slots = config.slots || {};
        const c = config.creative || {};
        const isPost = window.location.pathname.includes('/posts/');

        // 1. Top Leaderboard Banner (Header ke niche)
        if (slots.top_leaderboard) {
            renderTopLeaderboard(c);
        }

        // 2. Creative Slide-In Corner Drawer (Side se nikalne wala card)
        if (slots.slide_drawer && !isFloatingAdSnoozed('slide_drawer')) {
            renderSlideDrawerAd(c);
        }

        // 3. Floating Top Alert Ribbon (Breaking alert marquee)
        if (slots.top_ribbon && !isFloatingAdSnoozed('top_ribbon')) {
            renderTopRibbonAd(c);
        }

        // 4. Bottom Sticky Anchor Bar (Niche dock hone wala bar)
        if (slots.bottom_anchor && !isFloatingAdSnoozed('bottom_anchor')) {
            renderBottomAnchorAd(c);
        }

        // 5. In-Feed Native Job Match Card (Homepage job listings me)
        if (slots.in_feed && !isPost) {
            renderInFeedAd(c);
        }

        // 6. Editorial News Sponsored Story Card (News section me)
        if (slots.news_sponsored && !isPost) {
            renderNewsSponsoredAd(c);
        }

        // 7. Post Detail Page: Top Breadcrumb Banner
        if (isPost && slots.post_top !== false) {
            renderPostTopAd(c);
        }

        // 8. Post Detail Page: Mid-Content Feature Box
        if (isPost && slots.post_article !== false) {
            renderPostArticleAd(c);
        }

        // 9. Post Detail Page: Pre-Download Verification Box
        if (isPost && slots.post_download !== false) {
            renderPostDownloadAd(c);
        }

        // 10. Toast Notification Alert (Telegram/WhatsApp style top-right)
        if (slots.toast_alert && !isFloatingAdSnoozed('toast_alert')) {
            renderToastAlertAd(c);
        }

        // 11. Floating Action Bubble / Mini Pill (Bottom-left)
        if (slots.floating_bubble && !isFloatingAdSnoozed('floating_bubble')) {
            renderFloatingBubbleAd(c);
        }

        // 12. Vacancy Table In-Stream Row (Inside post or category table)
        if (slots.table_row) {
            renderTableRowAd(c);
        }

        // 13. Minimalist High-CTR Text Link (Clean AdSense Google look)
        if (slots.text_link) {
            renderTextLinkAd(c, isPost);
        }

        // 14. Sidebar Modern Skyscraper (Sidebar vertical widget)
        if (slots.sidebar_skyscraper || slots.sidebar) {
            renderSidebarSkyscraper(c);
        }

        // 15. Interactive 2-Card Flipper / Carousel (Rotating cards)
        if (slots.card_carousel && !isPost) {
            renderCardCarousel(c);
        }

        // 16. Optional Interstitial Modal
        if (slots.interstitial && !isFloatingAdSnoozed('interstitial')) {
            setupInterstitialAd(c);
        }

        // 17. SarkariResult-Style Admit Card, Result & Answer Key Slots (Slot 1-2)
        window.injectCategoryAds();
        setTimeout(window.injectCategoryAds, 250);
        setTimeout(window.injectCategoryAds, 800);
        setTimeout(window.injectCategoryAds, 2000);
    }

    // ========================================================
    // FORMAT 1: TOP LEADERBOARD BANNER
    // ========================================================
    function renderTopLeaderboard(c) {
        if (document.getElementById('rozgarTopAd')) return;
        const targetContainer = document.querySelector('header') || document.body.firstElementChild;
        if (!targetContainer) return;

        const adEl = document.createElement('aside');
        adEl.id = 'rozgarTopAd';
        adEl.setAttribute('aria-label', 'Advertisement');
        adEl.className = 'w-full max-w-7xl mx-auto px-4 sm:px-6 my-2.5 transition-all duration-300 relative z-20';
        adEl.innerHTML = `
            <div class="relative rounded-2xl overflow-hidden bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white border border-indigo-700/50 shadow-md hover:border-indigo-500 transition-all group cursor-pointer"
                 style="touch-action: manipulation;" onclick="window.rozgarAdNavigate('${c.targetUrl || '#'}', event)">
                <div class="flex flex-col sm:flex-row items-center justify-between p-3 sm:p-3.5 gap-3">
                    <div class="flex items-center gap-3 min-w-0 flex-1 w-full sm:w-auto">
                        ${c.imageUrl ? `
                            <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" 
                                 class="w-12 h-12 sm:w-14 sm:h-14 object-cover rounded-xl shrink-0 border border-white/10 shadow-xs">
                        ` : ''}
                        <div class="min-w-0 flex-1">
                            <div class="flex items-center gap-2 mb-0.5">
                                <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded font-mono">${c.badge || 'Ad'}</span>
                                <span class="text-[11px] text-indigo-300 font-bold truncate">${c.brand || 'Featured Partner'}</span>
                            </div>
                            <h4 class="text-xs sm:text-sm font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-1 leading-snug">${c.title || 'Special Career Opportunity'}</h4>
                            <p class="text-[11px] text-slate-300 line-clamp-1 hidden sm:block">${c.subtitle || 'Click to discover verified study material, job alerts & official opportunities'}</p>
                        </div>
                    </div>
                    <div class="flex items-center justify-between sm:justify-end gap-2 w-full sm:w-auto shrink-0 pt-1 sm:pt-0 border-t border-white/5 sm:border-0">
                        <span class="text-[10px] text-amber-300 sm:hidden truncate">${c.subtitle || ''}</span>
                        <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                           class="inline-flex items-center gap-1.5 bg-gradient-to-r from-amber-400 to-orange-500 hover:from-amber-500 hover:to-orange-600 active:scale-95 text-slate-950 font-black text-xs px-4 py-2 rounded-xl shadow-xs transition-transform whitespace-nowrap">
                            <span>${c.ctaText || 'Learn More'}</span>
                            <span>&rarr;</span>
                        </a>
                    </div>
                </div>
                <button onclick="event.stopPropagation(); window.rozgarSnoozeFloatingAds('top_leaderboard'); document.getElementById('rozgarTopAd').remove();" 
                        aria-label="Close Ad" 
                        class="rozgar-ad-close absolute top-1 right-1 w-6 h-6 rounded-full bg-slate-950/70 hover:bg-slate-900 text-slate-400 hover:text-white text-xs flex items-center justify-center transition-colors z-30 cursor-pointer">
                    &times;
                </button>
            </div>
        `;

        if (targetContainer.nextSibling) {
            targetContainer.parentNode.insertBefore(adEl, targetContainer.nextSibling);
        } else {
            document.body.appendChild(adEl);
        }
    }

    // ========================================================
    // FORMAT 2: CREATIVE SLIDE-IN CORNER DRAWER ("Side se nikalne wala card")
    // ========================================================
    function renderSlideDrawerAd(c) {
        if (document.getElementById('rozgarSlideDrawerAd')) return;

        // Slide in smoothly after 1.8 seconds of reading
        setTimeout(() => {
            if (document.getElementById('rozgarSlideDrawerAd')) return;
            if (isFloatingAdSnoozed('slide_drawer')) return;

            const drawer = document.createElement('div');
            drawer.id = 'rozgarSlideDrawerAd';
            drawer.className = 'fixed bottom-4 right-3 sm:right-5 z-40 max-w-[340px] sm:max-w-[360px] w-full transition-all duration-500 ease-out translate-x-full';
            drawer.innerHTML = `
                <!-- Expanded Slide-in Card -->
                <div id="drawerExpandedCard" class="bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 text-white rounded-3xl p-4 sm:p-4.5 border border-amber-500/40 shadow-2xl relative overflow-hidden group cursor-pointer hover:border-amber-400 transition-all"
                     style="touch-action: manipulation;" onclick="window.rozgarAdNavigate('${c.targetUrl || '#'}', event)">
                    
                    <div class="flex items-center justify-between pb-2.5 mb-2.5 border-b border-white/10 text-[10px]">
                        <div class="flex items-center gap-1.5">
                            <span class="font-black bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono uppercase">${c.badge || 'Sponsored'}</span>
                            <span class="text-amber-300 font-bold">⭐ Recommended Sponsor</span>
                        </div>
                        <div class="flex items-center gap-1">
                            <button onclick="event.stopPropagation(); toggleDrawerMinimize(true);" title="Minimize" class="rozgar-ad-btn-toggle w-5 h-5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center justify-center font-bold text-xs cursor-pointer">
                                &minus;
                            </button>
                            <button onclick="event.stopPropagation(); closeSlideDrawerPermanently();" title="Close" class="rozgar-ad-close w-5 h-5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center justify-center font-bold text-xs cursor-pointer">
                                &times;
                            </button>
                        </div>
                    </div>

                    ${c.imageUrl ? `
                        <div class="overflow-hidden rounded-2xl mb-2.5 relative">
                            <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-full h-28 object-cover group-hover:scale-105 transition-transform duration-300">
                            <span class="absolute bottom-1.5 left-1.5 bg-slate-950/80 backdrop-blur-xs text-[9px] text-white px-2 py-0.5 rounded-md font-bold">
                                ${c.brand || 'RozgarOne Partner'}
                            </span>
                        </div>
                    ` : ''}

                    <h4 class="text-xs sm:text-sm font-black text-white group-hover:text-amber-300 transition-colors line-clamp-2 leading-snug mb-1">
                        ${c.title || 'Exclusive Exam Test Series 2026'}
                    </h4>
                    <p class="text-[11px] text-slate-300 line-clamp-2 leading-relaxed mb-3">
                        ${c.subtitle || '10,000+ Practice MCQs, CBT Mock Tests & Live Classes for Aspirants.'}
                    </p>

                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="w-full inline-flex items-center justify-center gap-2 py-2.5 rounded-xl bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black text-xs shadow-md transition-transform active:scale-95 cursor-pointer">
                        <span>${c.ctaText || 'Check Details Now'}</span>
                        <span>&rarr;</span>
                    </a>
                </div>

                <!-- Minimized Pill (Shown when user minimizes) -->
                <div id="drawerMinimizedPill" class="hidden bg-slate-950 border border-amber-500/60 p-2.5 rounded-2xl shadow-xl flex items-center gap-2 cursor-pointer hover:scale-105 transition-transform"
                     onclick="toggleDrawerMinimize(false)">
                    <span class="text-base">🎁</span>
                    <span class="text-xs font-bold text-white">Special Partner Offer</span>
                    <span class="text-[10px] bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-black">Open</span>
                </div>
            `;

            document.body.appendChild(drawer);

            // Animate slide-in
            setTimeout(() => {
                drawer.classList.remove('translate-x-full');
            }, 50);
        }, 1800);
    }

    window.toggleDrawerMinimize = function(minimized) {
        const exp = document.getElementById('drawerExpandedCard');
        const min = document.getElementById('drawerMinimizedPill');
        if (minimized) {
            if (exp) exp.classList.add('hidden');
            if (min) min.classList.remove('hidden');
        } else {
            if (min) min.classList.add('hidden');
            if (exp) exp.classList.remove('hidden');
        }
    };

    window.closeSlideDrawerPermanently = function() {
        const drawer = document.getElementById('rozgarSlideDrawerAd');
        if (drawer) {
            drawer.classList.add('translate-x-full');
            setTimeout(() => drawer.remove(), 400);
        }
        window.rozgarSnoozeFloatingAds('slide_drawer');
    };

    // ========================================================
    // FORMAT 3: FLOATING TOP ALERT RIBBON (Breaking alert marquee)
    // ========================================================
    function renderTopRibbonAd(c) {
        if (document.getElementById('rozgarTopRibbonAd')) return;

        const ribbon = document.createElement('div');
        ribbon.id = 'rozgarTopRibbonAd';
        ribbon.className = 'w-full bg-gradient-to-r from-amber-500 via-orange-500 to-amber-600 text-slate-950 px-3 py-1.5 shadow-sm text-xs font-bold flex items-center justify-between gap-3 relative z-30 cursor-pointer';
        ribbon.style.touchAction = 'manipulation';
        ribbon.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        ribbon.innerHTML = `
            <div class="max-w-7xl mx-auto flex items-center justify-between w-full gap-2 min-w-0">
                <div class="flex items-center gap-2 min-w-0 flex-1">
                    <span class="bg-slate-950 text-amber-400 text-[9px] uppercase px-1.5 py-0.5 rounded font-black shrink-0">Special Alert</span>
                    <span class="truncate text-slate-950 font-black">${c.title || 'Exclusive Government Job Study Materials & Mock Tests Available'}</span>
                </div>
                <div class="flex items-center gap-2 shrink-0">
                    <span class="hidden sm:inline-block bg-slate-950 text-white text-[10px] font-bold px-2.5 py-0.5 rounded-lg">${c.ctaText || 'Check Now'} &rarr;</span>
                    <button onclick="event.stopPropagation(); window.rozgarSnoozeFloatingAds('top_ribbon'); document.getElementById('rozgarTopRibbonAd').remove();"
                            class="rozgar-ad-close text-slate-900 hover:text-slate-950 font-black text-sm px-1.5 cursor-pointer">&times;</button>
                </div>
            </div>
        `;

        document.body.insertBefore(ribbon, document.body.firstChild);
    }

    // ========================================================
    // FORMAT 4: BOTTOM STICKY FLOATING ANCHOR BAR
    // ========================================================
    function renderBottomAnchorAd(c) {
        if (document.getElementById('rozgarBottomAnchorAd')) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarBottomAnchorAd';
        adEl.className = 'fixed bottom-0 left-0 right-0 z-30 bg-slate-950/95 backdrop-blur-md border-t border-slate-800 px-3 py-2 sm:py-2.5 shadow-2xl transition-all duration-300 cursor-pointer';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="max-w-7xl mx-auto flex items-center justify-between gap-3">
                <div class="flex items-center gap-2.5 min-w-0 flex-1 group">
                    <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded shrink-0">${c.badge || 'Ad'}</span>
                    <span class="text-xs font-bold text-white group-hover:text-amber-300 truncate">${c.title || 'Official Exam Portal Update'}</span>
                    <span class="text-[11px] text-slate-400 hidden md:inline truncate">&mdash; ${c.subtitle || 'Click to explore'}</span>
                </div>
                <div class="flex items-center gap-2 shrink-0">
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="bg-gradient-to-r from-amber-400 to-orange-500 active:scale-95 text-slate-950 font-black text-[11px] px-3.5 py-1.5 rounded-lg shadow-xs hover:scale-105 transition-transform whitespace-nowrap">
                        ${c.ctaText || 'Visit'} &rarr;
                    </a>
                    <button onclick="event.stopPropagation(); window.rozgarSnoozeFloatingAds('bottom_anchor'); document.getElementById('rozgarBottomAnchorAd').remove();" 
                            aria-label="Dismiss Ad" 
                            class="rozgar-ad-close text-slate-400 hover:text-white p-1 rounded-lg text-sm font-bold transition-colors cursor-pointer">
                        &times;
                    </button>
                </div>
            </div>
        `;

        document.body.appendChild(adEl);
    }


    // ========================================================
    // SARKARIRESULT STYLE CATEGORY SLOTS (ADMIT CARD, RESULT, ANSWER KEY)
    // ========================================================

    window.injectCategoryAds = function() {
        const config = getAdConfig();
        if (!config || !config.enabled) return;
        const slots = config.slots || {};
        const c = config.creative || {};

        if (slots.admit_card_slot !== false) {
            renderAdmitCardSlotAd(c);
        }
        if (slots.result_slot !== false) {
            renderResultSlotAd(c);
        }
        if (slots.answer_key_slot !== false) {
            renderAnswerKeySlotAd(c);
        }
        if (slots.in_feed !== false) {
            renderInFeedAd(c);
        }
    };

    // 1. Admit Card Slot (Position 1-2 on Homepage & admit-card.html)
    function renderAdmitCardSlotAd(c) {
        // A. Homepage Admit Card Box (#admitCardsContainer)
        const admitBox = document.getElementById('admitCardsContainer');
        if (admitBox && !document.getElementById('rozgarAdmitCardAd') && admitBox.children.length > 0) {
            const adEl = document.createElement('div');
            adEl.id = 'rozgarAdmitCardAd';
            adEl.className = 'py-2.5 px-3 my-1.5 rounded-xl bg-gradient-to-r from-emerald-500/10 via-amber-500/10 to-transparent border border-emerald-500/30 flex items-center justify-between hover:border-emerald-500/60 transition-all cursor-pointer group';
            adEl.style.touchAction = 'manipulation';
            adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
            adEl.innerHTML = `
                <div class="flex items-center gap-2.5 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white font-black flex items-center justify-center text-[10px] shrink-0 shadow-2xs">
                        AD
                    </div>
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-0.5">
                            <span class="text-[8px] font-black uppercase bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono">${c.badge || 'Sponsored'}</span>
                            <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold truncate">${c.brand || 'Admit Card Direct'}</span>
                        </div>
                        <h4 class="text-xs font-bold text-neutral-900 dark:text-white group-hover:text-blue-600 truncate leading-snug">${c.title || 'Download Exam Admit Card CBT Mock Tests 2026'}</h4>
                    </div>
                </div>
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                   class="ml-2 px-2.5 py-1 rounded-lg bg-gradient-to-r from-emerald-600 to-teal-600 text-white font-black text-[10px] shrink-0 whitespace-nowrap shadow-2xs">
                    ${c.ctaText || 'Check'} &rarr;
                </a>
            `;
            // Insert after 1st admit card (Slot 2)
            const targetChild = admitBox.children[0];
            if (targetChild && targetChild.nextSibling) {
                admitBox.insertBefore(adEl, targetChild.nextSibling);
            } else {
                admitBox.appendChild(adEl);
            }
        }

        // B. Dedicated Admit Card Page (#cardsGridContainer on admit-card.html)
        if (window.location.pathname.includes('admit-card')) {
            const grid = document.getElementById('cardsGridContainer');
            if (grid && !document.getElementById('rozgarAdmitCardGridAd') && grid.children.length > 0) {
                const cardEl = document.createElement('div');
                cardEl.id = 'rozgarAdmitCardGridAd';
                cardEl.className = 'bg-gradient-to-br from-emerald-950/20 via-slate-900/60 to-slate-950 border border-emerald-500/40 rounded-2xl p-5 flex flex-col justify-between transition-all hover:border-emerald-400 shadow-sm group w-full cursor-pointer';
                cardEl.style.touchAction = 'manipulation';
                cardEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
                cardEl.innerHTML = `
                    <div>
                        <div class="flex items-center justify-between gap-2 mb-3">
                            <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-amber-400 text-slate-950 font-mono">SPONSORED</span>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">⭐ Featured Prep</span>
                        </div>
                        <div class="flex items-start gap-3 mb-3">
                            <div class="w-10 h-10 rounded-xl bg-emerald-600 text-white flex items-center justify-center text-lg font-black shrink-0">🎫</div>
                            <h3 class="text-sm font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-2 leading-snug">
                                ${c.title || 'Official Exam Admit Card Mock Tests & Question Paper'}
                            </h3>
                        </div>
                        <p class="text-xs text-slate-300 line-clamp-2 mb-3">${c.subtitle || '10,000+ Practice MCQs, CBT Mock Tests & Live Classes'}</p>
                    </div>
                    <div class="pt-4 border-t border-white/10 flex items-center justify-between gap-2">
                        <span class="text-[11px] font-bold text-emerald-400 flex items-center gap-1"><span>⚡</span> Verified Sponsor</span>
                        <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()" class="bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                            ${c.ctaText || 'Check Now'} &rarr;
                        </a>
                    </div>
                `;
                const targetCard = grid.children[0];
                if (targetCard && targetCard.nextSibling) {
                    grid.insertBefore(cardEl, targetCard.nextSibling);
                } else {
                    grid.appendChild(cardEl);
                }
            }
        }
    }

    // 2. Results Slot (Position 1-2 on Homepage & results.html)
    function renderResultSlotAd(c) {
        // A. Homepage Results Box (#resultsContainer)
        const resBox = document.getElementById('resultsContainer');
        if (resBox && !document.getElementById('rozgarResultAd') && resBox.children.length > 0) {
            const adEl = document.createElement('div');
            adEl.id = 'rozgarResultAd';
            adEl.className = 'py-2.5 px-3 my-1.5 rounded-xl bg-gradient-to-r from-purple-500/10 via-amber-500/10 to-transparent border border-purple-500/30 flex items-center justify-between hover:border-purple-500/60 transition-all cursor-pointer group';
            adEl.style.touchAction = 'manipulation';
            adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
            adEl.innerHTML = `
                <div class="flex items-center gap-2.5 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg bg-purple-600 text-white font-black flex items-center justify-center text-[10px] shrink-0 shadow-2xs">
                        AD
                    </div>
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-0.5">
                            <span class="text-[8px] font-black uppercase bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono">${c.badge || 'Sponsored'}</span>
                            <span class="text-[10px] text-purple-600 dark:text-purple-400 font-bold truncate">${c.brand || 'Result Analysis'}</span>
                        </div>
                        <h4 class="text-xs font-bold text-neutral-900 dark:text-white group-hover:text-purple-600 truncate leading-snug">${c.title || 'Check Exam Scorecard, Merit List & Cut Off Predictor'}</h4>
                    </div>
                </div>
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                   class="ml-2 px-2.5 py-1 rounded-lg bg-gradient-to-r from-purple-600 to-indigo-600 text-white font-black text-[10px] shrink-0 whitespace-nowrap shadow-2xs">
                    ${c.ctaText || 'Check'} &rarr;
                </a>
            `;
            // Insert after 1st result (Slot 2)
            const targetChild = resBox.children[0];
            if (targetChild && targetChild.nextSibling) {
                resBox.insertBefore(adEl, targetChild.nextSibling);
            } else {
                resBox.appendChild(adEl);
            }
        }

        // B. Dedicated Results Page (#cardsGridContainer on results.html)
        if (window.location.pathname.includes('results')) {
            const grid = document.getElementById('cardsGridContainer');
            if (grid && !document.getElementById('rozgarResultGridAd') && grid.children.length > 0) {
                const cardEl = document.createElement('div');
                cardEl.id = 'rozgarResultGridAd';
                cardEl.className = 'bg-gradient-to-br from-purple-950/20 via-slate-900/60 to-slate-950 border border-purple-500/40 rounded-2xl p-5 flex flex-col justify-between transition-all hover:border-purple-400 shadow-sm group w-full cursor-pointer';
                cardEl.style.touchAction = 'manipulation';
                cardEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
                cardEl.innerHTML = `
                    <div>
                        <div class="flex items-center justify-between gap-2 mb-3">
                            <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-amber-400 text-slate-950 font-mono">SPONSORED</span>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-purple-500/20 text-purple-300 border border-purple-500/30">⭐ Score & Merit</span>
                        </div>
                        <div class="flex items-start gap-3 mb-3">
                            <div class="w-10 h-10 rounded-xl bg-purple-600 text-white flex items-center justify-center text-lg font-black shrink-0">🏆</div>
                            <h3 class="text-sm font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-2 leading-snug">
                                ${c.title || 'Official Exam Merit List & Scorecard Predictor'}
                            </h3>
                        </div>
                        <p class="text-xs text-slate-300 line-clamp-2 mb-3">${c.subtitle || 'Check category-wise expected cut off marks & answer analysis.'}</p>
                    </div>
                    <div class="pt-4 border-t border-white/10 flex items-center justify-between gap-2">
                        <span class="text-[11px] font-bold text-purple-400 flex items-center gap-1"><span>⚡</span> Verified Sponsor</span>
                        <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()" class="bg-purple-600 hover:bg-purple-500 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                            ${c.ctaText || 'Check Now'} &rarr;
                        </a>
                    </div>
                `;
                const targetCard = grid.children[0];
                if (targetCard && targetCard.nextSibling) {
                    grid.insertBefore(cardEl, targetCard.nextSibling);
                } else {
                    grid.appendChild(cardEl);
                }
            }
        }
    }

    // 3. Answer Key Slot (Position 1-2 on answer-key.html)
    function renderAnswerKeySlotAd(c) {
        if (window.location.pathname.includes('answer-key')) {
            const grid = document.getElementById('cardsGridContainer');
            if (grid && !document.getElementById('rozgarAnswerKeyGridAd') && grid.children.length > 0) {
                const cardEl = document.createElement('div');
                cardEl.id = 'rozgarAnswerKeyGridAd';
                cardEl.className = 'bg-gradient-to-br from-blue-950/20 via-slate-900/60 to-slate-950 border border-blue-500/40 rounded-2xl p-5 flex flex-col justify-between transition-all hover:border-blue-400 shadow-sm group w-full cursor-pointer';
                cardEl.style.touchAction = 'manipulation';
                cardEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
                cardEl.innerHTML = `
                    <div>
                        <div class="flex items-center justify-between gap-2 mb-3">
                            <span class="text-[10px] font-extrabold uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-amber-400 text-slate-950 font-mono">SPONSORED</span>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded-md bg-blue-500/20 text-blue-300 border border-blue-500/30">⭐ Key & Solutions</span>
                        </div>
                        <div class="flex items-start gap-3 mb-3">
                            <div class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center text-lg font-black shrink-0">🔑</div>
                            <h3 class="text-sm font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-2 leading-snug">
                                ${c.title || 'Official Answer Key & Question Paper Solutions PDF'}
                            </h3>
                        </div>
                        <p class="text-xs text-slate-300 line-clamp-2 mb-3">${c.subtitle || 'Download solved question papers, raise objections & calculate marks.'}</p>
                    </div>
                    <div class="pt-4 border-t border-white/10 flex items-center justify-between gap-2">
                        <span class="text-[11px] font-bold text-blue-400 flex items-center gap-1"><span>⚡</span> Verified Sponsor</span>
                        <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()" class="bg-blue-600 hover:bg-blue-500 text-white font-bold text-xs px-4 py-2 rounded-xl transition-colors shadow-xs">
                            ${c.ctaText || 'View Solutions'} &rarr;
                        </a>
                    </div>
                `;
                const targetCard = grid.children[0];
                if (targetCard && targetCard.nextSibling) {
                    grid.insertBefore(cardEl, targetCard.nextSibling);
                } else {
                    grid.appendChild(cardEl);
                }
            }
        }
    }

    // ========================================================
    // FORMAT 5: IN-FEED NATIVE JOB MATCH CARD
    // ========================================================
    function renderInFeedAd(c) {
        if (document.getElementById('rozgarInFeedAd')) return;

        const container = document.getElementById('latestContainer') || document.querySelector('.divide-y');
        if (!container || !container.children || container.children.length < 3) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarInFeedAd';
        adEl.className = 'py-3 sm:py-3.5 p-3 sm:p-4 rounded-2xl bg-gradient-to-r from-amber-500/5 via-blue-500/5 to-transparent border border-amber-500/25 my-2 hover:border-amber-500/50 transition-all group cursor-pointer';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex items-start sm:items-center justify-between gap-3">
                <div class="flex items-start gap-3 min-w-0 flex-1">
                    ${c.imageUrl ? `
                        <img src="${c.imageUrl}" alt="Sponsored" loading="lazy" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl object-cover shrink-0 border border-amber-300/40 shadow-xs">
                    ` : `
                        <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl bg-amber-100 dark:bg-amber-950/60 text-amber-700 dark:text-amber-400 flex items-center justify-center font-bold text-xs shrink-0 border border-amber-300">
                            AD
                        </div>
                    `}
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-2 mb-1">
                            <span class="text-[9px] font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-1.5 py-0.2 rounded font-mono">${c.badge || 'Sponsored'}</span>
                            <span class="text-[10px] font-bold text-neutral-500 dark:text-slate-400">${c.brand || 'Featured Opportunity'}</span>
                        </div>
                        <h4 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                            ${c.title || 'Exclusive Career Prep & Test Series'}
                        </h4>
                        <p class="text-[11px] text-neutral-500 dark:text-slate-400 mt-0.5 line-clamp-1">${c.subtitle || 'Recommended for Government & Competitive Exam Aspirants'}</p>
                    </div>
                </div>
                <div class="shrink-0 self-center">
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="inline-flex items-center gap-1 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 active:scale-95 text-slate-950 font-black text-xs px-3.5 py-1.5 rounded-xl transition-all shadow-xs whitespace-nowrap">
                        <span>${c.ctaText || 'Check Now'}</span>
                        <span>&rarr;</span>
                    </a>
                </div>
            </div>
        `;

        const targetChild = container.children[0] || container.firstElementChild;
        container.insertBefore(adEl, targetChild.nextSibling);
    }

    // ========================================================
    // FORMAT 6: EDITORIAL NEWS SPONSORED STORY CARD
    // ========================================================
    function renderNewsSponsoredAd(c) {
        if (document.getElementById('rozgarNewsSponsoredAd')) return;

        const newsContainer = document.getElementById('newsList') || document.querySelector('#newsFeedContainer') || document.querySelector('.grid-cols-1.md\\:grid-cols-2');
        if (!newsContainer) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarNewsSponsoredAd';
        adEl.className = 'p-3.5 rounded-2xl bg-slate-900/40 border border-slate-700/60 hover:border-amber-500/60 transition-all cursor-pointer group flex items-start gap-3 my-2';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            ${c.imageUrl ? `
                <img src="${c.imageUrl}" alt="Sponsored News" loading="lazy" class="w-16 h-16 rounded-xl object-cover shrink-0 border border-white/10 group-hover:scale-105 transition-transform">
            ` : ''}
            <div class="min-w-0 flex-1">
                <div class="flex items-center gap-2 mb-1">
                    <span class="text-[8px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono">Sponsored Story</span>
                    <span class="text-[10px] text-slate-400">• Just now</span>
                </div>
                <h4 class="text-xs font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-2 leading-snug">
                    ${c.secondaryTitle || c.title || 'Top Recruitment Preparation Guide 2026 Released'}
                </h4>
                <p class="text-[11px] text-slate-400 mt-1 line-clamp-1">${c.secondarySubtitle || c.subtitle || 'Essential tips and mock tests for upcoming national examinations.'}</p>
            </div>
        `;

        if (newsContainer.firstChild) {
            newsContainer.insertBefore(adEl, newsContainer.firstChild.nextSibling || newsContainer.firstChild);
        } else {
            newsContainer.appendChild(adEl);
        }
    }

    // ========================================================
    // FORMAT 7: POST DETAIL PAGE TOP BREADCRUMB BANNER
    // ========================================================
    function renderPostTopAd(c) {
        if (document.getElementById('rozgarPostTopAd')) return;

        const mainEl = document.querySelector('main');
        if (!mainEl) return;

        const breadcrumb = mainEl.querySelector('nav') || mainEl.firstElementChild;
        if (!breadcrumb) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostTopAd';
        adEl.className = 'mb-5 p-3 sm:p-3.5 rounded-2xl bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-700/40 text-white shadow-xs cursor-pointer hover:border-blue-500 transition-all group';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex flex-col sm:flex-row items-center justify-between gap-3">
                <div class="flex items-center gap-3 min-w-0 w-full sm:w-auto">
                    ${c.imageUrl ? `<img src="${c.imageUrl}" class="w-11 h-11 object-cover rounded-xl shrink-0 border border-white/10">` : ''}
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-0.5">
                            <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono">${c.badge || 'Ad'}</span>
                            <span class="text-[10px] text-amber-300 font-bold">${c.brand || 'Featured Sponsor'}</span>
                        </div>
                        <h4 class="text-xs sm:text-sm font-bold text-white group-hover:text-amber-300 truncate">${c.title || 'Exam Study Material'}</h4>
                    </div>
                </div>
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                   class="w-full sm:w-auto text-center bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 font-black text-xs px-4 py-2 rounded-xl shadow-xs shrink-0 whitespace-nowrap">
                    ${c.ctaText || 'Open Now'} &rarr;
                </a>
            </div>
        `;

        breadcrumb.parentNode.insertBefore(adEl, breadcrumb.nextSibling);
    }

    // ========================================================
    // FORMAT 8: POST MID-ARTICLE FEATURE BOX
    // ========================================================
    function renderPostArticleAd(c) {
        if (document.getElementById('rozgarPostArticleAd')) return;

        const vacancySection = document.querySelector('section.mb-8') || document.querySelector('table');
        if (!vacancySection) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostArticleAd';
        adEl.className = 'my-8 p-4 sm:p-5 rounded-3xl bg-gradient-to-r from-slate-950 via-indigo-950 to-slate-900 border border-indigo-700/50 text-white shadow-md flex flex-col md:flex-row items-center justify-between gap-5 cursor-pointer hover:border-indigo-500 transition-all group';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex items-center gap-3.5 min-w-0 w-full md:w-auto">
                ${c.imageUrl ? `
                    <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-16 h-16 sm:w-20 sm:h-20 object-cover rounded-2xl shrink-0 border border-white/10 shadow-xs">
                ` : ''}
                <div class="min-w-0 flex-1">
                    <div class="flex items-center gap-2 mb-1">
                        <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">${c.badge || 'Sponsored Alert'}</span>
                        <span class="text-xs text-amber-300 font-bold">${c.brand || 'RozgarOne Partner'}</span>
                    </div>
                    <h3 class="text-sm sm:text-base font-black text-white leading-snug group-hover:text-amber-300 transition-colors">${c.title || 'Prepare with India’s Top Exam Study Materials'}</h3>
                    <p class="text-xs text-slate-300 mt-0.5 line-clamp-1">${c.subtitle || '10,000+ Aspirants Practicing Daily Mock Tests'}</p>
                </div>
            </div>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
               class="w-full md:w-auto text-center bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black px-6 py-2.5 rounded-xl text-xs sm:text-sm whitespace-nowrap shadow-md transition-transform hover:scale-105 active:scale-95 shrink-0">
                ${c.ctaText || 'Get Started Now'} &rarr;
            </a>
        `;

        vacancySection.parentNode.insertBefore(adEl, vacancySection);
    }

    // ========================================================
    // FORMAT 9: POST PRE-DOWNLOAD VERIFICATION AD
    // ========================================================
    function renderPostDownloadAd(c) {
        if (document.getElementById('rozgarPostDownloadAd')) return;

        const headings = Array.from(document.querySelectorAll('h2'));
        const linkHeading = headings.find(h => h.textContent.includes('Official Verification') || h.textContent.includes('PDF Downloads') || h.textContent.includes('Important Links'));
        if (!linkHeading) return;

        const targetSection = linkHeading.closest('section') || linkHeading;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostDownloadAd';
        adEl.className = 'mb-4 p-3.5 sm:p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-neutral-900 dark:text-white shadow-xs flex flex-col sm:flex-row items-center justify-between gap-3 cursor-pointer hover:border-amber-500 transition-all group';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex items-center gap-3 min-w-0 w-full sm:w-auto">
                <span class="w-9 h-9 rounded-xl bg-amber-500 text-slate-950 flex items-center justify-center font-black text-sm shrink-0 shadow-xs">
                    ★
                </span>
                <div class="min-w-0 flex-1">
                    <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono mr-1.5">Sponsored</span>
                    <strong class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white group-hover:text-blue-600 transition-colors">${c.title || 'Recommended Practice Tests & Study Notes'}</strong>
                    <p class="text-[11px] text-neutral-500 dark:text-slate-400 truncate">${c.subtitle || 'Click before downloading official PDF notice'}</p>
                </div>
            </div>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
               class="w-full sm:w-auto text-center px-4 py-2 rounded-xl bg-amber-500 hover:bg-amber-600 active:scale-95 text-slate-950 font-black text-xs shrink-0 whitespace-nowrap shadow-xs">
                ${c.ctaText || 'Access Sponsor'} &rarr;
            </a>
        `;

        targetSection.parentNode.insertBefore(adEl, targetSection);
    }

    // ========================================================
    // FORMAT 10: TOAST NOTIFICATION ALERT (Top-Right System Alert)
    // ========================================================
    function renderToastAlertAd(c) {
        if (document.getElementById('rozgarToastAlertAd')) return;

        setTimeout(() => {
            if (document.getElementById('rozgarToastAlertAd')) return;
            if (isFloatingAdSnoozed('toast_alert')) return;

            const toast = document.createElement('div');
            toast.id = 'rozgarToastAlertAd';
            toast.className = 'fixed top-16 right-4 z-50 max-w-sm w-full bg-slate-900/95 backdrop-blur-md border border-amber-500/50 text-white p-3 rounded-2xl shadow-2xl transition-all duration-300 translate-y-[-20px] opacity-0 cursor-pointer group';
            toast.style.touchAction = 'manipulation';
            toast.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
            toast.innerHTML = `
                <div class="flex items-start gap-3">
                    <span class="w-8 h-8 rounded-xl bg-amber-500 text-slate-950 flex items-center justify-center font-bold text-sm shrink-0">🔔</span>
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center justify-between">
                            <span class="text-[9px] font-black uppercase text-amber-400">${c.badge || 'New Opportunity'}</span>
                            <button onclick="event.stopPropagation(); window.rozgarSnoozeFloatingAds('toast_alert'); document.getElementById('rozgarToastAlertAd').remove();"
                                    class="rozgar-ad-close text-slate-400 hover:text-white text-xs p-1 cursor-pointer">&times;</button>
                        </div>
                        <h5 class="text-xs font-bold text-white group-hover:text-amber-300 truncate">${c.title || 'Exam Alert 2026'}</h5>
                        <p class="text-[10px] text-slate-300 line-clamp-1">${c.subtitle || 'Click to view official resources & links'}</p>
                    </div>
                </div>
            `;

            document.body.appendChild(toast);
            setTimeout(() => {
                toast.classList.remove('translate-y-[-20px]', 'opacity-0');
            }, 50);
        }, 3500);
    }

    // ========================================================
    // FORMAT 11: FLOATING ACTION BUBBLE / MINI PILL (Bottom-Left)
    // ========================================================
    function renderFloatingBubbleAd(c) {
        if (document.getElementById('rozgarBubbleAd')) return;

        const bubble = document.createElement('div');
        bubble.id = 'rozgarBubbleAd';
        bubble.className = 'fixed bottom-5 left-4 z-40 flex items-center gap-2 bg-gradient-to-r from-amber-500 to-orange-500 text-slate-950 font-black text-xs px-3.5 py-2 rounded-full shadow-2xl cursor-pointer hover:scale-105 transition-all group';
        bubble.style.touchAction = 'manipulation';
        bubble.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        bubble.innerHTML = `
            <span class="relative flex h-2.5 w-2.5">
                <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-slate-950 opacity-75"></span>
                <span class="relative inline-flex rounded-full h-2.5 w-2.5 bg-slate-950"></span>
            </span>
            <span>🎁 Partner Offer</span>
            <button onclick="event.stopPropagation(); window.rozgarSnoozeFloatingAds('floating_bubble'); document.getElementById('rozgarBubbleAd').remove();"
                    class="rozgar-ad-close ml-1 text-slate-900 hover:text-white text-xs">&times;</button>
        `;

        document.body.appendChild(bubble);
    }

    // ========================================================
    // FORMAT 12: VACANCY TABLE IN-STREAM ROW SPONSOR
    // ========================================================
    function renderTableRowAd(c) {
        if (document.getElementById('rozgarTableRowAd')) return;

        const table = document.querySelector('table tbody');
        if (!table || table.children.length < 2) return;

        const row = document.createElement('tr');
        row.id = 'rozgarTableRowAd';
        row.className = 'bg-amber-500/10 hover:bg-amber-500/20 border-y border-amber-500/30 transition-colors cursor-pointer';
        row.style.touchAction = 'manipulation';
        row.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        
        const colCount = table.children[0].children.length || 3;
        row.innerHTML = `
            <td colspan="${colCount}" class="py-2.5 px-4 text-xs">
                <div class="flex items-center justify-between gap-3">
                    <div class="flex items-center gap-2 min-w-0">
                        <span class="text-[9px] font-black uppercase bg-amber-400 text-slate-950 px-1.5 py-0.2 rounded font-mono">Sponsored</span>
                        <strong class="text-amber-900 dark:text-amber-300 font-bold truncate">${c.title || 'Special Exam Study Material'}</strong>
                    </div>
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="text-[11px] font-black text-amber-600 dark:text-amber-400 underline shrink-0">
                        ${c.ctaText || 'Check Now'} &rarr;
                    </a>
                </div>
            </td>
        `;

        const targetIndex = Math.min(2, table.children.length - 1);
        table.insertBefore(row, table.children[targetIndex]);
    }

    // ========================================================
    // FORMAT 13: MINIMALIST HIGH-CTR TEXT LINK (Clean AdSense Style)
    // ========================================================
    function renderTextLinkAd(c, isPost) {
        if (document.getElementById('rozgarTextLinkAd')) return;

        const parent = isPost ? (document.querySelector('main article') || document.querySelector('main')) : document.querySelector('footer');
        if (!parent) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarTextLinkAd';
        adEl.className = 'max-w-4xl mx-auto my-4 p-3 rounded-xl bg-slate-100 dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-xs cursor-pointer group';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex items-center justify-between text-[9px] text-slate-400 mb-0.5">
                <span>Ad • ${c.brand || 'rozgarone.web.app'}</span>
                <span>ⓘ</span>
            </div>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
               class="text-blue-600 dark:text-blue-400 font-bold hover:underline text-xs sm:text-sm block">
                ${c.title || 'Official Government Examination Resources & Notes'}
            </a>
            <p class="text-[11px] text-slate-600 dark:text-slate-400 mt-0.5">${c.subtitle || 'Practice mock questions, download study materials, and access syllabus guides.'}</p>
        `;

        if (isPost) {
            parent.appendChild(adEl);
        } else {
            parent.parentNode.insertBefore(adEl, parent);
        }
    }

    // ========================================================
    // FORMAT 14: SIDEBAR MODERN SKYSCRAPER WIDGET (Desktop)
    // ========================================================
    function renderSidebarSkyscraper(c) {
        if (document.getElementById('rozgarSidebarAd')) return;

        const sidebars = document.querySelectorAll('aside, .w-full.lg\\:w-80, .space-y-6');
        if (!sidebars || sidebars.length === 0) return;

        const targetSidebar = sidebars[0];
        const adEl = document.createElement('div');
        adEl.id = 'rozgarSidebarAd';
        adEl.className = 'p-4 rounded-3xl bg-slate-900 border border-slate-800 text-white shadow-xs overflow-hidden relative group my-4 cursor-pointer hover:border-slate-700 transition-all';
        adEl.style.touchAction = 'manipulation';
        adEl.setAttribute('onclick', `window.rozgarAdNavigate('${c.targetUrl || '#'}', event)`);
        adEl.innerHTML = `
            <div class="flex items-center justify-between mb-2.5 text-[10px]">
                <span class="font-black bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded uppercase tracking-wider">${c.badge || 'Sponsored'}</span>
                <span class="text-slate-400 font-semibold">${c.brand || 'Partner'}</span>
            </div>
            ${c.imageUrl ? `
                <div class="block overflow-hidden rounded-2xl mb-3">
                    <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-full h-36 object-cover group-hover:scale-105 transition-transform duration-300">
                </div>
            ` : ''}
            <h4 class="text-xs sm:text-sm font-bold text-white group-hover:text-amber-300 transition-colors mb-1 line-clamp-2">
                ${c.title || 'High Quality Exam Series'}
            </h4>
            <p class="text-[11px] text-slate-400 leading-relaxed mb-3 line-clamp-2">${c.subtitle || 'Study materials, current affairs, and mock questions designed by exam toppers.'}</p>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
               class="w-full inline-flex items-center justify-center gap-1.5 py-2.5 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 hover:opacity-95 active:scale-95 text-slate-950 font-black text-xs transition-transform shadow-xs">
                <span>${c.ctaText || 'Get Access Now'}</span>
                <span>&rarr;</span>
            </a>
        `;

        targetSidebar.appendChild(adEl);
    }

    // ========================================================
    // FORMAT 15: INTERACTIVE 2-CARD FLIPPER / CAROUSEL
    // ========================================================
    function renderCardCarousel(c) {
        if (document.getElementById('rozgarCarouselAd')) return;

        const main = document.querySelector('main');
        if (!main) return;

        const carousel = document.createElement('div');
        carousel.id = 'rozgarCarouselAd';
        carousel.className = 'max-w-7xl mx-auto px-4 my-6';
        carousel.innerHTML = `
            <div class="relative bg-gradient-to-r from-indigo-950 via-slate-900 to-slate-950 border border-indigo-700/40 rounded-3xl p-4 sm:p-5 text-white shadow-lg overflow-hidden group cursor-pointer"
                 style="touch-action: manipulation;" onclick="window.rozgarAdNavigate('${c.targetUrl || '#'}', event)">
                <div class="flex items-center justify-between mb-3">
                    <div class="flex items-center gap-2">
                        <span class="text-[9px] font-black uppercase bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">Special Partner Showcase</span>
                        <span class="text-xs text-indigo-300 font-bold">${c.brand || 'RozgarOne Academy'}</span>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <span id="carouselDot1" class="w-2.5 h-2.5 rounded-full bg-amber-400 transition-colors"></span>
                        <span id="carouselDot2" class="w-2.5 h-2.5 rounded-full bg-slate-700 transition-colors"></span>
                    </div>
                </div>

                <div id="carouselSlide1" class="transition-opacity duration-300 flex flex-col sm:flex-row items-center justify-between gap-4">
                    <div class="min-w-0 flex-1">
                        <h4 class="text-sm sm:text-base font-black text-white group-hover:text-amber-300 transition-colors">${c.title || '10,000+ Exam Mock Tests'}</h4>
                        <p class="text-xs text-slate-300 mt-1">${c.subtitle || 'Practice full-length test series with real exam interface & bilingual solutions.'}</p>
                    </div>
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 font-black text-xs shrink-0">
                        ${c.ctaText || 'Start Test'} &rarr;
                    </a>
                </div>

                <div id="carouselSlide2" class="hidden transition-opacity duration-300 flex flex-col sm:flex-row items-center justify-between gap-4">
                    <div class="min-w-0 flex-1">
                        <h4 class="text-sm sm:text-base font-black text-white group-hover:text-amber-300 transition-colors">${c.secondaryTitle || 'Free Previous Year Solved Papers & GK'}</h4>
                        <p class="text-xs text-slate-300 mt-1">${c.secondarySubtitle || 'Comprehensive exam guides, syllabus PDFs, and topper handwritten notes.'}</p>
                    </div>
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="event.stopPropagation()"
                       class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-emerald-400 to-teal-500 text-slate-950 font-black text-xs shrink-0">
                        ${c.secondaryCta || 'Download PDF'} &rarr;
                    </a>
                </div>
            </div>
        `;

        if (main.children.length > 2) {
            main.insertBefore(carousel, main.children[2]);
        } else {
            main.appendChild(carousel);
        }

        // Automatic slide flip every 5 seconds
        let currentSlide = 1;
        setInterval(() => {
            const s1 = document.getElementById('carouselSlide1');
            const s2 = document.getElementById('carouselSlide2');
            const d1 = document.getElementById('carouselDot1');
            const d2 = document.getElementById('carouselDot2');
            if (!s1 || !s2) return;

            if (currentSlide === 1) {
                s1.classList.add('hidden');
                s2.classList.remove('hidden');
                if (d1) d1.className = 'w-2.5 h-2.5 rounded-full bg-slate-700 transition-colors';
                if (d2) d2.className = 'w-2.5 h-2.5 rounded-full bg-amber-400 transition-colors';
                currentSlide = 2;
            } else {
                s2.classList.add('hidden');
                s1.classList.remove('hidden');
                if (d1) d1.className = 'w-2.5 h-2.5 rounded-full bg-amber-400 transition-colors';
                if (d2) d2.className = 'w-2.5 h-2.5 rounded-full bg-slate-700 transition-colors';
                currentSlide = 1;
            }
        }, 5000);
    }

    // ========================================================
    // FORMAT 16: INTERSTITIAL TRANSITION MODAL (Optional)
    // ========================================================
    function setupInterstitialAd(c) {
        if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;
        setTimeout(() => {
            if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;
            if (isFloatingAdSnoozed('interstitial')) return;
            showInterstitialModal(c);
        }, 4000);
    }

    function showInterstitialModal(c) {
        if (document.getElementById('rozgarInterstitialModal')) return;

        const modal = document.createElement('div');
        modal.id = 'rozgarInterstitialModal';
        modal.className = 'fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4 transition-opacity duration-300';
        modal.innerHTML = `
            <div class="bg-slate-900 border border-slate-800 rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl relative text-center">
                <button onclick="closeInterstitial()" aria-label="Close" 
                        class="rozgar-ad-close absolute top-4 right-4 w-8 h-8 rounded-full bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm font-bold flex items-center justify-center transition-colors cursor-pointer">
                    &times;
                </button>
                <div class="flex items-center justify-center gap-2 mb-3">
                    <span class="text-[10px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">${c.badge || 'Sponsored Message'}</span>
                </div>
                ${c.imageUrl ? `
                    <img src="${c.imageUrl}" alt="Sponsored" class="w-full h-44 object-cover rounded-2xl mb-4 border border-slate-800">
                ` : ''}
                <h3 class="text-base sm:text-lg font-black text-white mb-2">${c.title || 'Boost Your Exam Score with Top Tools'}</h3>
                <p class="text-xs text-slate-400 mb-6 leading-relaxed">${c.subtitle || 'Access CBT mock tests, previous year papers, and live classes.'}</p>
                <div class="flex items-center gap-3">
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" onclick="closeInterstitial()"
                       class="flex-1 py-3 rounded-2xl bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 text-slate-950 font-black text-xs sm:text-sm shadow-md transition-transform hover:scale-105 active:scale-95">
                        ${c.ctaText || 'Check It Out'} &rarr;
                    </a>
                    <button onclick="closeInterstitial()" class="px-4 py-3 rounded-2xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs cursor-pointer">
                        Skip
                    </button>
                </div>
            </div>
        `;

        document.body.appendChild(modal);
        sessionStorage.setItem('rozgar_interstitial_seen', 'true');
    }

    window.closeInterstitial = function() {
        const m = document.getElementById('rozgarInterstitialModal');
        if (m) m.remove();
        window.rozgarSnoozeFloatingAds('interstitial');
    };

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initAds);
    } else {
        initAds();
    }
})();
