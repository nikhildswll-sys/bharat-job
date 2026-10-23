/**
 * RozgarOne — Dynamic 3-Hour Top Trending Bulletins Bar
 * - Changes vibrant professional color themes every 3 hours (8 distinct themes in 24 hours)
 * - Displays 5 latest trending job alerts with live links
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

    // Default 5 high-priority trending bulletins
    const DEFAULT_BULLETINS = [
        {
            tag: "RAILWAYS",
            title: "Railway RRB NTPC Graduate Level CEN 06/2026 (8,113 Posts) — Apply Online",
            url: "posts/rrb-ntpc-graduate-cen-06-2026.html"
        },
        {
            tag: "BANKING",
            title: "State Bank of India SBI Clerk Junior Associates Recruitment — Form Active",
            url: "posts/sbi-clerk-backlog-aug26.html"
        },
        {
            tag: "TEACHING",
            title: "Bihar School Teacher BPSC TRE 4.0 Recruitment 2026 — Notification Out",
            url: "posts/bpsc-tre-4-2026.html"
        },
        {
            tag: "LAW & EXAM",
            title: "All India Bar Examination AIBE 22nd Examination 2026 — Register Now",
            url: "posts/aibe-22nd-august26.html"
        },
        {
            tag: "ENGINEERING",
            title: "MPESB Group 3 Sub Engineer & Technician (1,700 Posts) — Re-Open Window",
            url: "posts/mpesb-group-3-sub-engineer-august26.html"
        }
    ];

    function getCurrentTheme() {
        const now = new Date();
        const hour = now.getHours(); // 0 to 23
        const slot = Math.floor(hour / 3); // 0 to 7
        return COLOR_THEMES[slot % COLOR_THEMES.length];
    }

    // Determine path prefix based on location (whether inside posts/ directory)
    const isInsidePosts = window.location.pathname.includes('/posts/');
    const basePath = isInsidePosts ? '../' : '';

    function get5Bulletins() {
        let items = [];
        if (window.BHARAT_HOME_JOBS && Array.isArray(window.BHARAT_HOME_JOBS)) {
            items = window.BHARAT_HOME_JOBS;
        } else if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
            items = window.BHARAT_JOBS;
        }

        if (items.length > 0) {
            const trendOnly = items.filter(j => j.trend === true);
            const pool = trendOnly.length >= 5 ? trendOnly : items;
            return pool.slice(0, 5).map(j => {
                let tag = "GOVT JOB";
                const t = j.title || '';
                if (/railway|rrb|ntpc/i.test(t)) tag = "RAILWAYS";
                else if (/sbi|ibps|bank/i.test(t)) tag = "BANKING";
                else if (/ssc|cgl|chsl/i.test(t)) tag = "SSC";
                else if (/upsc|ias|nda|cds/i.test(t)) tag = "UPSC";
                else if (/teacher|tre|tgt|pgt/i.test(t)) tag = "TEACHING";
                else if (/police|constable/i.test(t)) tag = "POLICE";
                else if (/engineer|mpesb/i.test(t)) tag = "ENGINEER";

                return {
                    tag: tag,
                    title: j.title || 'Govt Job Notification 2026',
                    url: `${basePath}posts/${j.id}.html`
                };
            });
        }
        // Fallback to verified 5 defaults with correct relative path
        return DEFAULT_BULLETINS.map(b => ({
            tag: b.tag,
            title: b.title,
            url: basePath + b.url
        }));
    }

    function createOrUpdateBar() {
        const theme = getCurrentTheme();
        let bar = document.getElementById('topBulletinsBar');
        
        if (!bar) {
            bar = document.createElement('div');
            bar.id = 'topBulletinsBar';
            bar.className = 'w-full max-w-full text-xs py-1.5 sm:py-2 px-2.5 sm:px-6 relative z-[60] flex items-center justify-between overflow-hidden shadow-xs';
            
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
                        animation: bulletinMarquee 38s linear infinite;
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
                `;
                document.head.appendChild(style);
            }
        }

        // Apply dynamic 3-hour theme styles
        bar.style.background = theme.bg;
        bar.style.borderBottom = `1px solid ${theme.border}`;
        bar.style.color = theme.text;
        bar.style.transition = 'background 0.8s ease-in-out, border-color 0.8s ease-in-out';

        const bulletins = get5Bulletins();

        // Render HTML
        const itemsHtml = bulletins.map((b, idx) => `
            <a href="${b.url}" class="bulletin-item group transition-opacity hover:opacity-90" title="${b.title}">
                <span style="background:${theme.tagBg}; color:#fff;" class="text-[9px] sm:text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md border border-white/10 shrink-0">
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
            <!-- Left Fixed Badge -->
            <div class="flex items-center gap-1.5 sm:gap-2 shrink-0 pr-3 sm:pr-4 z-10 border-r border-white/15">
                <span class="relative flex h-2 w-2">
                    <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                    <span class="relative inline-flex rounded-full h-2 w-2 bg-rose-500"></span>
                </span>
                <span style="background:${theme.badgeBg}; color:${theme.badgeText};" class="font-black text-[9px] sm:text-[10px] uppercase tracking-wider px-2 py-0.5 rounded shadow-xs flex items-center gap-1">
                    <span>🔥</span>
                    <span class="hidden xs:inline sm:inline">TRENDING</span>
                </span>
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
                <a href="${basePath}trending.html" style="color:${theme.linkHover};" class="text-[11px] font-extrabold hover:underline flex items-center gap-1 whitespace-nowrap">
                    View All &rarr;
                </a>
            </div>
        `;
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
    function initViralTrafficEngine() {
        const isPost = window.location.pathname.includes('/posts/');
        const pageTitle = document.title || 'Govt Job Notification 2026';
        const pageUrl = window.location.href;

        // 1. In Post Pages: Inject WhatsApp & Telegram share buttons in Action Bar
        if (isPost) {
            const actionBars = document.querySelectorAll('.flex.flex-wrap.items-center.gap-3');
            if (actionBars.length > 0) {
                const targetBar = actionBars[0];
                if (!targetBar.querySelector('.rozgar-wa-btn')) {
                    const waText = encodeURIComponent(`🚨 *${pageTitle.split('|')[0].trim()}*\n✅ Check Full Notification, Dates & Direct Apply Online Link:\n👉 ${pageUrl}\n\n📢 *Shared via RozgarOne* (Bharat Fastest Govt Job Portal)`);
                    const waBtn = document.createElement('a');
                    waBtn.className = 'rozgar-wa-btn inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-[#25D366] hover:bg-[#20ba59] shadow-sm transition-all hover:scale-[1.02]';
                    waBtn.href = `https://api.whatsapp.com/send?text=${waText}`;
                    waBtn.target = '_blank';
                    waBtn.rel = 'noopener noreferrer';
                    waBtn.innerHTML = `
                        <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share on WhatsApp</span>
                    `;

                    const tgBtn = document.createElement('a');
                    tgBtn.className = 'rozgar-tg-btn inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-[#0088cc] hover:bg-[#0077b5] shadow-sm transition-all hover:scale-[1.02]';
                    tgBtn.href = 'https://t.me/rozgarone';
                    tgBtn.target = '_blank';
                    tgBtn.rel = 'noopener noreferrer';
                    tgBtn.innerHTML = `
                        <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69a.2.2 0 00-.05-.18c-.06-.05-.14-.03-.21-.02-.09.02-1.49.95-4.22 2.79-.4.27-.76.41-1.08.4-.36-.01-1.04-.2-1.55-.37-.63-.2-1.12-.31-1.08-.66.02-.18.27-.36.75-.55 2.92-1.27 4.86-2.11 5.83-2.51 2.78-1.16 3.35-1.36 3.73-1.36.08 0 .27.02.39.12.1.08.13.19.14.27-.01.06.01.24 0 .37z"/></svg>
                        <span>Join Telegram</span>
                    `;

                    targetBar.appendChild(waBtn);
                    targetBar.appendChild(tgBtn);
                }
            }

            // 2. Google for Jobs Schema.org JSON-LD Auto-Injector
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
                            "sameAs": "https://rozgarone.web.app"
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

        // 3. Mobile Floating Viral Action Bar (Universal for all pages)
        if (!document.getElementById('mobileFloatingViralBar')) {
            const floatBar = document.createElement('div');
            floatBar.id = 'mobileFloatingViralBar';
            floatBar.className = 'fixed bottom-0 left-0 right-0 z-50 p-2 sm:hidden bg-slate-900/95 backdrop-blur-md border-t border-slate-700/80 flex items-center justify-between gap-2 shadow-2xl';
            
            const waShareText = encodeURIComponent(`🔥 *RozgarOne — Bharat Ka Fastest Govt Job Portal*\n✅ Latest Jobs, Admit Card, Answer Key, Share Market & Fuel Rates!\n👉 Visit: ${window.location.href}`);

            floatBar.innerHTML = `
                <a href="https://api.whatsapp.com/send?text=${waShareText}" target="_blank" rel="noopener noreferrer" class="flex-1 flex items-center justify-center gap-1.5 py-2 px-3 rounded-xl bg-[#25D366] text-white font-extrabold text-xs shadow-xs active:scale-95 transition-transform">
                    <svg class="w-4 h-4 fill-white" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                    <span>WhatsApp Share</span>
                </a>
                <a href="https://t.me/rozgarone" target="_blank" rel="noopener noreferrer" class="flex-1 flex items-center justify-center gap-1.5 py-2 px-3 rounded-xl bg-[#0088cc] text-white font-extrabold text-xs shadow-xs active:scale-95 transition-transform">
                    <svg class="w-4 h-4 fill-white" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69a.2.2 0 00-.05-.18c-.06-.05-.14-.03-.21-.02-.09.02-1.49.95-4.22 2.79-.4.27-.76.41-1.08.4-.36-.01-1.04-.2-1.55-.37-.63-.2-1.12-.31-1.08-.66.02-.18.27-.36.75-.55 2.92-1.27 4.86-2.11 5.83-2.51 2.78-1.16 3.35-1.36 3.73-1.36.08 0 .27.02.39.12.1.08.13.19.14.27-.01.06.01.24 0 .37z"/></svg>
                    <span>Join Telegram</span>
                </a>
            `;
            document.body.appendChild(floatBar);
            document.body.style.paddingBottom = '58px';
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initViralTrafficEngine);
    } else {
        initViralTrafficEngine();
    }
    window.addEventListener('load', function() {
        setTimeout(initViralTrafficEngine, 500);
    });
})();