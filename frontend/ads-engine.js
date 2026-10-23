/**
 * RozgarOne Smart Ads & Monetization Engine
 * Google AdSense-style responsive ad rendering
 * Controlled via Admin Panel (/admin.html)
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

    function initAds() {
        const config = getAdConfig();
        if (!config || !config.enabled) return;

        const slots = config.slots || {};
        const creative = config.creative || {};

        if (slots.top_leaderboard) {
            renderTopLeaderboard(creative);
        }

        if (slots.in_feed) {
            renderInFeedAd(creative);
        }

        if (slots.sidebar) {
            renderSidebarAd(creative);
        }

        if (slots.bottom_anchor) {
            renderBottomAnchorAd(creative);
        }

        if (slots.post_article) {
            renderPostArticleAd(creative);
        }

        if (slots.interstitial) {
            setupInterstitialAd(creative);
        }
    }

    // 1. TOP LEADERBOARD AD (Responsive: 728x90 desktop / fluid mobile)
    function renderTopLeaderboard(c) {
        if (document.getElementById('rozgarTopAd')) return;

        const targetContainer = document.querySelector('header') || document.body.firstElementChild;
        if (!targetContainer) return;

        const adEl = document.createElement('aside');
        adEl.id = 'rozgarTopAd';
        adEl.setAttribute('aria-label', 'Advertisement');
        adEl.className = 'w-full max-w-7xl mx-auto px-4 sm:px-6 my-3 transition-all duration-300';
        adEl.innerHTML = `
            <div class="relative rounded-2xl overflow-hidden bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white border border-indigo-800/40 shadow-xs hover:border-indigo-600/60 transition-all group">
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" class="flex flex-col sm:flex-row items-center justify-between p-2.5 sm:p-3.5 gap-3">
                    <div class="flex items-center gap-3 min-w-0 flex-1">
                        ${c.imageUrl ? `
                            <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-14 h-14 sm:w-16 sm:h-16 object-cover rounded-xl shrink-0 border border-white/10 shadow-xs">
                        ` : ''}
                        <div class="min-w-0">
                            <div class="flex items-center gap-2 mb-0.5">
                                <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded">${c.badge || 'Ad'}</span>
                                <span class="text-[11px] text-indigo-300 font-semibold truncate">${c.brand || 'Featured Partner'}</span>
                            </div>
                            <h4 class="text-xs sm:text-sm font-bold text-white group-hover:text-amber-300 transition-colors line-clamp-1 leading-snug">${c.title || 'Special Career Opportunity'}</h4>
                            <p class="text-[11px] text-slate-300 line-clamp-1 hidden sm:block">${c.subtitle || 'Click to discover verified study material, job alerts & official opportunities'}</p>
                        </div>
                    </div>
                    <div class="flex items-center gap-2 shrink-0 self-end sm:self-center">
                        <span class="inline-flex items-center gap-1 bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 font-black text-xs px-3.5 py-1.5 rounded-xl shadow-xs transition-transform group-hover:scale-105">
                            <span>${c.ctaText || 'Learn More'}</span>
                            <span>&rarr;</span>
                        </span>
                    </div>
                </a>
                <button onclick="document.getElementById('rozgarTopAd').remove()" aria-label="Close Ad" 
                        class="absolute top-1.5 right-1.5 w-5 h-5 rounded-full bg-slate-950/60 hover:bg-slate-900 text-slate-400 hover:text-white text-[10px] flex items-center justify-center transition-colors">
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

    // 2. IN-FEED NATIVE AD (Blends inside job cards seamlessly)
    function renderInFeedAd(c) {
        if (document.getElementById('rozgarInFeedAd')) return;

        const container = document.getElementById('latestContainer') || document.querySelector('.divide-y');
        if (!container || !container.children || container.children.length < 3) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarInFeedAd';
        adEl.className = 'py-3 sm:py-3.5 p-3 sm:p-4 rounded-2xl bg-gradient-to-r from-amber-500/5 via-blue-500/5 to-transparent border border-amber-500/25 my-2 hover:border-amber-500/50 transition-all group';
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
                            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored">${c.title || 'Exclusive Career Prep & Test Series'}</a>
                        </h4>
                        <p class="text-[11px] text-neutral-500 dark:text-slate-400 mt-0.5 line-clamp-1">${c.subtitle || 'Recommended for Government & Competitive Exam Aspirants'}</p>
                    </div>
                </div>
                <div class="shrink-0 self-center">
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" 
                       class="inline-flex items-center gap-1 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 text-slate-950 font-black text-xs px-3.5 py-1.5 rounded-xl transition-all shadow-xs whitespace-nowrap">
                        <span>${c.ctaText || 'Check Now'}</span>
                        <span>&rarr;</span>
                    </a>
                </div>
            </div>
        `;

        // Insert after 3rd child
        const targetChild = container.children[2] || container.children[0];
        container.insertBefore(adEl, targetChild.nextSibling);
    }

    // 3. SIDEBAR AD (300x250 standard format)
    function renderSidebarAd(c) {
        if (document.getElementById('rozgarSidebarAd')) return;

        const sidebars = document.querySelectorAll('aside, .w-full.lg\\:w-80, .space-y-6');
        if (!sidebars || sidebars.length === 0) return;

        const targetSidebar = sidebars[0];
        const adEl = document.createElement('div');
        adEl.id = 'rozgarSidebarAd';
        adEl.className = 'p-4 rounded-3xl bg-slate-900 border border-slate-800 text-white shadow-xs overflow-hidden relative group my-4';
        adEl.innerHTML = `
            <div class="flex items-center justify-between mb-2.5 text-[10px]">
                <span class="font-black bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded uppercase tracking-wider">${c.badge || 'Sponsored'}</span>
                <span class="text-slate-400 font-semibold">${c.brand || 'Partner'}</span>
            </div>
            ${c.imageUrl ? `
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" class="block overflow-hidden rounded-2xl mb-3">
                    <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-full h-36 object-cover group-hover:scale-105 transition-transform duration-300">
                </a>
            ` : ''}
            <h4 class="text-xs sm:text-sm font-bold text-white group-hover:text-amber-300 transition-colors mb-1 line-clamp-2">
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored">${c.title || 'High Quality Exam Series'}</a>
            </h4>
            <p class="text-[11px] text-slate-400 leading-relaxed mb-3 line-clamp-2">${c.subtitle || 'Study materials, current affairs, and mock questions designed by exam toppers.'}</p>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" 
               class="w-full inline-flex items-center justify-center gap-1.5 py-2.5 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 hover:opacity-95 text-slate-950 font-black text-xs transition-transform active:scale-95 shadow-xs">
                <span>${c.ctaText || 'Get Access Now'}</span>
                <span>&rarr;</span>
            </a>
        `;

        targetSidebar.appendChild(adEl);
    }

    // 4. BOTTOM FLOATING ANCHOR AD (Non-intrusive with ✕ dismiss)
    function renderBottomAnchorAd(c) {
        if (document.getElementById('rozgarBottomAnchorAd')) return;
        if (sessionStorage.getItem('rozgar_anchor_closed') === 'true') return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarBottomAnchorAd';
        adEl.className = 'fixed bottom-0 left-0 right-0 z-40 bg-slate-950/95 backdrop-blur-md border-t border-slate-800 px-3 py-2 sm:py-2.5 shadow-2xl transition-all duration-300';
        adEl.innerHTML = `
            <div class="max-w-7xl mx-auto flex items-center justify-between gap-3">
                <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" class="flex items-center gap-2.5 min-w-0 flex-1 group">
                    <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded shrink-0">${c.badge || 'Ad'}</span>
                    <span class="text-xs font-bold text-white group-hover:text-amber-300 truncate">${c.title || 'Official Exam Portal Update'}</span>
                    <span class="text-[11px] text-slate-400 hidden md:inline truncate">&mdash; ${c.subtitle || 'Click to explore'}</span>
                </a>
                <div class="flex items-center gap-2 shrink-0">
                    <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" 
                       class="bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 font-black text-[11px] px-3 py-1.5 rounded-lg shadow-xs hover:scale-105 transition-transform whitespace-nowrap">
                        ${c.ctaText || 'Visit'} &rarr;
                    </a>
                    <button onclick="dismissAnchorAd()" aria-label="Dismiss Ad" 
                            class="text-slate-400 hover:text-white p-1 rounded-lg text-sm font-bold transition-colors">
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

    // 5. POST IN-ARTICLE AD (Inside posts between dates and vacancies)
    function renderPostArticleAd(c) {
        if (document.getElementById('rozgarPostArticleAd')) return;

        // Check if inside post page
        const isPost = window.location.pathname.includes('/posts/');
        if (!isPost) return;

        const vacancySection = document.querySelector('section.mb-8') || document.querySelector('table');
        if (!vacancySection) return;

        const adEl = document.createElement('div');
        adEl.id = 'rozgarPostArticleAd';
        adEl.className = 'my-8 p-4 sm:p-5 rounded-3xl bg-gradient-to-r from-blue-950 via-slate-900 to-indigo-950 border border-blue-800/40 text-white shadow-md flex flex-col md:flex-row items-center justify-between gap-5';
        adEl.innerHTML = `
            <div class="flex items-center gap-3.5 min-w-0">
                ${c.imageUrl ? `
                    <img src="${c.imageUrl}" alt="${c.title || 'Ad'}" loading="lazy" class="w-16 h-16 sm:w-20 sm:h-20 object-cover rounded-2xl shrink-0 border border-white/10 shadow-xs">
                ` : ''}
                <div>
                    <div class="flex items-center gap-2 mb-1">
                        <span class="text-[9px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 px-2 py-0.5 rounded font-mono">${c.badge || 'Sponsored Alert'}</span>
                        <span class="text-xs text-amber-300 font-bold">${c.brand || 'RozgarOne Partner'}</span>
                    </div>
                    <h3 class="text-sm sm:text-base font-black text-white leading-snug">${c.title || 'Prepare with India’s Top Exam Study Materials'}</h3>
                    <p class="text-xs text-slate-300 mt-0.5 line-clamp-1">${c.subtitle || '10,000+ Aspirants Practicing Daily Mock Tests'}</p>
                </div>
            </div>
            <a href="${c.targetUrl || '#'}" target="_blank" rel="noopener sponsored" 
               class="bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black px-6 py-2.5 rounded-xl text-xs sm:text-sm whitespace-nowrap shadow-md transition-transform hover:scale-105 active:scale-95 shrink-0">
                ${c.ctaText || 'Get Started Now'} &rarr;
            </a>
        `;

        vacancySection.parentNode.insertBefore(adEl, vacancySection);
    }

    // 6. INTERSTITIAL AD (When navigating to new pages)
    function setupInterstitialAd(c) {
        if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;

        // Trigger after 4 seconds of reading or on external click
        setTimeout(() => {
            if (sessionStorage.getItem('rozgar_interstitial_seen') === 'true') return;
            showInterstitialModal(c);
        }, 5000);
    }

    function showInterstitialModal(c) {
        if (document.getElementById('rozgarInterstitialModal')) return;

        const modal = document.createElement('div');
        modal.id = 'rozgarInterstitialModal';
        modal.className = 'fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4 transition-opacity duration-300';
        modal.innerHTML = `
            <div class="bg-slate-900 border border-slate-800 rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl relative text-center">
                <button onclick="closeInterstitial()" aria-label="Close" 
                        class="absolute top-4 right-4 w-8 h-8 rounded-full bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm font-bold flex items-center justify-center transition-colors">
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
                       class="flex-1 py-3 rounded-2xl bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 text-slate-950 font-black text-xs sm:text-sm shadow-md transition-transform hover:scale-105">
                        ${c.ctaText || 'Check It Out'} &rarr;
                    </a>
                    <button onclick="closeInterstitial()" class="px-4 py-3 rounded-2xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs">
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
