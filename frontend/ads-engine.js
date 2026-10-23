/**
 * RozgarOne Smart Ads & Monetization Engine (v2.0)
 * Google AdSense-style responsive ad rendering
 * Controlled via RozgarOne Admin Console (/admin.html)
 */

(function() {
    'use strict';

    function getAdConfig() {
        try {
            const saved = localStorage.getItem('rozgar_custom_ads');
            if (saved) return JSON.parse(saved);
        } catch(e) {}
        return window.ROZGAR_ADS_CONFIG || window.ROZGAR_DEFAULT_ADS || null;
    }

    // Helper to safely navigate to target URL on touch / mobile
    window.rozgarAdNavigate = function(url, e) {
        if (e && e.target && e.target.closest('button')) {
            // Clicked on a close / minimize button, do not navigate
            return;
        }
        if (url && url !== '#') {
            window.open(url, '_blank', 'noopener,noreferrer');
        }
    };

    function initAds() {
        const config = getAdConfig();
        if (!config || !config.enabled) return;

        const slots = config.slots || {};
        const c = config.creative || {};
        const isPost = window.location.pathname.includes('/posts/');

        // 1. Homepage & General Slots
        if (slots.top_leaderboard) {
            renderTopLeaderboard(c);
        }

        if (slots.in_feed && !isPost) {
            renderInFeedAd(c);
        }

        if (slots.sidebar) {
            renderSidebarAd(c);
        }

        if (slots.bottom_anchor) {
            renderBottomAnchorAd(c);
        }

        // 2. Creative Slide-In Corner Drawer ("Side se nikalne wala ad")
        if (slots.slide_drawer) {
            renderSlideDrawerAd(c);
        }

        // 3. Post Detail Page Dedicated Slots
        if (isPost) {
            if (slots.post_top !== false) {
                renderPostTopAd(c);
            }
            if (slots.post_article !== false) {
                renderPostArticleAd(c);
            }
            if (slots.post_download !== false) {
                renderPostDownloadAd(c);
            }
        }

        // 4. Interstitial Modal (if enabled)
        if (slots.interstitial) {
            setupInterstitialAd(c);
        }
    }

    // ========================================================
    // 1. TOP LEADERBOARD AD (Responsive: 728x90 desktop / fluid mobile)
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
                 onclick="window.rozgarAdNavigate('${c.targetUrl || '#'}', event)">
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
                <button onclick="event.stopPropagation(); document.getElementById('rozgarTopAd').remove();" aria-label="Close Ad" 
                        class="absolute top-1 right-1 w-6 h-6 rounded-full bg-slate-950/70 hover:bg-slate-900 text-slate-400 hover:text-white text-xs flex items-center justify-center transition-colors z-30 cursor-pointer">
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
    // 2. CREATIVE SLIDE-IN CORNER DRAWER AD ("Side se nikalne wala card")
    // ========================================================
    function renderSlideDrawerAd(c) {
        if (document.getElementById('rozgarSlideDrawerAd')) return;
        if (sessionStorage.getItem('rozgar_drawer_closed') === 'true') return;

        // Slide in smoothly after 1.8 seconds of reading
        setTimeout(() => {
            if (document.getElementById('rozgarSlideDrawerAd')) return;
            if (sessionStorage.getItem('rozgar_drawer_closed') === 'true') return;

            const drawer = document.createElement('div');
            drawer.id = 'rozgarSlideDrawerAd';
            drawer.className = 'fixed bottom-4 right-3 sm:right-5 z-40 max-w-[340px] sm:max-w-[360px] w-full transition-all duration-500 ease-out translate-x-full';
            drawer.innerHTML = `
                <!-- Expanded Slide-in Card -->
                <div id="drawerExpandedCard" class="bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 text-white rounded-3xl p-4 sm:p-4.5 border border-amber-500/40 shadow-2xl relative overflow-hidden group cursor-pointer hover:border-amber-400 transition-all"
                     onclick="window.rozgarAdNavigate('${c.targetUrl || '#'}', event)">
                    
                    <div class="flex items-center justify-between pb-2.5 mb-2.5 border-b border-white/10 text-[10px]">
                        <div class="flex items-center gap-1.5">
                            <span class="font-black bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono uppercase">${c.badge || 'Sponsored'}</span>
                            <span class="text-amber-300 font-bold">⭐ Recommended Sponsor</span>
                        </div>
                        <div class="flex items-center gap-1">
                            <button onclick="event.stopPropagation(); toggleDrawerMinimize(true);" title="Minimize" class="w-5 h-5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center justify-center font-bold text-xs cursor-pointer">
                                &minus;
                            </button>
                            <button onclick="event.stopPropagation(); closeSlideDrawerPermanently();" title="Close" class="w-5 h-5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center justify-center font-bold text-xs cursor-pointer">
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
        sessionStorage.setItem('rozgar_drawer_closed', 'true');
    };

    // ========================================================
    // 3. POST PAGE DEDICATED SLOTS (Top, Mid-Article & Pre-Download)
    // ========================================================
    
    // Top Post Ad (Right below Breadcrumb)
    function renderPostTopAd(c) {
        if (document.getElementById('rozgarPostTopAd')) return;

        const mainEl = document.querySelector('main');
        if (!mainEl) return;

        const breadcrumb = mainEl.querySelector('nav') || mainEl.firstElementChild;
        if (!breadcrumb) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostTopAd';
        adEl.className = 'mb-5 p-3 sm:p-3.5 rounded-2xl bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-700/40 text-white shadow-xs cursor-pointer hover:border-blue-500 transition-all group'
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

    // Mid-Article Post Ad (Between Dates/Fees boxes & Vacancy section)
    function renderPostArticleAd(c) {
        if (document.getElementById('rozgarPostArticleAd')) return;

        const vacancySection = document.querySelector('section.mb-8') || document.querySelector('table');
        if (!vacancySection) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostArticleAd';
        adEl.className = 'my-8 p-4 sm:p-5 rounded-3xl bg-gradient-to-r from-slate-950 via-indigo-950 to-slate-900 border border-indigo-700/50 text-white shadow-md flex flex-col md:flex-row items-center justify-between gap-5 cursor-pointer hover:border-indigo-500 transition-all group';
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

    // Pre-Download Links Ad (Right above Official Verification Links & PDF table)
    function renderPostDownloadAd(c) {
        if (document.getElementById('rozgarPostDownloadAd')) return;

        // Find official links section
        const headings = Array.from(document.querySelectorAll('h2'));
        const linkHeading = headings.find(h => h.textContent.includes('Official Verification') || h.textContent.includes('PDF Downloads'));
        if (!linkHeading) return;

        const targetSection = linkHeading.closest('section') || linkHeading;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostDownloadAd';
        adEl.className = 'mb-4 p-3.5 sm:p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-neutral-900 dark:text-white shadow-xs flex flex-col sm:flex-row items-center justify-between gap-3 cursor-pointer hover:border-amber-500 transition-all group';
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
    // 4. IN-FEED NATIVE AD (Job listings between cards)
    // ========================================================
    function renderInFeedAd(c) {
        if (document.getElementById('rozgarInFeedAd')) return;

        const container = document.getElementById('latestContainer') || document.querySelector('.divide-y');
        if (!container || !container.children || container.children.length < 3) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarInFeedAd';
        adEl.className = 'py-3 sm:py-3.5 p-3 sm:p-4 rounded-2xl bg-gradient-to-r from-amber-500/5 via-blue-500/5 to-transparent border border-amber-500/25 my-2 hover:border-amber-500/50 transition-all group cursor-pointer';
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

        const targetChild = container.children[2] || container.children[0];
        container.insertBefore(adEl, targetChild.nextSibling);
    }

    // ========================================================
    // 5. SIDEBAR AD (300x250)
    // ========================================================
    function renderSidebarAd(c) {
        if (document.getElementById('rozgarSidebarAd')) return;

        const sidebars = document.querySelectorAll('aside, .w-full.lg\\:w-80, .space-y-6');
        if (!sidebars || sidebars.length === 0) return;

        const targetSidebar = sidebars[0];
        const adEl = document.createElement('div');
        adEl.id = 'rozgarSidebarAd';
        adEl.className = 'p-4 rounded-3xl bg-slate-900 border border-slate-800 text-white shadow-xs overflow-hidden relative group my-4 cursor-pointer hover:border-slate-700 transition-all';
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
    // 6. BOTTOM FLOATING ANCHOR AD
    // ========================================================
    function renderBottomAnchorAd(c) {
        if (document.getElementById('rozgarBottomAnchorAd')) return;
        if (sessionStorage.getItem('rozgar_anchor_closed') === 'true') return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarBottomAnchorAd';
        adEl.className = 'fixed bottom-0 left-0 right-0 z-30 bg-slate-950/95 backdrop-blur-md border-t border-slate-800 px-3 py-2 sm:py-2.5 shadow-2xl transition-all duration-300 cursor-pointer';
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
                    <button onclick="event.stopPropagation(); dismissAnchorAd();" aria-label="Dismiss Ad" 
                            class="text-slate-400 hover:text-white p-1 rounded-lg text-sm font-bold transition-colors cursor-pointer">
                        &times;
                    </button>
                </div>
            </div>
        `;

        document.body.appendChild(adEl);
    }

    window.dismissAnchorAd = function() {
        const el = document.getElementById('rozgarBottomAnchorAd');
        if (el) el.remove();
        sessionStorage.setItem('rozgar_anchor_closed', 'true');
    };

    // ========================================================
    // 7. INTERSTITIAL MODAL
    // ========================================================
    function setupInterstitialAd(c) {
        if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;
        setTimeout(() => {
            if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;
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
                        class="absolute top-4 right-4 w-8 h-8 rounded-full bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm font-bold flex items-center justify-center transition-colors cursor-pointer">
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
    };

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initAds);
    } else {
        initAds();
    }
})();
