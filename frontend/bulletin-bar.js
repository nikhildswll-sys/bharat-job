/**
 * RozgarOne — Dynamic 3-Hour Top Trending Bulletins Bar
 * - Changes vibrant professional color themes every 3 hours (8 distinct themes in 24 hours)
 * - Multi-Feature Ticker: Cycles seamlessly between 16 Candidate Tools, Live Video Classes, 
 *   Daily Exam E-Paper, Trending Govt Jobs, and Live Market Hub.
 * - Dynamic Left Badge: Rotates between 🔥 TRENDING, 🛠️ 16 TOOLS, 🎥 LIVE PREP, 📰 E-PAPER, and 📈 BHARAT HUB
 * - Smooth ticker marquee with pause-on-hover & mobile responsive layout
 * - Auto-mounts directly above the header
 */
(function() {
    // 8 distinct 3-hour color themes tailored for RozgarOne
    const COLOR_THEMES = [
        { // Slot 0: 00:00 - 02:59 (Midnight Indigo)
            name: "Midnight Indigo",
            bg: "linear-gradient(90deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%)",
            border: "rgba(99, 102, 241, 0.3)",
            badgeBg: "#4f46e5",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.12)",
            text: "#f8fafc",
            linkHover: "#a5b4fc"
        },
        { // Slot 1: 03:00 - 05:59 (Deep Royal Violet)
            name: "Deep Royal Violet",
            bg: "linear-gradient(90deg, #2e1065 0%, #4c1d95 50%, #2e1065 100%)",
            border: "rgba(168, 85, 247, 0.3)",
            badgeBg: "#9333ea",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.12)",
            text: "#faf5ff",
            linkHover: "#d8b4fe"
        },
        { // Slot 2: 06:00 - 08:59 (Morning Crimson Ruby)
            name: "Crimson Ruby",
            bg: "linear-gradient(90deg, #881337 0%, #be123c 50%, #881337 100%)",
            border: "rgba(244, 63, 94, 0.3)",
            badgeBg: "#e11d48",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.14)",
            text: "#fff1f2",
            linkHover: "#fecdd3"
        },
        { // Slot 3: 09:00 - 11:59 (Morning Oceanic Azure)
            name: "Oceanic Azure",
            bg: "linear-gradient(90deg, #0c4a6e 0%, #0284c7 50%, #0c4a6e 100%)",
            border: "rgba(56, 189, 248, 0.3)",
            badgeBg: "#0284c7",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.15)",
            text: "#f0f9ff",
            linkHover: "#bae6fd"
        },
        { // Slot 4: 12:00 - 14:59 (Afternoon Emerald Jade)
            name: "Emerald Jade",
            bg: "linear-gradient(90deg, #064e3b 0%, #047857 50%, #064e3b 100%)",
            border: "rgba(52, 211, 153, 0.3)",
            badgeBg: "#059669",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.14)",
            text: "#ecfdf5",
            linkHover: "#a7f3d0"
        },
        { // Slot 5: 15:00 - 17:59 (Sunset Amber Copper)
            name: "Sunset Amber",
            bg: "linear-gradient(90deg, #78350f 0%, #b45309 50%, #78350f 100%)",
            border: "rgba(251, 191, 36, 0.3)",
            badgeBg: "#d97706",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.14)",
            text: "#fffbeb",
            linkHover: "#fde68a"
        },
        { // Slot 6: 18:00 - 20:59 (Evening Cobalt Sapphire)
            name: "Cobalt Sapphire",
            bg: "linear-gradient(90deg, #1e3a8a 0%, #2563eb 50%, #1e3a8a 100%)",
            border: "rgba(96, 165, 250, 0.3)",
            badgeBg: "#2563eb",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.14)",
            text: "#eff6ff",
            linkHover: "#bfdbfe"
        },
        { // Slot 7: 21:00 - 23:59 (Onyx Slate & Graphite)
            name: "Onyx Slate",
            bg: "linear-gradient(90deg, #18181b 0%, #27272a 50%, #18181b 100%)",
            border: "rgba(161, 161, 170, 0.25)",
            badgeBg: "#3f3f46",
            badgeText: "#ffffff",
            tagBg: "rgba(255, 255, 255, 0.12)",
            text: "#fafafa",
            linkHover: "#e4e4e7"
        }
    ];

    // Rotating Category Badges for Top Left
    const ROTATING_BADGES = [
        { icon: "🔥", label: "TRENDING", bg: "#e11d48", linkText: "View Jobs &rarr;", linkUrl: "trending.html" },
        { icon: "🛠️", label: "16 TOOLS", bg: "#059669", linkText: "All Tools &rarr;", linkUrl: "tools.html" },
        { icon: "🎥", label: "LIVE PREP", bg: "#4f46e5", linkText: "Free CBT &rarr;", linkUrl: "prep.html" },
        { icon: "📰", label: "E-PAPER", bg: "#d97706", linkText: "Read Daily &rarr;", linkUrl: "news.html" },
        { icon: "📈", label: "BHARAT HUB", bg: "#0284c7", linkText: "Live Rates &rarr;", linkUrl: "market.html" }
    ];
    let activeBadgeIdx = 0;

    // Determine path prefix based on location (whether inside posts/ directory)
    const isInsidePosts = window.location.pathname.includes('/posts/');
    const basePath = isInsidePosts ? '../' : '';

    function getCombinedBulletins() {
        let jobItems = [];
        if (window.BHARAT_HOME_JOBS && Array.isArray(window.BHARAT_HOME_JOBS)) {
            jobItems = window.BHARAT_HOME_JOBS;
        } else if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
            jobItems = window.BHARAT_JOBS;
        }

        // Top 3 Real Jobs
        let topJobs = [];
        if (jobItems.length > 0) {
            const trendOnly = jobItems.filter(j => j.trend === true);
            const pool = trendOnly.length >= 3 ? trendOnly : jobItems;
            topJobs = pool.slice(0, 3).map(j => {
                let tag = "🔥 LATEST JOB";
                const t = j.title || '';
                if (/railway|rrb|ntpc/i.test(t)) tag = "🚆 RAILWAYS";
                else if (/sbi|ibps|bank/i.test(t)) tag = "🏦 BANKING";
                else if (/ssc|cgl|chsl/i.test(t)) tag = "📝 SSC EXAM";
                else if (/police|constable/i.test(t)) tag = "👮 POLICE";
                return {
                    tag: tag,
                    tagBg: "rgba(225, 29, 72, 0.25)",
                    tagColor: "#fecdd3",
                    title: j.title || 'Govt Job Notification 2026',
                    url: `${basePath}posts/${j.id}.html`
                };
            });
        } else {
            topJobs = [
                {
                    tag: "🚆 RAILWAYS",
                    tagBg: "rgba(225, 29, 72, 0.25)",
                    tagColor: "#fecdd3",
                    title: "Railway RRB NTPC Graduate Level CEN 06/2026 (8,113 Posts) — Apply Online",
                    url: `${basePath}posts/rrb-ntpc-graduate-cen-06-2026.html`
                },
                {
                    tag: "🏦 BANKING",
                    tagBg: "rgba(147, 51, 234, 0.25)",
                    tagColor: "#e9d5ff",
                    title: "State Bank of India SBI Clerk Junior Associates Recruitment — Form Active",
                    url: `${basePath}posts/sbi-clerk-backlog-aug26.html`
                }
            ];
        }

        // Feature items from Tools, Classes, Newspaper, and Market
        const featureItems = [
            {
                tag: "🛠️ FREE TOOL",
                tagBg: "rgba(5, 150, 105, 0.3)",
                tagColor: "#a7f3d0",
                title: "Passport Photo Resizer strictly to 20KB – 50KB for SSC, RRB & UPSC Forms",
                url: `${basePath}tools.html`
            },
            {
                tag: "🎥 LIVE PREP",
                tagBg: "rgba(79, 70, 229, 0.3)",
                tagColor: "#c7d2fe",
                title: "Daily Morning Current Affairs & Sansad TV 4-Bulletin Video News Desk",
                url: `${basePath}prep.html`
            },
            {
                tag: "📰 E-PAPER PDF",
                tagBg: "rgba(217, 119, 6, 0.3)",
                tagColor: "#fde68a",
                title: "Download Today's 8-Page Exam Daily Newspaper PDF — Free Editorials & Fact Check",
                url: `${basePath}news.html`
            },
            {
                tag: "🏷️ PHOTO STAMP",
                tagBg: "rgba(16, 185, 129, 0.3)",
                tagColor: "#a7f3d0",
                title: "Candidate Name & Date of Birth (DOB) Stamp Generator for Online Forms",
                url: `${basePath}tools.html`
            },
            {
                tag: "⚡ SPEED MATHS",
                tagBg: "rgba(99, 102, 241, 0.3)",
                tagColor: "#c7d2fe",
                title: "Free Speed Maths & Vedic Calculation Tricks, Squares (1-50) & Cubes (1-30)",
                url: `${basePath}prep.html`
            },
            {
                tag: "✍️ SIGN RESIZER",
                tagBg: "rgba(5, 150, 105, 0.3)",
                tagColor: "#a7f3d0",
                title: "Signature Resizer & Format Compressor strictly to 10KB – 20KB Dimensions",
                url: `${basePath}tools.html`
            },
            {
                tag: "🎂 AGE CALCULATOR",
                tagBg: "rgba(217, 119, 6, 0.3)",
                tagColor: "#fde68a",
                title: "Govt Exam Age Calculator — Check Exact Years, Months & Days on Cutoff Date",
                url: `${basePath}tools.html`
            },
            {
                tag: "📝 FORM GUIDES",
                tagBg: "rgba(79, 70, 229, 0.3)",
                tagColor: "#c7d2fe",
                title: "Step-by-Step Video Application Guides: Army, Navy, Police, SSC & CBSE",
                url: `${basePath}prep.html`
            },
            {
                tag: "📈 LIVE MARKET",
                tagBg: "rgba(2, 132, 199, 0.3)",
                tagColor: "#bae6fd",
                title: "Live Bharat Hub: Sensex 84,210 • Nifty 50 • 24K Gold Bhav ₹144,870 & Fuel Rates",
                url: `${basePath}market.html`
            }
        ];

        // Interleave jobs with tools, classes, newspaper & market
        const combined = [];
        let jIdx = 0;
        let fIdx = 0;

        while (jIdx < topJobs.length || fIdx < featureItems.length) {
            if (fIdx < featureItems.length) combined.push(featureItems[fIdx++]);
            if (jIdx < topJobs.length) combined.push(topJobs[jIdx++]);
            if (fIdx < featureItems.length) combined.push(featureItems[fIdx++]);
        }

        return combined;
    }

    function getCurrentTheme() {
        const now = new Date();
        const hour = now.getHours(); // 0 to 23
        const slot = Math.floor(hour / 3); // 0 to 7
        return COLOR_THEMES[slot % COLOR_THEMES.length];
    }

    function createOrUpdateBar() {
        const theme = getCurrentTheme();
        let bar = document.getElementById('topBulletinsBar');
        
        if (!bar) {
            bar = document.createElement('div');
            bar.id = 'topBulletinsBar';
            bar.className = 'w-full max-w-full text-xs py-1.5 sm:py-2 px-2.5 sm:px-6 relative z-[60] hidden md:flex items-center justify-between overflow-hidden shadow-xs';
            
            // Inject before header or at top of body
            const header = document.querySelector('header');
            if (header && header.parentNode) {
                header.parentNode.insertBefore(bar, header);
            } else {
                document.body.insertBefore(bar, document.body.firstChild);
            }

            // Inject CSS for ticker animation
            if (!document.getElementById('bulletin-ticker-style')) {
                const style = document.createElement('style');
                style.id = 'bulletin-ticker-style';
                style.textContent = `
                    @keyframes bulletinMarquee {
                        0% { transform: translateX(0%); }
                        100% { transform: translateX(-50%); }
                    }
                    #topBulletinsBar { max-width: 100vw !important; width: 100% !important; overflow: hidden !important; box-sizing: border-box !important; }
                    .bulletin-marquee-track {
                        display: flex;
                        width: max-content;
                        animation: bulletinMarquee 50s linear infinite;
                    }
                    .bulletin-marquee-track:hover {
                        animation-play-state: paused;
                    }
                    .bulletin-item {
                        display: inline-flex;
                        align-items: center;
                        gap: 8px;
                        padding-right: 32px;
                        white-space: nowrap;
                    }
                    #bulletinRotatingBadge {
                        transition: all 0.4s ease;
                    }
                `;
                document.head.appendChild(style);
            }

            // Start rotating the left badge every 3.5 seconds
            setInterval(rotateBadge, 3500);
        }

        // Apply dynamic 3-hour theme styles
        bar.style.background = theme.bg;
        bar.style.borderBottom = `1px solid ${theme.border}`;
        bar.style.color = theme.text;
        bar.style.transition = 'background 0.8s ease-in-out, border-color 0.8s ease-in-out';

        const bulletins = getCombinedBulletins();
        const activeBadge = ROTATING_BADGES[activeBadgeIdx % ROTATING_BADGES.length];

        // Render HTML
        const itemsHtml = bulletins.map((b) => `
            <a href="${b.url}" class="bulletin-item group transition-opacity hover:opacity-90" title="${b.title}">
                <span style="background:${b.tagBg || theme.tagBg}; color:${b.tagColor || '#fff'};" class="text-[9px] sm:text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md border border-white/10 shrink-0 shadow-2xs">
                    ${b.tag}
                </span>
                <span class="font-bold text-[11px] sm:text-xs text-white/95 group-hover:underline">
                    ${b.title}
                </span>
                <span class="text-white/40 text-[10px] px-1 font-bold">•</span>
            </a>
        `).join('');

        // Duplicate items twice to achieve seamless infinite marquee loop
        bar.innerHTML = `
            <!-- Left Fixed Rotating Badge -->
            <div class="flex items-center gap-1.5 sm:gap-2 shrink-0 pr-3 sm:pr-4 z-10 border-r border-white/15">
                <span class="relative flex h-2 w-2">
                    <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                    <span class="relative inline-flex rounded-full h-2 w-2 bg-rose-500"></span>
                </span>
                <a href="${basePath}${activeBadge.linkUrl}" id="bulletinRotatingBadge" style="background:${activeBadge.bg}; color:#fff;" class="font-black text-[9px] sm:text-[10px] uppercase tracking-wider px-2 py-0.5 rounded shadow-xs flex items-center gap-1 hover:scale-105 transition-transform" title="Click to open ${activeBadge.label}">
                    <span id="bulletinBadgeIcon">${activeBadge.icon}</span>
                    <span id="bulletinBadgeText" class="hidden xs:inline sm:inline">${activeBadge.label}</span>
                </a>
            </div>

            <!-- Scrolling Bulletins Track -->
            <div class="overflow-hidden flex-1 min-w-0 relative mx-1.5 sm:mx-3 cursor-pointer" title="Hover to pause">
                <div class="bulletin-marquee-track">
                    <div class="flex items-center">${itemsHtml}</div>
                    <div class="flex items-center">${itemsHtml}</div>
                </div>
            </div>

            <!-- Right Link -->
            <div class="shrink-0 pl-2 sm:pl-3 z-10 hidden md:flex items-center">
                <a id="bulletinRightLink" href="${basePath}${activeBadge.linkUrl}" style="color:${theme.linkHover};" class="text-[11px] font-extrabold hover:underline flex items-center gap-1 whitespace-nowrap">
                    ${activeBadge.linkText}
                </a>
            </div>
        `;
    }

    function rotateBadge() {
        activeBadgeIdx = (activeBadgeIdx + 1) % ROTATING_BADGES.length;
        const badge = ROTATING_BADGES[activeBadgeIdx];
        const badgeEl = document.getElementById('bulletinRotatingBadge');
        const iconEl = document.getElementById('bulletinBadgeIcon');
        const textEl = document.getElementById('bulletinBadgeText');
        const rightLink = document.getElementById('bulletinRightLink');

        if (badgeEl && iconEl && textEl) {
            badgeEl.style.opacity = '0';
            badgeEl.style.transform = 'scale(0.95)';
            setTimeout(() => {
                badgeEl.style.background = badge.bg;
                badgeEl.href = `${basePath}${badge.linkUrl}`;
                iconEl.textContent = badge.icon;
                textEl.textContent = badge.label;
                badgeEl.style.opacity = '1';
                badgeEl.style.transform = 'scale(1)';
                if (rightLink) {
                    rightLink.href = `${basePath}${badge.linkUrl}`;
                    rightLink.innerHTML = badge.linkText;
                }
            }, 250);
        }
    }

    // Run when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', createOrUpdateBar);
    } else {
        createOrUpdateBar();
    }

    // Check every minute if 3-hour slot has crossed to smoothly transition color
    setInterval(createOrUpdateBar, 60000);

    // If jobs data loads late, re-render to use real dynamic trending data
    window.addEventListener('load', function() {
        setTimeout(createOrUpdateBar, 800);
    });

    // ========================================================
    // VIRAL TRAFFIC, WHATSAPP SHARING & GOOGLE SCHEMA ENGINE
    // ========================================================
    window.sharePostDirectly = function(jobId, jobTitle, jobOrg, e) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }
        const cleanId = (jobId || '').replace('.html', '').trim();
        const postUrl = `https://rozgarone.online/posts/${cleanId}.html`;
        const cleanTitle = (jobTitle || 'Government Recruitment Notification 2026').trim();
        const orgLine = jobOrg ? `🏛️ *Recruiter:* ${jobOrg}\n` : '';
        const shareText = `📢 *${cleanTitle}*\n${orgLine}👉 *Check Official Notification, Important Dates & Direct Apply Online Link:*\n🔗 ${postUrl}\n\n🇮🇳 *Shared via RozgarOne* (Bharat's Fastest Govt Job Portal)`;

        if (navigator.share) {
            navigator.share({
                title: cleanTitle,
                text: shareText,
                url: postUrl
            }).catch(() => {
                openShareFallback(postUrl, shareText);
            });
        } else {
            openShareFallback(postUrl, shareText);
        }
    };

    window.copyPostLink = function(url, btnEl, e) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }
        const targetUrl = url || (window.location.origin + window.location.pathname);
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(targetUrl).then(() => {
                showShareToast('✅ Direct Page Link Copied!');
                if (btnEl) {
                    const orig = btnEl.innerHTML;
                    btnEl.innerHTML = '<span>✅ Copied!</span>';
                    setTimeout(() => { btnEl.innerHTML = orig; }, 2000);
                }
            }).catch(() => {
                showShareToast('🔗 Link: ' + targetUrl);
            });
        } else {
            showShareToast('🔗 Link: ' + targetUrl);
        }
    };

    function openShareFallback(url, text) {
        const waUrl = `https://api.whatsapp.com/send?text=${encodeURIComponent(text)}`;
        window.open(waUrl, '_blank', 'noopener,noreferrer');
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(url).catch(() => {});
        }
        showShareToast('🚀 Opening WhatsApp...');
    }

    function showShareToast(msg) {
        let toast = document.getElementById('rozgarShareToast');
        if (!toast) {
            toast = document.createElement('div');
            toast.id = 'rozgarShareToast';
            toast.className = 'fixed bottom-6 left-1/2 -translate-x-1/2 z-[999999] bg-slate-900 text-white text-xs font-bold px-5 py-2.5 rounded-2xl shadow-2xl border border-slate-700 transition-all duration-300 pointer-events-none opacity-0';
            document.body.appendChild(toast);
        }
        toast.textContent = msg;
        toast.style.opacity = '1';
        toast.style.transform = 'translate(-50%, -8px)';
        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transform = 'translate(-50%, 0)';
        }, 2800);
    }

    function initViralTrafficEngine() {
        // Detect post pages reliably
        const path = window.location.pathname;
        const isPost = path.includes('/posts/') || 
                       (path.endsWith('.html') && document.querySelector('nav a[href*="index.html"]') && document.querySelector('h1'));

        const pageTitle = (document.title || 'Govt Job Notification 2026').split('|')[0].trim();
        const cleanPath = path;
        const pageUrl = window.location.origin.includes('rozgarone.web.app') 
            ? window.location.href 
            : `https://rozgarone.online${cleanPath.startsWith('/') ? cleanPath : '/' + cleanPath}`;

        if (isPost) {
            const waShareText = `📢 *${pageTitle}*\n👉 *Check Official Notification, Dates & Apply Online Link:*\n🔗 ${pageUrl}\n\n🇮🇳 *Shared via RozgarOne* (Bharat's Fastest Govt Job Portal)`;

            // 1. TOP DEDICATED WHATSAPP SHARE BANNER
            if (!document.getElementById('rozgarTopShareBanner')) {
                const mainEl = document.querySelector('main');
                const heroCard = document.querySelector('.bg-white.border.border-neutral-200.rounded-3xl') || (mainEl ? mainEl.firstElementChild : null);
                
                const topBanner = document.createElement('div');
                topBanner.id = 'rozgarTopShareBanner';
                topBanner.className = 'mb-6 p-3.5 sm:p-4 rounded-2xl bg-gradient-to-r from-emerald-600/10 via-emerald-600/5 to-transparent border border-emerald-500/30 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-xs';
                topBanner.innerHTML = `
                    <div class="flex items-center gap-3 text-xs sm:text-sm text-neutral-800 font-bold w-full sm:w-auto">
                        <span class="w-9 h-9 rounded-xl bg-[#25D366] text-white flex items-center justify-center shrink-0 shadow-xs">
                            <svg class="w-5 h-5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        </span>
                        <div>
                            <span class="text-emerald-950 font-black block">Share this Vacancy on WhatsApp</span>
                            <span class="text-[11px] text-neutral-500 font-medium">Send directly to friends & WhatsApp study groups</span>
                        </div>
                    </div>
                    <div class="flex items-center gap-2 w-full sm:w-auto">
                        <a href="https://api.whatsapp.com/send?text=${encodeURIComponent(waShareText)}" target="_blank" rel="noopener noreferrer" 
                           class="flex-1 sm:flex-none justify-center inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl font-bold text-xs text-white bg-[#25D366] hover:bg-[#20ba59] active:scale-95 shadow-sm transition-all cursor-pointer">
                            <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                            <span>Share on WhatsApp</span>
                        </a>
                        <button onclick="window.copyPostLink('${pageUrl}', this, event)" 
                                class="inline-flex items-center gap-1 px-3 py-2.5 rounded-xl font-bold text-xs text-neutral-700 bg-white border border-neutral-300 hover:bg-neutral-50 active:scale-95 transition-all cursor-pointer">
                            <span>📋</span>
                            <span>Copy Link</span>
                        </button>
                    </div>
                `;

                if (heroCard && heroCard.parentNode) {
                    heroCard.parentNode.insertBefore(topBanner, heroCard.nextSibling);
                } else if (mainEl) {
                    mainEl.insertBefore(topBanner, mainEl.firstChild);
                }
            }

            // 2. IN ACTION BUTTONS BAR: Inject WhatsApp, Telegram & Copy Link
            const actionBars = document.querySelectorAll('.flex.flex-wrap.items-center.gap-3');
            if (actionBars.length > 0) {
                const targetBar = actionBars[0];
                if (!targetBar.querySelector('.rozgar-wa-btn')) {
                    // WhatsApp Share Button
                    const waBtn = document.createElement('a');
                    waBtn.className = 'rozgar-wa-btn inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-[#25D366] hover:bg-[#20ba59] shadow-sm transition-all hover:scale-[1.02] cursor-pointer';
                    waBtn.href = `https://api.whatsapp.com/send?text=${encodeURIComponent(waShareText)}`;
                    waBtn.target = '_blank';
                    waBtn.rel = 'noopener noreferrer';
                    waBtn.innerHTML = `
                        <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share on WhatsApp</span>
                    `;

                    // Telegram Share Button
                    const tgBtn = document.createElement('a');
                    tgBtn.className = 'rozgar-tg-btn inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-[#0088cc] hover:bg-[#0077b5] shadow-sm transition-all hover:scale-[1.02] cursor-pointer';
                    tgBtn.href = `https://t.me/share/url?url=${encodeURIComponent(pageUrl)}&text=${encodeURIComponent(waShareText)}`;
                    tgBtn.target = '_blank';
                    tgBtn.rel = 'noopener noreferrer';
                    tgBtn.innerHTML = `
                        <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69a.2.2 0 00-.05-.18c-.06-.05-.14-.03-.21-.02-.09.02-1.49.95-4.22 2.79-.4.27-.76.41-1.08.4-.36-.01-1.04-.2-1.55-.37-.63-.2-1.12-.31-1.08-.66.02-.18.27-.36.75-.55 2.92-1.27 4.86-2.11 5.83-2.51 2.78-1.16 3.35-1.36 3.73-1.36.08 0 .27.02.39.12.1.08.13.19.14.27-.01.06.01.24 0 .37z"/></svg>
                        <span>Share on Telegram</span>
                    `;

                    // Copy Link Button
                    const copyBtn = document.createElement('button');
                    copyBtn.type = 'button';
                    copyBtn.className = 'rozgar-copy-btn inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-neutral-800 bg-neutral-100 hover:bg-neutral-200 border border-neutral-200 transition-all cursor-pointer';
                    copyBtn.onclick = function(e) { window.copyPostLink(pageUrl, this, e); };
                    copyBtn.innerHTML = `
                        <span>📋</span>
                        <span>Copy Page Link</span>
                    `;

                    targetBar.appendChild(waBtn);
                    targetBar.appendChild(tgBtn);
                    targetBar.appendChild(copyBtn);
                }
            }

            // 3. MOBILE STICKY BOTTOM BAR (Always visible on mobile screens)
            if (!document.getElementById('rozgarMobileBottomShare')) {
                const mobBar = document.createElement('div');
                mobBar.id = 'rozgarMobileBottomShare';
                mobBar.className = 'md:hidden fixed bottom-0 left-0 right-0 z-[99999] bg-slate-950/95 backdrop-blur-md px-3 pt-2.5 pb-[max(0.75rem,env(safe-area-inset-bottom,0.75rem))] shadow-[0_-4px_20px_rgba(0,0,0,0.3)] border-t border-slate-800 flex items-center justify-between gap-2.5';
                mobBar.innerHTML = `
                    <a href="https://api.whatsapp.com/send?text=${encodeURIComponent(waShareText)}" target="_blank" rel="noopener noreferrer" 
                       class="flex-1 bg-[#25D366] hover:bg-[#20ba59] active:scale-95 text-white font-extrabold text-xs py-3 px-3 rounded-xl flex items-center justify-center gap-2 shadow-lg cursor-pointer">
                        <svg class="w-4 h-4 fill-current shrink-0" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share on WhatsApp</span>
                    </a>
                    <button onclick="window.copyPostLink('${pageUrl}', this, event)" 
                            class="bg-slate-800 hover:bg-slate-700 active:scale-95 text-white font-bold text-xs py-3 px-3.5 rounded-xl border border-slate-700 flex items-center gap-1 shrink-0 cursor-pointer">
                        <span>📋</span>
                        <span>Copy</span>
                    </button>
                `;
                document.body.appendChild(mobBar);
            }

            // 4. Schema.org JSON-LD Auto-Injector
            if (!document.getElementById('schema-job-posting')) {
                try {
                    const h1 = document.querySelector('h1');
                    const orgEl = document.querySelector('.text-neutral-600.font-semibold');
                    const jobTitle = h1 ? h1.textContent.trim() : pageTitle;
                    const hiringOrg = orgEl ? orgEl.textContent.trim() : 'Government of India';

                    const schemaScript = document.createElement('script');
                    schemaScript.id = 'schema-job-posting';
                    schemaScript.type = 'application/ld+json';
                    schemaScript.textContent = JSON.stringify({
                        "@context": "https://schema.org/",
                        "@type": "JobPosting",
                        "title": jobTitle,
                        "description": jobTitle + " — Official Sarkari Result & Recruitment Notification. Apply online, eligibility, admit card, syllabus, and results.",
                        "identifier": {
                            "@type": "PropertyValue",
                            "name": hiringOrg,
                            "value": window.location.pathname
                        },
                        "datePosted": new Date().toISOString().split('T')[0],
                        "validThrough": "2026-12-31",
                        "employmentType": "FULL_TIME",
                        "hiringOrganization": {
                            "@type": "Organization",
                            "name": hiringOrg,
                            "sameAs": "https://rozgarone.online"
                        },
                        "jobLocation": {
                            "@type": "Place",
                            "address": {
                                "@type": "PostalAddress",
                                "addressCountry": "IN"
                            }
                        }
                    });
                    document.head.appendChild(schemaScript);
                } catch(e) {}
            }
        }
    }

    // Auto-load Ads Engine across all pages & posts
    try {
        if (!window.ROZGAR_ADS_LOADED && !document.querySelector('script[src*="ads-engine.js"]')) {
            window.ROZGAR_ADS_LOADED = true;
            const isPost = window.location.pathname.includes('/posts/');
            const prefix = isPost ? '../' : '';
            const s1 = document.createElement('script');
            s1.src = prefix + 'ads_config.js?v=3';
            document.head.appendChild(s1);
            const s2 = document.createElement('script');
            s2.src = prefix + 'ads-engine.js?v=3';
            s2.defer = true;
            document.head.appendChild(s2);
        }
    } catch(e) {}

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initViralTrafficEngine);
    } else {
        initViralTrafficEngine();
    }
})();
