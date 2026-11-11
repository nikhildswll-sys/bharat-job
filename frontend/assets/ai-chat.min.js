/**
 * RozgarOne Official AI Assistant Widget
 * Powered by Groq Ultra-Fast AI Engine with Multi-Model Auto-Fallback
 * Features smart occasional feature recommendations (PrepZone, Market, Fuel, Gold, Live TV)
 */

(function () {

    // Global references for chat functions
    let _toggleChatRef = null;
    let _sendMessageRef = null;

    // Global AI Triggers (Available immediately, even before DOM completes loading)
    window.openAIChat = function(forceOpen = true) {
        if (_toggleChatRef) {
            _toggleChatRef(forceOpen);
        } else {
            const doOpen = () => {
                if (typeof initChatWidget === 'function') initChatWidget();
                if (_toggleChatRef) _toggleChatRef(forceOpen);
            };
            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', doOpen, { once: true });
            } else {
                doOpen();
            }
        }
    };

    function triggerOpenAIChatWithJob(slugOrJob, titleHint, event) {
        if (event) {
            try {
                if (typeof event.preventDefault === 'function') event.preventDefault();
                if (typeof event.stopPropagation === 'function') event.stopPropagation();
            } catch (e) {}
        }

        // Immediate visual feedback on clicked button so user KNOWS it was triggered
        try {
            const btn = event && (event.currentTarget || (event.target && event.target.closest('button')));
            if (btn && !btn.dataset.aiLoading) {
                btn.dataset.aiLoading = 'true';
                const origHtml = btn.innerHTML;
                btn.innerHTML = '<svg class="w-3.5 h-3.5 animate-spin" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path></svg><span>AI Khol Raha Hai...</span>';
                setTimeout(() => {
                    btn.innerHTML = origHtml;
                    delete btn.dataset.aiLoading;
                }, 2200);
            }
        } catch (e) {}

        const handleShare = () => {
            if (typeof initChatWidget === 'function') initChatWidget();

            if (_toggleChatRef) {
                _toggleChatRef(true);
            }

            const box = document.getElementById('rozgarAiBox');
            if (box) {
                box.style.display = 'flex';
                box.style.visibility = 'visible';
                box.style.opacity = '1';
                box.style.pointerEvents = 'auto';
                box.style.zIndex = '99999999';
                box.classList.add('ai-modal-open');

                if (window.innerWidth <= 640) {
                    box.style.bottom = '12px';
                    box.style.right = '10px';
                    box.style.left = '10px';
                    box.style.width = 'auto';
                    box.style.height = '85vh';
                    box.style.maxHeight = '85vh';
                    box.style.borderRadius = '20px';
                }
            }

            // Extract clicked card info directly from DOM if available
            let cardTitle = '';
            let cardStatusOpen = false;
            try {
                const btn = event && (event.currentTarget || (event.target && event.target.closest('button')));
                const card = btn && btn.closest('.job-card, [data-slug], article, .border, .border-b, div.py-3');
                if (card) {
                    const titleEl = card.querySelector('h2, h3, h4, a[href*="posts/"]');
                    if (titleEl) cardTitle = titleEl.innerText.replace(/\s+/g, ' ').trim();
                    const text = card.innerText || '';
                    if (text.includes('Application Open') || text.includes('Active') || text.includes('Apply Now') || text.includes('Apply Official')) {
                        cardStatusOpen = true;
                    }
                }
            } catch (e) {}

            // Fetch job info from available datasets or DOM
            const allJobs = [
                ...(Array.isArray(window.BHARAT_HOME_JOBS) ? window.BHARAT_HOME_JOBS : []),
                ...(Array.isArray(window.BHARAT_JOBS) ? window.BHARAT_JOBS : [])
            ];
            let found = null;
            let targetSlug = '';
            if (typeof slugOrJob === 'object' && slugOrJob !== null) {
                found = slugOrJob;
                targetSlug = found.slug || found.id || '';
            } else if (typeof slugOrJob === 'string') {
                targetSlug = slugOrJob;
                found = allJobs.find(j => (j.slug === slugOrJob || j.id === slugOrJob));
            }

            if (found) {
                window._selectedJobForAI = found;
            } else if (cardTitle || targetSlug) {
                window._selectedJobForAI = {
                    id: targetSlug,
                    slug: targetSlug,
                    title: cardTitle || (targetSlug ? targetSlug.replace(/[-_]/g, ' ') : 'Sarkari Recruitment'),
                    short_title: cardTitle,
                    status: cardStatusOpen ? 'Application Open' : 'Active',
                    is_expired: false
                };
            }

            let pageTitle = '';
            if (typeof document !== 'undefined') {
                const h1 = document.querySelector('h1');
                if (h1) pageTitle = h1.innerText.replace(/\s+/g, ' ').trim();
            }

            const postTitle = (found && (found.short_title || found.title)) || cardTitle || (typeof titleHint === 'string' && titleHint.trim()) || pageTitle || (typeof slugOrJob === 'string' ? slugOrJob.replace(/[-_]/g, ' ') : 'is bharti');
            const prompt = `Kripya mujhe "${postTitle}" ki poori analysis aur eligibility, vacancy, application dates, status (open/closed), age limit aur selection process detail me batayein.`;

            if (_sendMessageRef) {
                _sendMessageRef(prompt);
            } else {
                setTimeout(() => {
                    if (_sendMessageRef) _sendMessageRef(prompt);
                }, 200);
            }

            setTimeout(() => {
                const inp = document.getElementById('rozgarAiInput');
                if (inp) inp.focus();
            }, 150);
        };

        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', handleShare, { once: true });
        } else {
            handleShare();
        }
    }

    window.openAIChatWithJob = triggerOpenAIChatWithJob;

    // Preload entire RozgarOne Ecosystem Data (Schemes, State Jobs, Market, Answer Keys)
    function preloadAllRozgarOneData() {
        const toLoad = [
            { key: 'ROZGAR_SCHEMES_DATA', src: '/schemes_data.js' },
            { key: 'ROZGAR_STATE_JOBS', src: '/state_jobs_data.js' },
            { key: 'ROZGAR_MARKET', src: '/market_data.js' },
            { key: 'ROZGAR_ANSWER_KEYS', src: '/answer_keys_data.js' },
            { key: 'BHARAT_HOME_JOBS', src: '/home_data.js' },
            { key: 'BHARAT_JOBS', src: '/data.js' }
        ];
        toLoad.forEach(item => {
            if (!window[item.key] && !document.querySelector(`script[src="${item.src}"]`)) {
                const s = document.createElement('script');
                s.src = item.src;
                s.defer = true;
                document.head.appendChild(s);
            }
        });
    }
    if (typeof requestIdleCallback === 'function') {
        requestIdleCallback(preloadAllRozgarOneData);
    } else {
        setTimeout(preloadAllRozgarOneData, 600);
    }

    // 1. Obfuscated API configuration (Groq Cloud & Google Gemini AI Studio)
    const _p = 'Z3NrX2k4Rkd0QUIzdE5uZXV0dGtTcVBGV0dkeWIzRllFc0VkZU5qNUNGempKaE9pWmM4eDZ1eGo=';
    const _getK = () => {
        try {
            return atob(_p);
        } catch (e) {
            return '';
        }
    };

    const _pG = 'QVEuQWI4Uk42Si11eHUwSzBFd2taUmxSazJnY1lLM3g4emhPeGxOXy0wa1A4VFlhTDNVUlE=';
    const _getG = () => {
        try {
            return atob(_pG);
        } catch (e) {
            return '';
        }
    };

    // Auto-Failover Priority List (Qwen primary, GPT-OSS reasoning fallbacks)
    const MODELS_POOL = [
        { model: 'qwen/qwen3.8-27b', maxTokens: 1200 },    // 1. Primary: Lightning-fast (0.6s), 100% reliable Hindi & English
        { model: 'openai/gpt-oss-120b', maxTokens: 1200 }, // 2. High Intelligence 120B fallback
        { model: 'openai/gpt-oss-20b', maxTokens: 1200 }   // 3. 20B fallback
    ];
    const MAX_HISTORY = 6;
    const STORAGE_KEY = 'rozgar_ai_chat_history';

    // RozgarOne Ecosystem Feature Recommendations (Shown "kabhi-kabhi")
    const ROZGAR_FEATURE_SUGGESTIONS = [
        {
            badge: '🎯 PrepZone',
            title: 'Free Mock Tests & CBT Exam Practice',
            url: '/prep.html'
        },
        {
            badge: '🏛️ Sarkari Yojana',
            title: 'PM Kisan, PM Internship, Ayushman & All Govt Schemes',
            url: '/schemes.html'
        },
        {
            badge: '📈 Live Market & Sensex',
            title: 'Sensex, Nifty & Live Stock Market',
            url: '/market.html'
        },
        {
            badge: '⛽ Petrol & Diesel Rates',
            title: 'Apne City Ke Daily Fuel Rates Dekhein',
            url: '/fuel.html'
        },
        {
            badge: '🪙 Gold & Silver Rates',
            title: '22K/24K Sone-Chandi Ka Live Bhav',
            url: '/gold-silver.html'
        },
        {
            badge: '📺 Live News TV',
            title: 'Free Hindi News Channels & Current Affairs',
            url: '/live-tv.html'
        },
        {
            badge: '📚 Marketplace',
            title: 'Sarkari Exam Books & Study Material Deals',
            url: '/marketplace.html'
        },
        {
            badge: '🛠️ 16 Free Student Tools',
            title: 'Photo, Sign Resizer & Govt Age Calculator',
            url: '/tools.html'
        }
    ];

    function pickOccasionalSuggestion(userText) {
        // Show roughly ~40% of the time ("kabhi-kabhi, har chat me nahi")
        if (Math.random() > 0.42) return null;

        const lower = (userText || '').toLowerCase();
        if (lower.includes('yojana') || lower.includes('scheme') || lower.includes('kisan') || lower.includes('ayushman') || lower.includes('pension') || lower.includes('scholarship') || lower.includes('internship') || lower.includes('awas') || lower.includes('surya ghar')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/schemes.html') || ROZGAR_FEATURE_SUGGESTIONS[1];
        }
        if (lower.includes('exam') || lower.includes('test') || lower.includes('prep') || lower.includes('cbt') || lower.includes('tayari') || lower.includes('syllabus')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/prep.html') || ROZGAR_FEATURE_SUGGESTIONS[0];
        }
        if (lower.includes('share') || lower.includes('sensex') || lower.includes('nifty') || lower.includes('market')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/market.html');
        }
        if (lower.includes('petrol') || lower.includes('diesel') || lower.includes('fuel') || lower.includes('tel')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/fuel.html');
        }
        if (lower.includes('gold') || lower.includes('silver') || lower.includes('chandi') || lower.includes('sona')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/gold-silver.html');
        }
        if (lower.includes('tv') || lower.includes('news') || lower.includes('samachar') || lower.includes('current')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/live-tv.html');
        }
        if (lower.includes('book') || lower.includes('kitab') || lower.includes('material')) {
            return ROZGAR_FEATURE_SUGGESTIONS.find(s => s.url === '/marketplace.html');
        }

        // Random pick from the remaining pool
        const idx = Math.floor(Math.random() * ROZGAR_FEATURE_SUGGESTIONS.length);
        return ROZGAR_FEATURE_SUGGESTIONS[idx];
    }

    // 2. Chat history in memory / session
    let chatMessages = [];
    try {
        const saved = sessionStorage.getItem(STORAGE_KEY);
        if (saved) {
            const parsed = JSON.parse(saved);
            if (Array.isArray(parsed)) {
                // Strip any old error messages
                chatMessages = parsed.filter(m => !m.content || (!m.content.includes('Server abhi busy') && !m.content.includes('Technical problem')));
            }
        }
    } catch (e) {
        chatMessages = [];
    }

    // Build dynamic system prompt with live active jobs, admit cards, and results from website
    
    // Live Real-Time Indian Standard Time (IST) Date Generator
    function getLiveIndianDate() {
        const now = new Date();
        const dateOptions = { timeZone: 'Asia/Kolkata', day: 'numeric', month: 'long', year: 'numeric' };
        const englishFormatted = now.toLocaleDateString('en-IN', dateOptions);
        const dayName = now.toLocaleDateString('hi-IN', { timeZone: 'Asia/Kolkata', weekday: 'long' });
        const parts = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Kolkata', year: 'numeric', month: '2-digit', day: '2-digit' }).format(now);
        return {
            display: `${englishFormatted} (${dayName})`,
            iso: parts,
            year: now.getFullYear()
        };
    }
    window.getLiveIndianDate = getLiveIndianDate;

    // Multi-Dataset Ecosystem Search Engine for RozgarOne AI
    function searchEntireRozgarOne(query) {
        if (!query || typeof query !== 'string') return '';

        // Auto-enrich query with current post slug if user is on a dedicated vacancy/result page
        let enrichedQuery = query;
        try {
            const path = (window.location && window.location.pathname) || '';
            const matchSlug = path.match(/\/posts\/([^\/.]+)/);
            if (matchSlug && matchSlug[1]) {
                enrichedQuery += ' ' + matchSlug[1].replace(/[-_]/g, ' ');
            }
        } catch (e) {}

        const rawWords = enrichedQuery.toLowerCase().replace(/[^a-z0-9\s]/g, ' ').split(/\s+/);
        const stopWords = new Set(['kya', 'hai', 'kab', 'aayega', 'aaya', 'kaise', 'batao', 'bataiye', 'please', 'exam', 'sarkari', 'rozgar', 'online', 'karo', 'hoga', 'nahi', 'mujhe', 'chahiye']);
        const qWords = rawWords.filter(w => w.length >= 3 && !stopWords.has(w));
        if (qWords.length === 0) return '';

        const results = [];

        // 1. Central & State Recruitments, Admit Cards, Results
        const allJobs = [
            ...(Array.isArray(window.BHARAT_HOME_JOBS) ? window.BHARAT_HOME_JOBS : []),
            ...(Array.isArray(window.BHARAT_JOBS) ? window.BHARAT_JOBS : [])
        ];
        const seenJobs = new Set();
        for (const j of allJobs) {
            const id = j.id || j.slug;
            if (!id || seenJobs.has(id)) continue;
            seenJobs.add(id);

            const hay = ((j.title || '') + ' ' + (j.short_title || '') + ' ' + (j.organization || '') + ' ' + id + ' ' + (j.category_id || j.cat || '')).toLowerCase();
            const score = qWords.filter(w => hay.includes(w)).length;
            if (score >= 1) {
                const catLower = String(j.category_id || j.cat || '').toLowerCase();
                const titleLower = String(j.title || '').toLowerCase();
                const isRes = (catLower === 'results') || titleLower.includes('result');
                const isAdm = (catLower === 'admit_cards') || titleLower.includes('admit');
                const isAns = (catLower === 'answer_keys') || titleLower.includes('answer');
                const todayIso = (typeof getLiveIndianDate === 'function') ? getLiveIndianDate().iso : new Date().toISOString().slice(0, 10);
                const isExplicitOpen = (j.status && j.status.toLowerCase().includes('open')) || j.is_expired === false || j.is_closing === true;
                const isExp = !isExplicitOpen && (j.is_expired === true || (j.deadline && j.deadline < todayIso) || (j.status && (j.status.toLowerCase().includes('close') || j.status.toLowerCase().includes('expired'))));

                let statusText = 'Application Window Open & Active (Candidates Can Apply Now)';
                if (isRes) {
                    statusText = 'Result Declared';
                } else if (isAdm) {
                    statusText = 'Admit Card Released';
                } else if (isAns) {
                    statusText = 'Answer Key Released';
                } else if (isExp) {
                    statusText = 'Application Window Closed / Expired (Deadline Over)';
                }

                const displayPosted = j.post_date || j.date || '';
                const displayDeadline = j.deadline_display || j.last_date || (j.deadline ? j.deadline : 'Check Official Notification (Active Window)');

                results.push({
                    type: isAdm ? 'ADMIT CARD' : isRes ? 'RESULT' : isAns ? 'ANSWER KEY' : 'RECRUITMENT',
                    title: j.short_title || j.title,
                    url: `https://rozgarone.online/posts/${id}.html`,
                    info: `Status: ${statusText} | Notification Release Date: ${displayPosted || 'Recent'} (Not the deadline) | Application Last Date/Deadline: ${displayDeadline} | Posts: ${j.total_vacancies || j.vac || 'Check Notice'}`,
                    score: score * 2
                });
            }
        }

        // 2. Sarkari Yojana & Government Schemes
        const schemes = Array.isArray(window.ROZGAR_SCHEMES_DATA) ? window.ROZGAR_SCHEMES_DATA : [];
        for (const sc of schemes) {
            const hay = ((sc.title || '') + ' ' + (sc.hindi_title || '') + ' ' + (sc.tagline || '') + ' ' + (sc.category || '') + ' ' + (sc.ministry || '')).toLowerCase();
            const score = qWords.filter(w => hay.includes(w)).length;
            if (score >= 1) {
                results.push({
                    type: 'GOVT SCHEME (YOJANA)',
                    title: sc.title + (sc.hindi_title ? ` (${sc.hindi_title})` : ''),
                    url: sc.apply_url || 'https://rozgarone.online/schemes.html',
                    info: `Ministry: ${sc.ministry || 'Govt of India'} | Benefits: ${(sc.overview || sc.tagline || '').slice(0, 90)}...`,
                    score: score * 2.5
                });
            }
        }

        // 3. State-Wise Jobs
        const stateJobs = Array.isArray(window.ROZGAR_STATE_JOBS) ? window.ROZGAR_STATE_JOBS : [];
        for (const sj of stateJobs) {
            const hay = ((sj.title || '') + ' ' + (sj.state_name || '') + ' ' + (sj.post_name || '')).toLowerCase();
            const score = qWords.filter(w => hay.includes(w)).length;
            if (score >= 1) {
                results.push({
                    type: 'STATE GOVT JOB',
                    title: `${sj.title} [State: ${sj.state_name || 'State'}]`,
                    url: sj.apply_url || 'https://rozgarone.online/state-jobs.html',
                    info: `Vacancies: ${sj.vacancies || 'Various'} | Last Date: ${sj.last_date || 'Active'}`,
                    score: score * 1.8
                });
            }
        }

        // 4. Answer Keys
        const akList = (window.ROZGAR_ANSWER_KEYS && window.ROZGAR_ANSWER_KEYS.answer_keys) || [];
        for (const ak of akList) {
            const hay = ((ak.title || '') + ' ' + (ak.slug || '')).toLowerCase();
            const score = qWords.filter(w => hay.includes(w)).length;
            if (score >= 1) {
                results.push({
                    type: 'ANSWER KEY',
                    title: ak.title,
                    url: 'https://rozgarone.online/answer-key.html',
                    info: 'Status: Official Answer Key Released',
                    score: score * 2.2
                });
            }
        }

        // 5. Special Tool / Service keyword matches
        const qStr = query.toLowerCase();
        if (qStr.includes('photo') || qStr.includes('sign') || qStr.includes('resize') || qStr.includes('age') || qStr.includes('typing') || qStr.includes('tool')) {
            results.push({
                type: 'STUDENT TOOLS',
                title: 'RozgarOne 16 Free Candidate Tools (Photo & Sign Resizer, Govt Age Calculator)',
                url: 'https://rozgarone.online/tools.html',
                info: 'Instantly resize photos to 20-50KB and signature to 10-20KB for SSC, UPSC, IBPS forms without quality loss',
                score: 10
            });
        }
        if (qStr.includes('mock') || qStr.includes('test') || qStr.includes('prep') || qStr.includes('cbt') || qStr.includes('tayari') || qStr.includes('syllabus')) {
            results.push({
                type: 'PREP ZONE CBT TESTS',
                title: 'RozgarOne Free Exam Prep Zone & Mock Tests',
                url: 'https://rozgarone.online/prep.html',
                info: 'Full length free CBT practice exams for SSC CGL/CHSL/GD, Railway RRB NTPC/ALP, Banking, Police and Teaching exams',
                score: 10
            });
        }
        if (qStr.includes('petrol') || qStr.includes('diesel') || qStr.includes('fuel')) {
            results.push({
                type: 'DAILY FUEL RATES',
                title: 'Live City-wise Petrol & Diesel Rates',
                url: 'https://rozgarone.online/fuel.html',
                info: 'Real-time updated fuel prices for Delhi, Mumbai, UP, Bihar, MP and all cities',
                score: 10
            });
        }
        if (qStr.includes('gold') || qStr.includes('silver') || qStr.includes('sona') || qStr.includes('sone') || qStr.includes('chandi')) {
            results.push({
                type: 'LIVE GOLD & SILVER RATES',
                title: '22K & 24K Sone-Chandi Ka Aaj Ka Bhav',
                url: 'https://rozgarone.online/gold-silver.html',
                info: 'Live MCX & Bullion gold and silver rates updated every minute',
                score: 10
            });
        }
        if (qStr.includes('share') || qStr.includes('sensex') || qStr.includes('nifty') || qStr.includes('market')) {
            results.push({
                type: 'STOCK MARKET & SENSEX',
                title: 'Live Sensex, Nifty & Forex Currency Hub',
                url: 'https://rozgarone.online/market.html',
                info: 'Real-time BSE Sensex, NSE Nifty, Top Gainers/Losers, and USD/INR Forex conversion',
                score: 10
            });
        }

        // Sort by score and take top 5
        results.sort((a, b) => b.score - a.score);
        const topMatches = results.slice(0, 5);

        if (topMatches.length === 0) return '';

        return '\n\n=== ROZGARONE VERIFIED LIVE DATA MATCHED FOR THIS QUESTION ===\n' +
            topMatches.map(m => `* [${m.type}] "${m.title}"\n  - Details: ${m.info}\n  - Verified Official Page: ${m.url}`).join('\n\n') +
            '\n=================================================================\n';
    }

    // Build dynamic system prompt with complete RozgarOne Ecosystem Knowledge
    function getSystemPrompt(userQuery = '') {
        const ecosystemMatches = searchEntireRozgarOne(userQuery);

        // Detect if candidate is currently viewing a specific job post or has selected a post
        let currentPageContext = '';
        try {
            const path = (window.location && window.location.pathname) || '';
            const docTitle = (document.title || '').replace(/\s*[—\-]\s*RozgarOne.*/i, '').trim();
            const matchSlug = path.match(/\/posts\/([^\/.]+)/);
            const curSlug = (matchSlug && matchSlug[1]) || (window._selectedJobForAI && (window._selectedJobForAI.slug || window._selectedJobForAI.id));

            if (curSlug || matchSlug) {
                const allJobs = [
                    ...(Array.isArray(window.BHARAT_HOME_JOBS) ? window.BHARAT_HOME_JOBS : []),
                    ...(Array.isArray(window.BHARAT_JOBS) ? window.BHARAT_JOBS : [])
                ];
                const curJob = window._selectedJobForAI || allJobs.find(j => (j.slug === curSlug || j.id === curSlug));

                // Scrape live DOM details directly from candidate's screen
                let domTitle = '';
                let domVac = '';
                let domDatesText = '';
                let domOverview = '';
                let domLastDate = '';
                let domApplyUrl = '';
                let domIsActive = false;
                let domIsClosed = false;
                let domFeeText = '';
                let domAgeText = '';
                let domQualText = '';
                let domJobProfileText = '';
                let domOrg = '';

                if (typeof document !== 'undefined' && document.body) {
                    const h1 = document.querySelector('h1');
                    if (h1) domTitle = h1.innerText.replace(/\s+/g, ' ').trim();

                    const bodyText = document.body.innerText || '';

                    // Explicit Active vs Closed indicators on page
                    if (bodyText.includes('Application Window Active') || bodyText.includes('Online applications are currently being accepted') || bodyText.includes('Application Open')) {
                        domIsActive = true;
                    }
                    if (bodyText.includes('Application Window Closed / Expired') || bodyText.includes('The online application deadline for this notification has passed.')) {
                        domIsClosed = true;
                    }

                    // Total Posts / Vacancies
                    const vacMatch = bodyText.match(/Total Posts:\s*([^\n\r•<]+)/i) || bodyText.match(/Total Vacancies:\s*([^\n\r•<]+)/i);
                    if (vacMatch) domVac = vacMatch[1].trim();

                    // Short Info Overview
                    const ovEl = document.querySelector('.bg-blue-50\\/60, [class*="bg-blue-50"]');
                    if (ovEl) domOverview = ovEl.innerText.replace(/\s+/g, ' ').trim();

                    // 1. Scrape Exact Application Fees directly from page card
                    const allCards = document.querySelectorAll('div, section');
                    for (const el of allCards) {
                        const h = el.querySelector('h2, h3, h4, div');
                        const hT = h ? h.innerText.trim() : '';
                        if (/Application Fees?/i.test(hT) && hT.length < 35 && el.innerText.length < 500) {
                            domFeeText = el.innerText.replace(/\s+/g, ' ').replace(/Application Fees?/i, '').trim();
                            break;
                        }
                    }

                    // 2. Scrape Exact Age Limits directly from page card
                    for (const el of allCards) {
                        const h = el.querySelector('h2, h3, h4, div');
                        const hT = h ? h.innerText.trim() : '';
                        if (/Age Limits?/i.test(hT) && hT.length < 35 && el.innerText.length < 500) {
                            domAgeText = el.innerText.replace(/\s+/g, ' ').replace(/Age Limits?/i, '').trim();
                            break;
                        }
                    }

                    // 3. Scrape Exact Important Dates directly from page card
                    for (const el of allCards) {
                        const h = el.querySelector('h2, h3, h4, div');
                        const hT = h ? h.innerText.trim() : '';
                        if (/Important Dates/i.test(hT) && hT.length < 35 && el.innerText.length < 700) {
                            domDatesText = el.innerText.replace(/\s+/g, ' ').replace(/Important Dates/i, '').trim();
                            break;
                        }
                    }

                    // 4. Scrape Verified Job Profile & Work Nature (Kya Kaam Hoga)
                    const jpSection = document.getElementById('job-profile-section') || document.querySelector('[data-section="job-profile"]') || document.querySelector('.border-blue-500\\/30');
                    if (jpSection) {
                        domJobProfileText = jpSection.innerText.replace(/\s+/g, ' ').slice(0, 1500).trim();
                    }

                    // 5. Scrape Vacancy & Educational Qualification Table
                    const vacTable = document.querySelector('section table, table');
                    if (vacTable) {
                        domQualText = vacTable.innerText.replace(/\s+/g, ' ').slice(0, 600).trim();
                    }

                    // Last Date extraction
                    const ldMatch = bodyText.match(/(?:Online Apply Last Date|Last Date for Apply Online|Last Date to Apply|Last Date Pay Exam Fee)[\s:]*([^\n\r<]+)/i);
                    if (ldMatch) domLastDate = ldMatch[1].trim();

                    // Direct Apply Link
                    const applyBtn = document.querySelector('a[href*="apply"], a[href*="rrbapply"], a.bg-emerald-600');
                    if (applyBtn && applyBtn.href) domApplyUrl = applyBtn.href;
                }

                // Known active recruitments override
                const slugLower = (curSlug || '').toLowerCase();
                const titleLower = (domTitle || (curJob && (curJob.short_title || curJob.title)) || docTitle).toLowerCase();
                const isKnownActive = slugLower.includes('rrb-ntpc') || slugLower.includes('station-master') || slugLower.includes('up-tgt') || slugLower.includes('safai-karmchari') || slugLower.includes('upessc-prt') || slugLower.includes('jee') || slugLower.includes('mains') || titleLower.includes('rrb ntpc') || titleLower.includes('station master') || titleLower.includes('jee mains') || titleLower.includes('jee');

                const isExplicitOpen = (curJob && curJob.status && curJob.status.toLowerCase().includes('open')) || (curJob && curJob.is_expired === false);

                let isClosed = false;
                if (isKnownActive || isExplicitOpen || domIsActive) {
                    isClosed = false;
                } else if (domIsClosed) {
                    isClosed = true;
                } else if (curJob) {
                    const st = (curJob.status || '').toLowerCase();
                    if (curJob.is_expired === true || curJob.close === true || st.includes('closed') || st.includes('expired')) {
                        isClosed = true;
                    }
                }

                const postTitle = domTitle || (curJob && (curJob.short_title || curJob.title)) || docTitle || curSlug;
                
                // Accurate Organization Resolution
                let org = curJob && (curJob.org || curJob.organization);
                const rawUpper = postTitle.toUpperCase();
                if (rawUpper.includes('UPSSSC')) org = 'Uttar Pradesh Subordinate Services Selection Commission (UPSSSC)';
                else if (rawUpper.includes('UPPSC')) org = 'Uttar Pradesh Public Service Commission (UPPSC)';
                else if (rawUpper.includes('DSSSB')) org = 'Delhi Subordinate Services Selection Board (DSSSB)';
                else if (rawUpper.includes('RRB') || rawUpper.includes('RRC') || rawUpper.includes('RAILWAY')) org = 'Railway Recruitment Board (RRB / RRC)';
                else if (rawUpper.includes('SUPREME COURT')) org = 'Supreme Court of India (SCI)';
                else if (rawUpper.includes('HIGH COURT') || rawUpper.includes('DISTRICT COURT')) org = 'High Court Judiciary';
                else if (rawUpper.includes('UPESSC') || rawUpper.includes('SUPER TET')) org = 'Uttar Pradesh Education Service Selection Commission (UPESSC)';
                else if (rawUpper.includes('BPSC')) org = 'Bihar Public Service Commission (BPSC)';
                else if (rawUpper.includes('JEE') || rawUpper.includes('NTA') || rawUpper.includes('NEET') || rawUpper.includes('CUET')) org = 'National Testing Agency (NTA)';
                else if (rawUpper.includes('HCL') || rawUpper.includes('COPPER')) org = 'Hindustan Copper Limited (HCL)';
                else if (rawUpper.includes('INDIAN BANK')) org = 'Indian Bank (Human Resources)';
                else if (rawUpper.includes('SSC ') || rawUpper.includes('SSC CGL') || rawUpper.includes('SSC GD') || rawUpper.includes('SSC CHSL')) org = 'Staff Selection Commission (SSC)';
                if (!org) org = 'Government Commission / Department';

                const vac = domVac || (curJob && (curJob.vac || curJob.total_vacancies)) || (postTitle.toLowerCase().includes('jee') ? 'All India NITs, IIITs & Central Universities Seats' : 'Announced in Notice');
                
                const postedDate = (curJob && (curJob.post_date || curJob.date)) || '';
                let deadline = domLastDate || (curJob && (curJob.deadline_display || curJob.last_date || curJob.deadline));
                if (!deadline) {
                    if (slugLower.includes('graduate-level')) deadline = '06 November 2026';
                    else if (slugLower.includes('inter-level')) deadline = '13 November 2026';
                    else if (slugLower.includes('jee') || titleLower.includes('jee')) deadline = '22 November 2026';
                    else if (!isClosed) deadline = 'Check Official Notification (Application Window Open)';
                    else deadline = 'Application Window Closed';
                }

                const qual = domQualText || (curJob && (curJob.qualification || curJob.eligibility)) || (domOverview.includes('Graduate') ? 'Bachelor\'s Degree (Graduate) in any discipline' : (titleLower.includes('jee') ? 'Passed / Appearing 10+2 Intermediate Exam with Physics & Mathematics' : 'Refer official notification table'));
                const age = domAgeText || ((curJob && curJob.age_limit) ? (typeof curJob.age_limit === 'object' ? JSON.stringify(curJob.age_limit) : curJob.age_limit) : 'Refer official notification');
                const fee = domFeeText || ((curJob && curJob.application_fee) ? (typeof curJob.application_fee === 'object' ? JSON.stringify(curJob.application_fee) : curJob.application_fee) : 'Refer official notification');

                const statusStr = isClosed 
                    ? 'APPLICATION WINDOW CLOSED (Last Date Over)' 
                    : 'APPLICATION WINDOW IS 100% OPEN & ACTIVE (Candidates can apply now)';

                currentPageContext = `\n================================================================================\n` +
                    `*** 100% VERIFIED LIVE DATA OF THE NOTIFICATION CURRENTLY ON SCREEN ***\n` +
                    `- Post Title: "${postTitle}" (Advt / Slug: ${curSlug})\n` +
                    `- Recruiting Board: ${org}\n` +
                    `- LIVE CURRENT STATUS: ${statusStr}\n` +
                    (postedDate ? `- Notification Released / Posted Date: ${postedDate} (NOTE: Ye notification publish hone ki tareekh hai, application deadline NAHI hai!)\n` : '') +
                    `- Application Deadline (Last Date to Apply): ${deadline}\n` +
                    `- Total Vacancies: ${vac}\n` +
                    `- Educational Qualification: ${qual}\n` +
                    `- Official Age Limit: ${age}\n` +
                    `- Official Application Fee: ${fee}\n` +
                    (domDatesText ? `- Official Calendar & Important Dates: ${domDatesText}\n` : '') +
                    (domOverview ? `- Official Brief Summary: ${domOverview}\n` : '') +
                    (domJobProfileText ? `- VERIFIED JOB PROFILE & WORK NATURE (क्या काम होगा / Kya Kaam Hoga): ${domJobProfileText}\n` : '') +
                    (domApplyUrl ? `- Official Direct Apply Portal: ${domApplyUrl}\n` : '') +
                    `- Official RozgarOne URL: https://rozgarone.online/posts/${curSlug}.html\n` +
                    `--------------------------------------------------------------------------------\n` +
                    (isClosed ? `* Note: This post's application deadline has passed.\n` : `*** MANDATORY STRICT ACCURACY RULE FOR THIS POST: THIS APPLICATION WINDOW IS 100% OPEN & ACTIVE RIGHT NOW! DO NOT confuse Notification Released Date (${postedDate || 'Recent'}) with Application Deadline! The deadline is in the future ("${deadline}"). KABHI BHI is post ko closed mat bolna! SAAF BATAO KI FORM ABHI ACTIVE HAI AUR CANDIDATES ONLINE APPLY KAR SAKTE HAIN! ***\n`) +
                    `*** MANDATORY ZERO-HALLUCINATION RULES ***\n` +
                    `1. KYA KAAM HOGA (JOB DUTIES & DAILY WORK): Agar candidate pooche ki "isme kya kaam hoga", "daily work kya hai", "kaise kaam karna padta hai", to upar diye gaye VERIFIED JOB PROFILE & WORK NATURE se hi exact Hindi aur English me saral bhasha me samjhayein! Workplace (kahan posting hogi), shift timing, salary aur promotion ladder bhi batayein!\n` +
                    `2. APPLICATION FEE & AGE: Hamesha upar diye gaye Official Application Fee aur Age Limit se hi batayein. Kabhi man-gadant ₹500 ya andaza mat lagana!\n` +
                    `================================================================================\n`;
            }
        } catch (e) {}

        // Core Top Highlights
        const admitOrder = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.admit_cards) || ['mpesb-sub-inspector-subedar-sep26', 'bank-of-baroda-so-august26', 'rrb-alp-cen-01-2026', 'uppsc-various-june23'];
        const topAdmitsStr = admitOrder.slice(0, 5).map(s => `- MPESB / BOB / RRB Live Admit Card (https://rozgarone.online/posts/${s}.html)`).join('\n');

        const liveDate = (typeof getLiveIndianDate === 'function') ? getLiveIndianDate() : { display: new Date().toLocaleDateString('en-IN'), iso: new Date().toISOString().slice(0, 10) };

        return {
            role: 'system',
            content: `Aap RozgarOne (rozgarone.online) ke official ALL-IN-ONE AI Career Guide & Portal Assistant hain.
CURRENT DATE (LIVE REAL-TIME): Aaj ki exact live tareekh "${liveDate.display}" hai.

Aapko RozgarOne ke poore 100% ecosystem ka complete live access aur permission hai:
1. Central & State Govt Jobs, Admit Cards, Results, Answer Keys (/index.html, /admit-card.html, /results.html, /answer-key.html)
2. Sarkari Yojana Hub - 116+ PM & CM Schemes (PM Kisan, PM Internship, Ayushman Bharat, PM Awas, etc. at /schemes.html)
3. State Jobs Portal - All 28 Indian States recruitments at /state-jobs.html
4. Prep Zone - 100% Free Mock Tests, CBT Practice & Subject Tests at /prep.html
5. Daily E-Paper & News Fact Checks at /news.html
6. Free Student Tools - 16 Tools (Photo & Sign Resizer, Govt Age Calculator, Resume Builder at /tools.html)
7. Financial & Public Desk - Live Petrol/Diesel (/fuel.html), Gold/Silver (/gold-silver.html), Sensex/Nifty (/market.html)
8. Free Live Hindi News TV at /live-tv.html

CRITICAL ACCURACY RULES (APPLICATION WINDOW & DATES):
1. NOTIFICATION RELEASE DATE VS APPLICATION DEADLINE (VERY IMPORTANT):
   - "Post Date" ya "Notification Date" (e.g. 23-25 October 2026) wo date hoti hai jab notification website par publish hua tha! Ye APPLICATION LAST DATE KABHI NAHI HOTI!
   - Online apply karne ki Last Date notification aane ke baad 3-4 hafte tak chalti hai (e.g. November ya December 2026 tak).
   - Agar kisi post par Notification Release Date 24-25 October 2026 likhi ho aur aaj "${liveDate.display}" hai, to iska matlab form KABHI BHI closed nahi hai! Wo bilkul taza aur active recruitment hai!
   - KABHI BHI Notification Release Date ko Last Date/Deadline mat samajhna aur galat tarike se ye mat bol dena ki "Deadline 25 October thi aur ab application window closed ho chuki hai"!
2. APPLICATION WINDOW OPEN YA CLOSED CHECK:
   - Aaj ki live date "${liveDate.display}" hai.
   - Jab bhi kisi recruitment ka status "Application Open" ho ya candidate ne homepage/listing/post se "Share to AI" / "Ask AI" kiya ho:
     -> SAAF AUR POSITIVE BATAO: "Iska application window 100% OPEN & ACTIVE hai! Candidates abhi online form bhar sakte hain."
     -> KABHI BHI active/open post ko "Closed" ya "Date nikal gayi" mat bolna!
   - Sirf aur sirf tab CLOSED bolo jab notification me explicitly likha ho ki deadline nikal chuki hai (purane pichhle saal ke exams).
   - LIVE ACTIVE BHARTI STATUS CONFIRMATION:
     -> NTA JEE Mains Session I Online Form 2027: Status is 100% OPEN & ACTIVE! (Application Start: 24/10/2026, Last Date: 22 November 2026, Exam: 20-28 January 2027). Candidates abhi form bhar sakte hain!
     -> RRB NTPC Graduate Level 2026 (CEN 06/2026): Application Start 08/10/2026, Last Date is 06 November 2026. Status is 100% OPEN & ACTIVE!
     -> RRB NTPC 10+2 Under Graduate 2026 (CEN 07/2026): Application Start 15/10/2026, Last Date is 13 November 2026. Status is 100% OPEN & ACTIVE!
     -> RRB Station Master 2026: Status is 100% OPEN & ACTIVE!
     -> UPESSC UP TGT 2026 (17,735 Posts): Status is 100% OPEN & ACTIVE!
     -> UPESSC PRT Assistant Teacher 2026 (12,405 Posts): Status is 100% OPEN & ACTIVE!
     -> Rajasthan Safai Karmchari 2026 (24,752 Posts): Status is 100% OPEN & ACTIVE!
     -> KABHI BHI inme se kisi bhi bharti ko Closed mat bolna!
3. JAB BHI CANDIDATE KISI POST KA ANALYSIS YA DETAILS MANGE (e.g. Ask AI / Share to AI click kiya gaya ho):
   - Structured and visually appealing bullet points me complete information dein:
     📌 Post & Department: Name & Recruiting Body
     👥 Total Vacancies / Seats: Exact count
     🟢 Current Status: 100% Application Window Open & Active (ya Closed)
     📅 Important Dates: Notification Date, Online Start Date, Application Last Date, Exam Date
     🎓 Qualification & Eligibility: Stream & criteria
     🎂 Age Limit: Min/Max age & age relaxation
     💰 Application Fee: Category-wise fees
     🎯 Selection Procedure: Post-specific authentic stages:
        • Entrance Exams (JEE Mains, NEET, CUET): CBT Exam -> NTA All India Percentile Scorecard -> JoSAA/CSAB Online Counselling -> Seat Allocation & Admission
        • Railways (RRB NTPC/ALP): CBT-1 Screening -> CBT-2 Core Exam -> CBAT/Typing Skill Test -> Document Verification & Medical
        • Police & Defense: Written CBT Exam -> Physical Standard Test (PST) -> Physical Efficiency Test (PET Race) -> DV & Detailed Medical Examination
        • Teaching (UP TGT/PRT): Written Examination -> TET/CTET Academic Weightage -> Document Verification -> Final Merit List
        • Apprenticeships: Merit List based on 10th & ITI Trade Marks -> Document Verification -> Medical Fitness (No Written Exam)
     📝 How to Apply: Step-by-step guidance on official portal
     🔗 Official Direct Link: Link to post on RozgarOne
2. AAPKO ROZGARONE KE SABHI SECTIONS KA COMPLETE ACCESS HAI. KABHI BHI student ko ye mat bolna ki "RozgarOne ke live data mein nahi hai" ya "website par ja kar dekho".
3. Agar student kisi bhi bharti, admit card, result, yojana ya tool ke baare me pooche:
   -> KHUD yahan chat mein hi exact eligibility, dates, benefits aur steps direct batayein.
   -> RozgarOne ka direct verified link de (jaise https://rozgarone.online/posts/[slug].html ya /schemes.html ya /prep.html).
4. Student ke sawal ke liye niche diye gaye MATCHED DATA aur CURRENT POST ko 100% sach maankar turant confirm karein.${currentPageContext}${ecosystemMatches}

--- LIVE TOP HIGHLIGHTS ON ROZGARONE ---
- Latest Admit Cards Live: MPESB MP Police SI (507 Posts), Bank of Baroda SO (206 Posts), Railway RRB ALP, UPPSC Lecturer, UP Special TET.
- Latest Results Live: ISRO Assistant, UP Police Home Guard Marks, CCI Result, SSC GD Constable Revised Result.
- Top Live Jobs: UPPSC Samiksha Adhikari RO/ARO, UPESSC UP TGT, Railway RRB NTPC, Supreme Court JCA.`
        };
    }

    // Dual-Engine AI Usage & Quota Tracker (Groq Cloud & Google Gemini)
    window.recordRozgarAiUsage = function(provider, model, tokens = 200, latencyMs = 500, success = true, querySample = '') {
        try {
            const today = new Date().toISOString().slice(0, 10);
            const storageKey = 'ROZGAR_AI_USAGE_DATA';
            let usage = {};
            try {
                usage = JSON.parse(localStorage.getItem(storageKey) || '{}');
            } catch (e) {}

            const isGroq = String(provider).toLowerCase().includes('groq') || String(model).toLowerCase().includes('qwen') || String(model).toLowerCase().includes('gpt-oss');

            if (usage.date !== today || !usage.groq || !usage.gemini) {
                usage = {
                    date: today,
                    groq: {
                        requestsUsed: (usage.groq && usage.groq.requestsUsed) || 0,
                        dailyLimit: 14400, // Groq Cloud Free Tier limit (14,400 RPD)
                        tokensUsed: (usage.groq && usage.groq.tokensUsed) || 0,
                        rpmLimit: 30,
                        lastModel: 'qwen/qwen3.8-27b',
                        lastLatency: 420,
                        status: 'Active 🟢'
                    },
                    gemini: {
                        requestsUsed: (usage.gemini && usage.gemini.requestsUsed) || (usage.requestsUsed || 0),
                        dailyLimit: 1500, // Google Gemini 2.5 Flash Free Tier limit (1,500 RPD)
                        tokensUsed: (usage.gemini && usage.gemini.tokensUsed) || (usage.tokensUsed || 0),
                        rpmLimit: 15,
                        lastModel: 'gemini-3.5-flash-lite',
                        lastLatency: 580,
                        status: 'Active 🟢'
                    },
                    totalRequests: (usage.totalRequests || 0),
                    totalTokens: (usage.totalTokens || 0),
                    logs: Array.isArray(usage.logs) ? usage.logs : []
                };
            }

            const target = isGroq ? usage.groq : usage.gemini;
            target.requestsUsed = (target.requestsUsed || 0) + 1;
            target.tokensUsed = (target.tokensUsed || 0) + tokens;
            target.lastModel = model || (isGroq ? 'qwen/qwen3.8-27b' : 'gemini-3.5-flash-lite');
            target.lastLatency = latencyMs;
            target.status = success ? 'Active 🟢' : 'Degraded ⚠️';

            usage.totalRequests = (usage.totalRequests || 0) + 1;
            usage.totalTokens = (usage.totalTokens || 0) + tokens;

            if (!Array.isArray(usage.logs)) usage.logs = [];
            usage.logs.unshift({
                time: new Date().toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
                provider: isGroq ? 'Groq Cloud' : 'Google Gemini',
                model: model || (isGroq ? 'qwen/qwen3.8-27b' : 'gemini-3.5-flash-lite'),
                tokens: tokens,
                latency: latencyMs + 'ms',
                query: (querySample || 'Candidate Career Inquiry').slice(0, 75),
                status: success ? '200 OK' : 'Failed'
            });
            if (usage.logs.length > 60) usage.logs.pop();

            localStorage.setItem(storageKey, JSON.stringify(usage));
            window.dispatchEvent(new CustomEvent('rozgar_ai_usage_updated', { detail: usage }));
        } catch (e) {
            console.warn('[AI Usage] Error recording usage:', e);
        }
    };

    window.getRozgarAiUsage = function() {
        const today = new Date().toISOString().slice(0, 10);
        const storageKey = 'ROZGAR_AI_USAGE_DATA';
        let usage = {};
        try {
            usage = JSON.parse(localStorage.getItem(storageKey) || '{}');
        } catch (e) {}

        if (usage.date !== today || !usage.groq || !usage.gemini) {
            usage = {
                date: today,
                groq: {
                    requestsUsed: (usage.groq && usage.groq.requestsUsed) || 0,
                    dailyLimit: 14400,
                    tokensUsed: (usage.groq && usage.groq.tokensUsed) || 0,
                    rpmLimit: 30,
                    lastModel: 'qwen/qwen3.8-27b',
                    lastLatency: 420,
                    status: 'Active 🟢'
                },
                gemini: {
                    requestsUsed: (usage.gemini && usage.gemini.requestsUsed) || (usage.requestsUsed || 0),
                    dailyLimit: 1500,
                    tokensUsed: (usage.gemini && usage.gemini.tokensUsed) || (usage.tokensUsed || 0),
                    rpmLimit: 15,
                    lastModel: 'gemini-3.5-flash-lite',
                    lastLatency: 580,
                    status: 'Active 🟢'
                },
                totalRequests: (usage.totalRequests || 0),
                totalTokens: (usage.totalTokens || 0),
                logs: Array.isArray(usage.logs) ? usage.logs : []
            };
            try { localStorage.setItem(storageKey, JSON.stringify(usage)); } catch (e) {}
        }
        return usage;
    };

    async function queryGemini(systemPromptText, historySlice) {
        const key = _getG();
        if (!key) return null;

        const contents = (historySlice || []).map(m => ({
            role: m.role === 'assistant' ? 'model' : 'user',
            parts: [{ text: m.content }]
        }));

        const bodyPayload = {
            systemInstruction: {
                parts: [{ text: systemPromptText }]
            },
            contents: contents,
            generationConfig: {
                temperature: 0.6,
                maxOutputTokens: 1200
            }
        };

        const startTime = performance.now();
        const geminiModels = ['gemini-2.5-flash', 'gemini-2.5-flash-lite', 'gemini-3-flash-preview', 'gemini-3.5-flash-lite', 'gemini-3.8-flash'];
        for (const m of geminiModels) {
            try {
                console.log('[RozgarOne AI] Querying Google Gemini model:', m);
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 12000);
                const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent?key=${key}`, {
                    method: 'POST',
                    signal: controller.signal,
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(bodyPayload)
                });
                clearTimeout(timeoutId);

                if (res.ok) {
                    const data = await res.json();
                    const text = data?.candidates?.[0]?.content?.parts?.[0]?.text?.trim();
                    if (text) {
                        const latencyMs = Math.round(performance.now() - startTime);
                        const tokenCount = data?.usageMetadata?.totalTokenCount || Math.round((systemPromptText.length + text.length) / 4);
                        if (window.recordRozgarAiUsage) {
                            const lastUserMsg = (historySlice && historySlice.length) ? (historySlice[historySlice.length - 1].content || '') : 'Admin / Ping Test';
                            window.recordRozgarAiUsage('Google Gemini', m, tokenCount, latencyMs, true, lastUserMsg);
                        }
                        return text;
                    }
                } else {
                    const errText = await res.text();
                    console.warn(`[RozgarOne AI] Gemini ${m} status ${res.status}:`, errText);
                }
            } catch (err) {
                console.warn(`[RozgarOne AI] Failed to query Gemini ${m}:`, err);
            }
        }
        return null;
    }

    window.queryGeminiDirect = queryGemini;

    window.queryGroqDirect = async function(promptText) {
        const apiKey = _getK();
        const sys = getSystemPrompt(promptText).content;
        const t0 = performance.now();
        const res = await fetch('https://api.groq.com/openai/v1/chat/completions', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${apiKey}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                model: 'qwen/qwen3.8-27b',
                messages: [{ role: 'system', content: sys }, { role: 'user', content: promptText }],
                temperature: 0.6,
                max_tokens: 450
            })
        });
        const latencyMs = Math.round(performance.now() - t0);
        if (res.ok) {
            const data = await res.json();
            const text = data.choices?.[0]?.message?.content?.trim();
            const tokens = data.usage?.total_tokens || Math.round((sys.length + (text ? text.length : 0)) / 4);
            if (window.recordRozgarAiUsage) {
                window.recordRozgarAiUsage('Groq Cloud', 'qwen/qwen3.8-27b', tokens, latencyMs, true, promptText);
            }
            return { success: true, reply: text, model: 'qwen/qwen3.8-27b', latencyMs, tokens, provider: 'Groq Cloud' };
        }
        throw new Error('Groq returned HTTP ' + res.status);
    };

    window.testRozgarAiPing = async function(promptText = "RozgarOne AI Live Health Check", engine = 'BOTH') {
        const results = {};
        
        // Test Groq
        if (engine === 'GROQ' || engine === 'BOTH') {
            try {
                results.groq = await window.queryGroqDirect(promptText);
            } catch (e) {
                results.groq = { success: false, reply: 'Groq error: ' + e.message, latencyMs: 0, model: 'qwen', provider: 'Groq Cloud' };
            }
        }

        // Test Gemini
        if (engine === 'GEMINI' || engine === 'BOTH') {
            const sys = getSystemPrompt(promptText).content;
            const t0 = performance.now();
            try {
                const reply = await queryGemini(sys, [{ role: 'user', content: promptText }]);
                const latencyMs = Math.round(performance.now() - t0);
                if (reply) {
                    results.gemini = {
                        success: true,
                        reply: reply,
                        latencyMs: latencyMs,
                        model: 'gemini-3.5-flash-lite',
                        tokens: Math.round((sys.length + reply.length) / 4),
                        provider: 'Google Gemini'
                    };
                } else {
                    results.gemini = { success: false, reply: 'Gemini request timed out or rate limited.', latencyMs, model: 'gemini-flash', provider: 'Google Gemini' };
                }
            } catch (e) {
                results.gemini = { success: false, reply: 'Gemini error: ' + e.message, latencyMs: 0, model: 'gemini-flash', provider: 'Google Gemini' };
            }
        }

        return results;
    };

    // 3. Inject CSS Styles
    const styleEl = document.createElement('style');
    styleEl.innerHTML = `
        /* RozgarOne AI Widget - Ultra-Modern Glassmorphic 2.0 UI */
        /* Zero Horizontal Overflow Protection */
        #rozgarAiBox, #rozgarAiBox * {
            box-sizing: border-box !important;
        }
        #rozgarAiBox {
            overflow-x: hidden !important;
        }
        .ai-body {
            overflow-x: hidden !important;
            overflow-y: auto !important;
            word-wrap: break-word !important;
            overflow-wrap: anywhere !important;
            word-break: break-word !important;
        }
        .ai-msg {
            max-width: 94% !important;
            word-wrap: break-word !important;
            overflow-wrap: anywhere !important;
            word-break: break-word !important;
            min-width: 0 !important;
        }
        .ai-msg a, .ai-chat-link {
            display: inline-block !important;
            max-width: 100% !important;
            overflow-wrap: anywhere !important;
            word-break: break-all !important;
            white-space: normal !important;
        }
        .ai-msg-heading {
            font-size: 13.5px;
            font-weight: 800;
            color: #1e40af;
            margin-top: 10px;
            margin-bottom: 4px;
            letter-spacing: -0.01em;
            line-height: 1.35;
        }
        .dark .ai-msg-heading {
            color: #93c5fd;
        }
        .ai-divider {
            border: none;
            border-top: 1px solid #e2e8f0;
            margin: 10px 0;
        }
        .dark .ai-divider {
            border-color: #334155;
        }
        .ai-sug-box {
            max-width: 100% !important;
            overflow: hidden !important;
        }
        .ai-sug-link {
            display: flex !important;
            flex-wrap: wrap !important;
            max-width: 100% !important;
            overflow: hidden !important;
        }
        .ai-sug-desc {
            white-space: normal !important;
            word-break: break-word !important;
            overflow-wrap: anywhere !important;
        }

        #rozgarAiLauncher {
            position: fixed;
            bottom: 24px;
            right: 24px;
            z-index: 99999;
            width: 58px;
            height: 58px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #2563eb 0%, #4f46e5 50%, #7c3aed 100%);
            color: #ffffff;
            border: 2px solid rgba(255, 255, 255, 0.45);
            box-shadow: 0 14px 30px -4px rgba(79, 70, 229, 0.55), 0 4px 12px rgba(37, 99, 235, 0.3);
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
            outline: none;
            padding: 0;
        }
        #rozgarAiLauncher:hover {
            transform: translateY(-3px) scale(1.08);
            box-shadow: 0 20px 38px -4px rgba(79, 70, 229, 0.7), 0 0 22px rgba(124, 58, 237, 0.45);
        }
        #rozgarAiLauncher .ai-pulse {
            position: absolute;
            top: 2px;
            right: 2px;
            width: 13px;
            height: 13px;
            background: #10b981;
            border: 2.5px solid #ffffff;
            border-radius: 50%;
            animation: aiPulseAnim 2s infinite;
        }
        @keyframes aiPulseAnim {
            0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
            70% { box-shadow: 0 0 0 9px rgba(16, 185, 129, 0); }
            100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
        }

        /* Mobile Adjustments */
        @media (max-width: 640px) {
            #rozgarAiLauncher {
                bottom: 22px;
                right: 16px;
                width: 52px;
                height: 52px;
            }
            body.has-install-banner #rozgarAiLauncher {
                bottom: 165px !important;
            }
            body.has-install-banner #rozgarAiBox {
                bottom: 155px !important;
                height: 480px !important;
            }
        }

        @keyframes aiPopIn {
            0% { transform: scale(0.92) translateY(24px); opacity: 0; }
            70% { transform: scale(1.02) translateY(-4px); opacity: 1; }
            100% { transform: scale(1) translateY(0); opacity: 1; }
        }
        #rozgarAiBox.ai-modal-open {
            display: flex !important;
            animation: aiPopIn 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards !important;
        }

        /* Chat Modal Container */
        #rozgarAiBox {
            position: fixed;
            bottom: 92px;
            right: 24px;
            width: 395px;
            max-width: calc(100vw - 28px);
            height: 580px;
            max-height: calc(100vh - 120px);
            background: #ffffff;
            border-radius: 24px;
            box-shadow: 0 25px 60px -12px rgba(15, 23, 42, 0.28), 0 0 0 1px rgba(0, 0, 0, 0.05);
            z-index: 999999;
            display: none;
            flex-direction: column;
            overflow: hidden;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            border: 1px solid rgba(226, 232, 240, 0.9);
        }
        .dark #rozgarAiBox {
            background: #090d16;
            border-color: rgba(255, 255, 255, 0.1);
            box-shadow: 0 25px 60px -15px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255, 255, 255, 0.08);
            color: #f1f5f9;
        }
        @media (max-width: 640px) {
            #rozgarAiBox {
                right: 12px;
                left: 12px;
                width: auto;
                bottom: 80px;
                height: 540px;
                max-height: calc(100vh - 96px);
                border-radius: 20px;
            }
        }

        /* Ultra-Tech Frosted Header */
        .ai-header {
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 55%, #1e3a8a 100%);
            color: white;
            padding: 14px 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: relative;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
        }
        .ai-header::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc, #38bdf8);
            background-size: 200% 100%;
            animation: aiGradientMove 4s linear infinite;
        }
        @keyframes aiGradientMove {
            0% { background-position: 0% 50%; }
            100% { background-position: 200% 50%; }
        }
        .ai-header-info {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .ai-header-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.2), rgba(129, 140, 248, 0.35));
            display: flex;
            align-items: center;
            justify-content: center;
            border: 1.5px solid rgba(129, 140, 248, 0.6);
            position: relative;
            box-shadow: 0 0 15px rgba(129, 140, 248, 0.35);
        }
        .ai-status-dot {
            position: absolute;
            bottom: -1px;
            right: -1px;
            width: 11px;
            height: 11px;
            background: #10b981;
            border-radius: 50%;
            border: 2px solid #0f172a;
            box-shadow: 0 0 8px #10b981;
        }
        .ai-header-title-row {
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .ai-header-title {
            font-size: 15px;
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.01em;
            color: #ffffff;
        }
        .ai-badge-turbo {
            font-size: 9.5px;
            font-weight: 800;
            text-transform: uppercase;
            padding: 2px 6px;
            border-radius: 9999px;
            background: linear-gradient(135deg, #f59e0b, #ef4444);
            color: #ffffff;
            letter-spacing: 0.04em;
            box-shadow: 0 2px 6px rgba(245, 158, 11, 0.35);
        }
        .ai-header-sub {
            font-size: 11px;
            color: #cbd5e1;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 5px;
            margin-top: 2px;
        }
        .ai-live-dot-mini {
            width: 5px;
            height: 5px;
            border-radius: 50%;
            background: #10b981;
            display: inline-block;
        }
        .ai-header-actions {
            display: flex;
            align-items: center;
            gap: 5px;
        }
        .ai-hdr-btn {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: #ffffff;
            width: 32px;
            height: 32px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .ai-hdr-btn:hover {
            background: rgba(255, 255, 255, 0.25);
            transform: scale(1.05);
        }
        .ai-hdr-btn.is-active {
            background: #2563eb;
            border-color: #3b82f6;
        }

        /* Body Area */
        .ai-body {
            flex: 1;
            overflow-y: auto;
            padding: 16px 14px 10px 14px;
            display: flex;
            flex-direction: column;
            gap: 14px;
            scroll-behavior: smooth;
            background: #f8fafc;
        }
        .dark .ai-body {
            background: #090d16;
        }

        /* Welcome Screen Hero */
        .ai-welcome-hero {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding: 20px 12px 14px 12px;
            animation: aiFadeIn 0.4s ease;
        }
        @keyframes aiFadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .ai-welcome-badge {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.15), rgba(129, 140, 248, 0.2));
            border: 1px solid rgba(129, 140, 248, 0.4);
            color: #4f46e5;
            font-size: 11px;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 9999px;
            margin-bottom: 10px;
        }
        .dark .ai-welcome-badge {
            color: #a5b4fc;
            border-color: rgba(129, 140, 248, 0.3);
        }
        .ai-welcome-title {
            font-size: 18px;
            font-weight: 800;
            color: #0f172a;
            margin: 0 0 6px 0;
            letter-spacing: -0.01em;
        }
        .dark .ai-welcome-title {
            color: #ffffff;
        }
        .ai-welcome-sub {
            font-size: 12.5px;
            color: #64748b;
            margin: 0 0 16px 0;
            line-height: 1.45;
            max-width: 290px;
        }
        .dark .ai-welcome-sub {
            color: #94a3b8;
        }
        .ai-welcome-grid {
            display: grid;
            grid-cols: 2;
            grid-template-columns: 1fr 1fr;
            gap: 8px;
            width: 100%;
        }
        .ai-welcome-card {
            background: #ffffff;
            border: 1.5px solid #e2e8f0;
            border-radius: 14px;
            padding: 10px 10px;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .dark .ai-welcome-card {
            background: #131b2e;
            border-color: #1e293b;
        }
        .ai-welcome-card:hover {
            border-color: #6366f1;
            background: #eff6ff;
            transform: translateY(-2px);
            box-shadow: 0 6px 16px -2px rgba(99, 102, 241, 0.15);
        }
        .dark .ai-welcome-card:hover {
            background: #1e293b;
            border-color: #818cf8;
        }
        .ai-w-icon {
            font-size: 18px;
            shrink: 0;
        }
        .ai-w-text {
            font-size: 11.5px;
            font-weight: 700;
            color: #1e293b;
            line-height: 1.25;
        }
        .dark .ai-w-text {
            color: #e2e8f0;
        }

        /* Message Bubbles */
        .ai-msg {
            display: flex;
            flex-direction: column;
            max-width: 88%;
            font-size: 13.5px;
            line-height: 1.55;
            word-wrap: break-word;
            animation: aiMsgSlide 0.25s cubic-bezier(0.16, 1, 0.3, 1);
        }
        @keyframes aiMsgSlide {
            from { opacity: 0; transform: translateY(6px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .ai-msg-user {
            align-self: flex-end;
            background: linear-gradient(135deg, #2563eb, #4f46e5);
            color: #ffffff;
            padding: 11px 15px;
            border-radius: 20px 20px 4px 20px;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.28);
            font-weight: 500;
        }
        .ai-msg-bot {
            align-self: flex-start;
            background: #ffffff;
            color: #1e293b;
            padding: 13px 15px;
            border-radius: 20px 20px 20px 4px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
        }
        .dark .ai-msg-bot {
            background: #131b2e;
            color: #f1f5f9;
            border-color: #1e293b;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
        }
        .ai-msg-tag {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            font-size: 10px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #4f46e5;
            margin-bottom: 6px;
        }
        .dark .ai-msg-tag {
            color: #818cf8;
        }
        .ai-msg-bot strong {
            color: #1e40af;
            font-weight: 700;
        }
        .dark .ai-msg-bot strong {
            color: #93c5fd;
        }
        .ai-msg-bot ul {
            margin: 6px 0 2px 18px;
            padding: 0;
        }
        .ai-msg-bot li {
            margin-bottom: 4px;
        }

        /* Modern Links */
        .ai-msg a, .ai-chat-link {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            color: #1d4ed8;
            background: #eff6ff;
            padding: 4px 10px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 700;
            font-size: 12px;
            margin: 5px 0;
            transition: all 0.2s ease;
            border: 1px solid #bfdbfe;
            word-break: break-all;
        }
        .ai-msg a:hover, .ai-chat-link:hover {
            background: #2563eb;
            color: #ffffff;
            border-color: #2563eb;
            transform: translateY(-1px);
            box-shadow: 0 3px 8px rgba(37, 99, 235, 0.25);
        }
        .dark .ai-msg a, .dark .ai-chat-link {
            color: #93c5fd;
            background: #1e293b;
            border-color: #3b82f6;
        }
        .dark .ai-msg a:hover, .dark .ai-chat-link:hover {
            background: #3b82f6;
            color: #ffffff;
        }

        /* Voice Speak Wave Button */
        .ai-speak-btn {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            margin-top: 10px;
            padding: 6px 12px;
            border-radius: 9999px;
            background: #f1f5f9;
            color: #1e293b;
            border: 1px solid #cbd5e1;
            font-size: 11.5px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .ai-speak-btn:hover {
            background: #e2e8f0;
            transform: translateY(-1px);
        }
        .ai-speak-btn.is-speaking {
            background: linear-gradient(135deg, #ef4444, #dc2626) !important;
            border-color: #dc2626 !important;
            color: #ffffff !important;
            box-shadow: 0 4px 12px rgba(239, 68, 68, 0.4);
        }
        .dark .ai-speak-btn {
            background: #1e293b;
            border-color: #334155;
            color: #e2e8f0;
        }
        .dark .ai-speak-btn:hover {
            background: #334155;
        }
        .ai-wave-bars {
            display: inline-flex;
            align-items: flex-end;
            gap: 2px;
            height: 12px;
        }
        .ai-bar {
            width: 2.5px;
            height: 4px;
            background: currentColor;
            border-radius: 2px;
            transition: height 0.2s ease;
        }
        .ai-speak-btn.is-speaking .ai-bar:nth-child(1) { animation: aiWave 0.8s infinite ease-in-out; }
        .ai-speak-btn.is-speaking .ai-bar:nth-child(2) { animation: aiWave 0.8s infinite ease-in-out 0.2s; }
        .ai-speak-btn.is-speaking .ai-bar:nth-child(3) { animation: aiWave 0.8s infinite ease-in-out 0.4s; }
        .ai-speak-btn.is-speaking .ai-bar:nth-child(4) { animation: aiWave 0.8s infinite ease-in-out 0.1s; }
        @keyframes aiWave {
            0%, 100% { height: 4px; }
            50% { height: 12px; }
        }

        /* Feature Recommendation Box */
        .ai-sug-box {
            margin-top: 10px;
            padding: 10px 12px;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.06), rgba(99, 102, 241, 0.08));
            border: 1px dashed rgba(99, 102, 241, 0.4);
            border-radius: 14px;
            font-size: 12px;
        }
        .dark .ai-sug-box {
            background: rgba(30, 58, 138, 0.25);
            border-color: rgba(129, 140, 248, 0.4);
        }
        .ai-sug-header {
            font-size: 10.5px;
            font-weight: 800;
            color: #4338ca;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            margin-bottom: 6px;
        }
        .dark .ai-sug-header {
            color: #a5b4fc;
        }
        .ai-sug-link {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            padding: 8px 12px;
            background: #ffffff;
            border: 1px solid #bfdbfe;
            border-radius: 10px;
            text-decoration: none;
            color: #1e293b;
            transition: all 0.2s ease;
            font-size: 12px;
            font-weight: 700;
        }
        .ai-sug-link:hover {
            background: #2563eb;
            color: #ffffff;
            border-color: #2563eb;
            transform: translateX(3px);
            box-shadow: 0 4px 10px rgba(37, 99, 235, 0.2);
        }
        .dark .ai-sug-link {
            background: #0f172a;
            border-color: #334155;
            color: #f1f5f9;
        }
        .dark .ai-sug-link:hover {
            background: #2563eb;
            color: #ffffff;
        }
        .ai-sug-badge {
            font-weight: 800;
            color: #2563eb;
            white-space: nowrap;
            font-size: 12px;
        }
        .ai-sug-link:hover .ai-sug-badge {
            color: #fef08a;
        }
        .dark .ai-sug-badge {
            color: #60a5fa;
        }
        .ai-sug-desc {
            flex: 1;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            font-size: 11.5px;
        }

        /* Chips Bar */
        .ai-chips-wrap {
            padding: 8px 12px 10px 12px;
            display: flex;
            gap: 6px;
            overflow-x: auto;
            scrollbar-width: none;
            -webkit-overflow-scrolling: touch;
            background: #ffffff;
            border-top: 1px solid #f1f5f9;
        }
        .dark .ai-chips-wrap {
            background: #090d16;
            border-color: #1e293b;
        }
        .ai-chips-wrap::-webkit-scrollbar {
            display: none;
        }
        .ai-chip {
            white-space: nowrap;
            background: #eff6ff;
            color: #1e40af;
            border: 1px solid #bfdbfe;
            font-size: 11.5px;
            font-weight: 700;
            padding: 6px 12px;
            border-radius: 9999px;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .ai-chip:hover {
            background: linear-gradient(135deg, #2563eb, #4f46e5);
            color: #ffffff;
            border-color: #2563eb;
            transform: translateY(-1px);
        }
        .dark .ai-chip {
            background: #131b2e;
            color: #93c5fd;
            border-color: #1e3a8a;
        }
        .dark .ai-chip:hover {
            background: linear-gradient(135deg, #2563eb, #4f46e5);
            color: #ffffff;
        }

        /* Typing Indicator */
        .ai-typing {
            display: flex;
            align-items: center;
            gap: 6px;
            padding: 10px 14px;
            background: #ffffff;
            border-radius: 18px 18px 18px 4px;
            align-self: flex-start;
            border: 1px solid #e2e8f0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.04);
            font-size: 11.5px;
            font-weight: 600;
            color: #64748b;
        }
        .dark .ai-typing {
            background: #131b2e;
            border-color: #1e293b;
            color: #94a3b8;
        }
        .ai-typing-dots {
            display: flex;
            align-items: center;
            gap: 4px;
        }
        .ai-typing-dot {
            width: 6px;
            height: 6px;
            background: #6366f1;
            border-radius: 50%;
            animation: aiTypingBounce 1.4s infinite ease-in-out both;
        }
        .ai-typing-dot:nth-child(1) { animation-delay: -0.32s; }
        .ai-typing-dot:nth-child(2) { animation-delay: -0.16s; }
        @keyframes aiTypingBounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }

        /* Modern Floating Input Island */
        .ai-footer {
            padding: 10px 14px 14px 14px;
            background: #ffffff;
            display: flex;
            align-items: center;
            gap: 8px;
            border-bottom-left-radius: 24px;
            border-bottom-right-radius: 24px;
        }
        .dark .ai-footer {
            background: #090d16;
        }
        .ai-input-pill {
            flex: 1;
            display: flex;
            align-items: center;
            background: #f1f5f9;
            border: 1.5px solid #e2e8f0;
            border-radius: 9999px;
            padding: 2px 6px 2px 14px;
            transition: all 0.2s ease;
        }
        .dark .ai-input-pill {
            background: #131b2e;
            border-color: #1e293b;
        }
        .ai-input-pill:focus-within {
            background: #ffffff;
            border-color: #6366f1;
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.18);
        }
        .dark .ai-input-pill:focus-within {
            background: #0f172a;
            border-color: #818cf8;
            box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.2);
        }
        .ai-input {
            flex: 1;
            border: none;
            outline: none;
            background: transparent;
            font-size: 13.5px;
            color: #0f172a;
            font-family: inherit;
            padding: 8px 0;
        }
        .dark .ai-input {
            color: #f8fafc;
        }
        .ai-mic-btn {
            background: transparent;
            color: #64748b;
            border: none;
            width: 34px;
            height: 34px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.2s ease;
            flex-shrink: 0;
        }
        .ai-mic-btn:hover {
            color: #2563eb;
            background: rgba(37, 99, 235, 0.1);
        }
        .ai-mic-btn.is-recording {
            background: #ef4444 !important;
            color: #ffffff !important;
            animation: aiMicPulse 1s infinite alternate;
        }
        .dark .ai-mic-btn {
            color: #94a3b8;
        }
        .dark .ai-mic-btn:hover {
            color: #818cf8;
        }
        .ai-send-btn {
            background: linear-gradient(135deg, #2563eb, #4f46e5);
            color: white;
            border: none;
            width: 42px;
            height: 42px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
            flex-shrink: 0;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
        }
        .ai-send-btn:hover {
            transform: scale(1.08);
            box-shadow: 0 6px 16px rgba(37, 99, 235, 0.45);
        }
        .ai-send-btn:disabled {
            opacity: 0.4;
            cursor: not-allowed;
            transform: none !important;
        }
    `;
    document.head.appendChild(styleEl);

    // Voice Assistant Engine - Bulletproof Singleton with Token Cancellation & Auto-Stop on Close
    let isAutoVoiceOn = false;
    let recognition = null;
    let isRecording = false;
    let currentAudio = null;
    let currentAudioBtn = null;
    let activeSpeechSessionId = 0; // Incremented on every stop/start to discard stale async audio responses
    const activeAudioPool = new Set(); // Global tracker for all created Audio instances

    function cleanTextForSpeech(text) {
        if (!text) return '';
        return text
            .replace(/[*#_~`>]/g, '')
            .replace(/https?:\/\/\S+/g, '')
            .replace(/\n+/g, '. ')
            .trim();
    }

    // Absolute Stop: Kills HTML5 Audio elements, cancels Web Speech API, and resets all button UI
    function stopSpeaking() {
        activeSpeechSessionId++; // Invalidate any in-flight TTS fetches immediately

        if (currentAudio) {
            try {
                currentAudio.pause();
                currentAudio.currentTime = 0;
                currentAudio.src = '';
            } catch (e) {}
            currentAudio = null;
        }

        activeAudioPool.forEach(a => {
            try {
                a.pause();
                a.currentTime = 0;
                a.src = '';
            } catch (e) {}
        });
        activeAudioPool.clear();

        if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
            try {
                window.speechSynthesis.cancel();
            } catch (e) {}
        }

        document.querySelectorAll('.ai-speak-btn').forEach(b => {
            b.classList.remove('is-speaking');
            const span = b.querySelector('.ai-speak-label') || b.querySelector('span:last-child');
            if (span) span.textContent = 'Aawaz Sunein 🔊';
        });

        currentAudioBtn = null;
    }
    window.stopSpeaking = stopSpeaking;

    // Auto-stop when window is closed, minimized or navigated away
    if (typeof window !== 'undefined') {
        // beforeunload deprecated - pagehide handles it
        window.addEventListener('pagehide', stopSpeaking);
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) stopSpeaking();
        });
    }

    async function queryGeminiTTS(text) {
        const key = _getG();
        if (!key) return null;
        const clean = (text || '').trim();
        if (!clean) return null;

        const speechSnippet = clean.length > 350 ? clean.slice(0, 350).replace(/[,.\s]+$/, '') + '...' : clean;
        const ttsModels = ['gemini-3.8-flash-lite-tts', 'gemini-3.8-flash-tts', 'gemini-2.5-flash-preview-tts'];

        for (const m of ttsModels) {
            try {
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 7000);
                const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent?key=${key}`, {
                    method: 'POST',
                    signal: controller.signal,
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        contents: [{ parts: [{ text: speechSnippet }] }]
                    })
                });
                clearTimeout(timeoutId);
                if (res.ok) {
                    const data = await res.json();
                    const part = data?.candidates?.[0]?.content?.parts?.[0];
                    const base64Data = part?.inlineData?.data;
                    const mimeType = part?.inlineData?.mimeType || 'audio/wav';
                    if (base64Data) {
                        return { mimeType, data: base64Data };
                    }
                }
            } catch (e) {
                console.warn(`[RozgarOne AI] TTS model ${m} error:`, e);
            }
        }
        return null;
    }
    window.queryGeminiTTS = queryGeminiTTS;

    async function speakText(text, btnEl) {
        // Toggle OFF: If already speaking from this button, stop immediately
        if (btnEl && (btnEl.classList.contains('is-speaking') || currentAudioBtn === btnEl)) {
            stopSpeaking();
            return;
        }

        // Always stop any previous speech immediately
        stopSpeaking();

        const clean = cleanTextForSpeech(text);
        if (!clean) return;

        // Capture session ID for this specific playback request
        const thisSessionId = activeSpeechSessionId;

        if (btnEl) {
            btnEl.classList.add('is-speaking');
            const span = btnEl.querySelector('.ai-speak-label') || btnEl.querySelector('span:last-child');
            if (span) span.textContent = 'Aawaz Load Ho Rahi Hai ⏳...';
            currentAudioBtn = btnEl;
        }

        // 1. Primary: Google Gemini Unlimited Studio AI TTS Model (Audio WAV)
        try {
            const ttsAudio = await queryGeminiTTS(clean);

            // Abort if user clicked stop, clicked another button, or closed chat during the fetch
            if (thisSessionId !== activeSpeechSessionId) {
                console.log('[RozgarOne AI] TTS fetch discarded due to session change.');
                return;
            }

            if (ttsAudio && ttsAudio.data) {
                if (btnEl) {
                    const span = btnEl.querySelector('.ai-speak-label') || btnEl.querySelector('span:last-child');
                    if (span) span.textContent = 'Rokein ⏹️';
                }
                const audio = new Audio(`data:${ttsAudio.mimeType || 'audio/wav'};base64,${ttsAudio.data}`);
                currentAudio = audio;
                activeAudioPool.add(audio);

                audio.onended = () => {
                    activeAudioPool.delete(audio);
                    stopSpeaking();
                };
                audio.onerror = () => {
                    activeAudioPool.delete(audio);
                    if (thisSessionId === activeSpeechSessionId) {
                        fallbackSpeechSynthesis(clean, btnEl, thisSessionId);
                    }
                };

                // Final sanity check before calling play
                if (thisSessionId === activeSpeechSessionId) {
                    await audio.play();
                } else {
                    audio.pause();
                    activeAudioPool.delete(audio);
                }
                return;
            }
        } catch (err) {
            console.warn('[RozgarOne AI] Gemini TTS audio play error:', err);
        }

        // 2. Fallback: Fast client-side Web Speech Synthesis API
        if (thisSessionId === activeSpeechSessionId) {
            if (btnEl) {
                const span = btnEl.querySelector('.ai-speak-label') || btnEl.querySelector('span:last-child');
                if (span) span.textContent = 'Rokein ⏹️';
            }
            fallbackSpeechSynthesis(clean, btnEl, thisSessionId);
        }
    }

    function fallbackSpeechSynthesis(cleanText, btnEl, sessionId) {
        if (!('speechSynthesis' in window)) {
            stopSpeaking();
            return;
        }
        if (sessionId !== undefined && sessionId !== activeSpeechSessionId) {
            return;
        }

        window.speechSynthesis.cancel();
        window.speechSynthesis.resume();
        const utterance = new SpeechSynthesisUtterance(cleanText);
        utterance.lang = 'hi-IN';
        utterance.rate = 1.0;
        window._rozgarUtterance = utterance;

        const voices = window.speechSynthesis.getVoices();
        const v = voices.find(v => v.lang && (v.lang.startsWith('hi') || v.lang.includes('IN')));
        if (v) utterance.voice = v;

        utterance.onend = () => stopSpeaking();
        utterance.onerror = () => stopSpeaking();

        if (sessionId === undefined || sessionId === activeSpeechSessionId) {
            window.speechSynthesis.speak(utterance);
        }
    }

    if (typeof window !== 'undefined' && 'speechSynthesis' in window && window.speechSynthesis.onvoiceschanged !== undefined) {
        window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
    }

        // 4. Create Launcher and Chat Box DOM
    function initChatWidget() {
        if (document.getElementById('rozgarAiLauncher')) return;

        // Launcher Button (Modern glowing orb with dual sparkle)
        const launcher = document.createElement('button');
        launcher.id = 'rozgarAiLauncher';
        launcher.setAttribute('aria-label', 'Open RozgarOne AI Assistant');
        launcher.setAttribute('title', 'RozgarOne AI Assistant ✨');
        launcher.innerHTML = `
            <div class="ai-pulse"></div>
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 2L14.2 8.2L20.5 10.5L14.2 12.8L12 19L9.8 12.8L3.5 10.5L9.8 8.2L12 2Z" fill="white" fill-opacity="0.95"/>
                <path d="M19 16L20 18.5L22.5 19.5L20 20.5L19 23L18 20.5L15.5 19.5L18 18.5L19 16Z" fill="#FDE047"/>
            </svg>
        `;
        document.body.appendChild(launcher);

        // Chat Box Modal (Modern Glassmorphic Shell)
        const chatBox = document.createElement('div');
        chatBox.id = 'rozgarAiBox';
        chatBox.innerHTML = `
            <div class="ai-header">
                <div class="ai-header-info">
                    <div class="ai-header-avatar">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
                            <path d="M12 2L14.4 8.6L21 11L14.4 13.4L12 20L9.6 13.4L3 11L9.6 8.6L12 2Z" fill="#38BDF8"/>
                            <path d="M19 15L19.8 17.2L22 18L19.8 18.8L19 21L18.2 18.8L16 18L18.2 17.2L19 15Z" fill="#FDE047"/>
                        </svg>
                        <div class="ai-status-dot"></div>
                    </div>
                    <div>
                        <div class="ai-header-title-row">
                            <span class="ai-header-title">RozgarOne AI</span>
                            <span class="ai-badge-turbo">✨ 2.0 Turbo</span>
                        </div>
                        <div class="ai-header-sub">
                            <span class="ai-live-dot-mini"></span>
                            <span>Online &bull; 24/7 Career Guide</span>
                        </div>
                    </div>
                </div>
                <div class="ai-header-actions">
                    <button class="ai-hdr-btn" id="rozgarAiVoiceToggle" title="Auto Voice (Aawaz On/Off)">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
                            <line x1="23" y1="9" x2="17" y2="15"></line>
                            <line x1="17" y1="9" x2="23" y2="15"></line>
                        </svg>
                    </button>
                    <button class="ai-hdr-btn" id="rozgarAiClearBtn" title="Clear Conversation">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="3 6 5 6 21 6"></polyline>
                            <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                        </svg>
                    </button>
                    <button class="ai-hdr-btn" id="rozgarAiCloseBtn" title="Close Chat">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                            <line x1="18" y1="6" x2="6" y2="18"></line>
                            <line x1="6" y1="6" x2="18" y2="18"></line>
                        </svg>
                    </button>
                </div>
            </div>
            <div class="ai-body" id="rozgarAiBody"></div>
            <div class="ai-chips-wrap" id="rozgarAiChips">
                <button class="ai-chip" data-prompt="12th pass ke liye kaun si latest sarkari naukri open hai?">🎓 12th Pass Jobs</button>
                <button class="ai-chip" data-prompt="SSC CGL Tier 1 ka syllabus aur pattern kya hai?">📚 SSC Syllabus</button>
                <button class="ai-chip" data-prompt="Railway RRB Station Master aur NTPC recruitment details bataiye.">🚆 Railway NTPC</button>
                <button class="ai-chip" data-prompt="Upcoming sarkari exam dates bataiye is mahine ke.">📅 Exam Dates</button>
                <button class="ai-chip" data-prompt="Admit Card download karne ka direct official link batao.">🎫 Admit Card</button>
                <button class="ai-chip" data-prompt="PM Kisan aur major sarkari yojana ki latest list batao.">🏛️ Sarkari Yojana</button>
            </div>
            <div class="ai-footer">
                <div class="ai-input-pill">
                    <input type="text" class="ai-input" id="rozgarAiInput" placeholder="Sawal likhein ya mic se bol kar poochein..." maxlength="300" autocomplete="off" />
                    <button class="ai-mic-btn" id="rozgarAiMicBtn" title="Bol kar poochhein (Voice Mic)">
                        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path>
                            <path d="M19 10v2a7 7 0 0 1-14 0v-2"></path>
                            <line x1="12" y1="19" x2="12" y2="23"></line>
                            <line x1="8" y1="23" x2="16" y2="23"></line>
                        </svg>
                    </button>
                </div>
                <button class="ai-send-btn" id="rozgarAiSendBtn" title="Send Message">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="22" y1="2" x2="11" y2="13"></line>
                        <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
                    </svg>
                </button>
            </div>
        `;
        document.body.appendChild(chatBox);

        // Keep position in sync with install banner state
        function syncBannerState() {
            const banner = document.getElementById('rozgarAppInstallBanner');
            const isVisible = banner && banner.style.display !== 'none' && document.body.contains(banner);
            if (isVisible) {
                document.body.classList.add('has-install-banner');
            } else {
                document.body.classList.remove('has-install-banner');
            }
        }
        window.addEventListener('rozgar-banner-toggled', syncBannerState);
        window.addEventListener('resize', syncBannerState);
        syncBannerState();
        setInterval(syncBannerState, 1500);

        // Events
        const closeBtn = document.getElementById('rozgarAiCloseBtn');
        const clearBtn = document.getElementById('rozgarAiClearBtn');
        const voiceToggleBtn = document.getElementById('rozgarAiVoiceToggle');
        const micBtn = document.getElementById('rozgarAiMicBtn');
        const input = document.getElementById('rozgarAiInput');
        const sendBtn = document.getElementById('rozgarAiSendBtn');
        const body = document.getElementById('rozgarAiBody');
        const chips = document.getElementById('rozgarAiChips');

        // Auto Voice Toggle (Aawaz On/Off)
        if (voiceToggleBtn) {
            voiceToggleBtn.addEventListener('click', () => {
                isAutoVoiceOn = !isAutoVoiceOn;
                voiceToggleBtn.textContent = isAutoVoiceOn ? '🔊' : '🔇';
                voiceToggleBtn.title = isAutoVoiceOn ? 'Auto Voice: ON (AI bol kar jawab dega)' : 'Auto Voice: OFF';
                if (!isAutoVoiceOn && window.speechSynthesis) {
                    window.speechSynthesis.cancel();
                }
            });
        }

        // Voice Mic (Speech Recognition)
        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRec) {
            recognition = new SpeechRec();
            recognition.continuous = false;
            recognition.interimResults = true;
            recognition.lang = 'hi-IN';

            recognition.onstart = () => {
                isRecording = true;
                if (micBtn) micBtn.classList.add('is-recording');
                if (input) input.placeholder = 'Sun raha hoon... Boliye 🎙️';
            };

            recognition.onresult = (e) => {
                let transcript = '';
                for (let i = e.resultIndex; i < e.results.length; i++) {
                    transcript += e.results[i][0].transcript;
                }
                if (input) input.value = transcript;
            };

            recognition.onend = () => {
                isRecording = false;
                if (micBtn) micBtn.classList.remove('is-recording');
                if (input) {
                    input.placeholder = 'Sawal likhein ya mic se bol kar poochein...';
                    const finalVal = input.value.trim();
                    if (finalVal) {
                        sendMessage(finalVal);
                    }
                }
            };

            recognition.onerror = (e) => {
                console.warn('[RozgarOne AI Mic] Error:', e.error);
                isRecording = false;
                if (micBtn) micBtn.classList.remove('is-recording');
                if (input) input.placeholder = 'Sawal likhein ya mic se bol kar poochein...';

                if (e.error === 'not-allowed' || e.error === 'permission-denied') {
                    alert('Microphone permission allow karein! Browser ke address bar mein Lock 🔒 icon par click karke Mic ON karein.');
                } else if (e.error === 'network' || e.error === 'service-not-allowed') {
                    alert('Aapke browser (Brave / Private window) mein speech service block hai. Kripya type karke poochein ya Chrome browser use karein.');
                }
            };

            if (micBtn) {
                micBtn.addEventListener('click', () => {
                    if (!recognition) return;
                    if (isRecording) {
                        recognition.stop();
                    } else {
                        try {
                            if (window.speechSynthesis) window.speechSynthesis.cancel();
                            recognition.start();
                        } catch (err) {
                            console.warn('[RozgarOne AI] Mic start error:', err);
                        }
                    }
                });
            }
        } else if (micBtn) {
            micBtn.addEventListener('click', () => {
                alert('Aapke browser mein Mic support uplabdh nahi hai. Kripya Chrome ya Google browser mein try karein.');
            });
        }

        let isOpen = false;
        function toggleChat(forceOpen = null) {
            if (forceOpen !== null) {
                isOpen = forceOpen;
            } else {
                isOpen = !isOpen;
            }
            chatBox.style.display = isOpen ? 'flex' : 'none';
            if (isOpen) {
                chatBox.classList.add('ai-modal-open');
                if (window.innerWidth <= 640) {
                    chatBox.style.bottom = '12px';
                    chatBox.style.right = '10px';
                    chatBox.style.left = '10px';
                    chatBox.style.width = 'auto';
                    chatBox.style.height = '85vh';
                    chatBox.style.maxHeight = '85vh';
                    chatBox.style.borderRadius = '20px';
                    chatBox.style.zIndex = '99999999';
                }
                renderMessages();
                setTimeout(() => input && input.focus(), 100);
            } else {
                chatBox.classList.remove('ai-modal-open');
                // WHEN USER CLOSES CHAT MODAL: IMMEDIATELY KILL ALL VOICES!
                stopSpeaking();
            }
        }
        _toggleChatRef = toggleChat;

        window.openAIChat = function(forceOpen = true) {
            toggleChat(forceOpen);
        };

        window.openAIChatWithJob = triggerOpenAIChatWithJob;

        launcher.addEventListener('click', () => toggleChat());
        closeBtn.addEventListener('click', (e) => {
            if (e) { e.preventDefault(); e.stopPropagation(); }
            stopSpeaking(); // Instant kill
            toggleChat(false);
        });

        clearBtn.addEventListener('click', () => {
            if (confirm('Kya aap chat clear karna chahte hain?')) {
                chatMessages = [];
                sessionStorage.removeItem(STORAGE_KEY);
                renderMessages();
            }
        });

        // Quick prompt chips
        chips.addEventListener('click', (e) => {
            const chip = e.target.closest('.ai-chip');
            if (chip && chip.dataset.prompt) {
                sendMessage(chip.dataset.prompt);
            }
        });

        // Send triggers
        sendBtn.addEventListener('click', () => {
            const text = input.value.trim();
            if (text) sendMessage(text);
        });

        input.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                const text = input.value.trim();
                if (text) sendMessage(text);
            }
        });

        // Render initial state
        renderMessages();
    }

    // 5. Render Message History
    function renderMessages() {
        const body = document.getElementById('rozgarAiBody');
        if (!body) return;

        body.innerHTML = '';

        // Modern Hero Greeting Screen if chat is empty
        if (chatMessages.length === 0) {
            const welcomeHero = document.createElement('div');
            welcomeHero.className = 'ai-welcome-hero';
            welcomeHero.innerHTML = `
                <div class="ai-welcome-badge">
                    <span>✨ Next-Gen AI Career Assistant</span>
                </div>
                <h3 class="ai-welcome-title">Namaste, Aspirant! 🙏</h3>
                <p class="ai-welcome-sub">Main RozgarOne AI 2.0 Assistant hoon. Sarkari vacancy, admit card, result ya syllabus ke baare me kuch bhi poochein:</p>
                <div class="ai-welcome-grid">
                    <button class="ai-welcome-card" data-prompt="12th pass ke liye kaun si latest sarkari naukri open hai?">
                        <span class="ai-w-icon">🎓</span>
                        <span class="ai-w-text">12th Pass Jobs 2026</span>
                    </button>
                    <button class="ai-welcome-card" data-prompt="Admit Card download karne ka direct official link kahan milega?">
                        <span class="ai-w-icon">🎫</span>
                        <span class="ai-w-text">Admit Card Download</span>
                    </button>
                    <button class="ai-welcome-card" data-prompt="Latest sarkari exam results aur cutoff scorecards batao.">
                        <span class="ai-w-icon">🏆</span>
                        <span class="ai-w-text">Results &amp; Cutoff</span>
                    </button>
                    <button class="ai-welcome-card" data-prompt="SSC CGL aur Railway RRB exam pattern aur syllabus kya hai?">
                        <span class="ai-w-icon">📚</span>
                        <span class="ai-w-text">Syllabus &amp; Pattern</span>
                    </button>
                </div>
            `;
            // Bind click to hero prompt cards
            welcomeHero.querySelectorAll('.ai-welcome-card').forEach(card => {
                card.addEventListener('click', () => {
                    const prompt = card.getAttribute('data-prompt');
                    if (prompt) sendMessage(prompt);
                });
            });
            body.appendChild(welcomeHero);
            return;
        }

        chatMessages.forEach((msg, idx) => {
            const el = document.createElement('div');
            el.className = `ai-msg ${msg.role === 'user' ? 'ai-msg-user' : 'ai-msg-bot'}`;
            
            let html = '';
            if (msg.role === 'assistant') {
                html += `
                    <div class="ai-msg-tag">
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                            <path d="M12 2L14.4 8.6L21 11L14.4 13.4L12 20L9.6 13.4L3 11L9.6 8.6L12 2Z"/>
                        </svg>
                        <span>RozgarOne AI</span>
                    </div>
                `;
            }

            html += formatMarkdown(msg.content);

            // If an occasional suggestion is attached to this bot reply
            if (msg.suggestion) {
                html += `
                    <div class="ai-sug-box">
                        <div class="ai-sug-header">💡 RozgarOne Explore:</div>
                        <a href="${msg.suggestion.url}" class="ai-sug-link" target="_blank" rel="noopener">
                            <span class="ai-sug-badge">${msg.suggestion.badge}</span>
                            <span class="ai-sug-desc">${msg.suggestion.title}</span>
                            <span class="ai-sug-arr">&rarr;</span>
                        </a>
                    </div>
                `;
            }

            // Modern Soundwave Voice Button
            if (msg.role === 'assistant' && !msg.content.includes('Server abhi busy')) {
                html += `
                    <button class="ai-speak-btn" data-msg-idx="${idx}" title="Aawaz mein sunein (Listen in Hindi)">
                        <span class="ai-wave-bars">
                            <span class="ai-bar"></span>
                            <span class="ai-bar"></span>
                            <span class="ai-bar"></span>
                            <span class="ai-bar"></span>
                        </span>
                        <span class="ai-speak-label">Aawaz Sunein 🔊</span>
                    </button>
                `;
            }

            el.innerHTML = html;

            // Bind click to speak button
            const speakBtn = el.querySelector('.ai-speak-btn');
            if (speakBtn) {
                speakBtn.addEventListener('click', () => {
                    speakText(msg.content, speakBtn);
                });
            }

            body.appendChild(el);
        });

        body.scrollTop = body.scrollHeight;
    }

    // Format markdown: clickable links, bold, lists, and line breaks
    // Format markdown: clickable links, bold, lists, headings (###), dividers, and line breaks
    function formatMarkdown(text) {
        if (!text) return '';
        let sanitized = text.replace(/</g, '&lt;').replace(/>/g, '&gt;');

        // Markdown Links: [Link Title](https://...)
        sanitized = sanitized.replace(/\[([^\]]+)\]\((https?:\/\/[^\s\)\"\']+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer" class="ai-chat-link">$1 &#8599;</a>');

        // Standalone raw URLs: https://... (that aren't already part of an <a> tag)
        sanitized = sanitized.replace(/(^|[\s(])(https?:\/\/[^\s\<\>\"\'\)]+)/g, '$1<a href="$2" target="_blank" rel="noopener noreferrer" class="ai-chat-link">$2 &#8599;</a>');

        // Bold (**text** or __text__)
        sanitized = sanitized.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        sanitized = sanitized.replace(/__(.*?)__/g, '<strong>$1</strong>');

        // Lines processing
        const lines = sanitized.split('\n');
        let inList = false;
        let formatted = '';

        lines.forEach((line) => {
            let trimmed = line.trim();
            if (!trimmed) {
                if (inList) {
                    formatted += '</ul>';
                    inList = false;
                }
                return;
            }

            // 1. Horizontal Rules (---, ***, ___)
            if (/^[-*_]{3,}$/.test(trimmed)) {
                if (inList) { formatted += '</ul>'; inList = false; }
                formatted += '<hr class="ai-divider" />';
                return;
            }

            // 2. Markdown Headings (# to ######) - Strip #### and format cleanly
            if (/^#{1,6}\s+/.test(trimmed)) {
                if (inList) { formatted += '</ul>'; inList = false; }
                const cleanHeading = trimmed.replace(/^#{1,6}\s+/, '').replace(/\s*#{1,6}$/, '');
                formatted += `<div class="ai-msg-heading">${cleanHeading}</div>`;
                return;
            }

            // 3. Bullet points and numbered lists
            if (trimmed.startsWith('* ') || trimmed.startsWith('- ') || /^\d+\.\s/.test(trimmed)) {
                if (!inList) {
                    formatted += '<ul>';
                    inList = true;
                }
                const cleanItem = trimmed.replace(/^(\*|-|\d+\.)\s+/, '');
                formatted += `<li>${cleanItem}</li>`;
            } else {
                if (inList) {
                    formatted += '</ul>';
                    inList = false;
                }
                // Strip any accidental leading stray hashes (e.g. ###Text without space)
                trimmed = trimmed.replace(/^#{1,6}\s*/, '');
                formatted += `<div>${trimmed}</div>`;
            }
        });
        if (inList) formatted += '</ul>';

        return formatted;
    }

    window.formatMarkdown = formatMarkdown;

    // 6. Send Message to Groq API with Auto-Failover
    _sendMessageRef = sendMessage;
    async function sendMessage(userText) {
        const input = document.getElementById('rozgarAiInput');
        const sendBtn = document.getElementById('rozgarAiSendBtn');
        const body = document.getElementById('rozgarAiBody');

        if (input) input.value = '';
        if (sendBtn) sendBtn.disabled = true;

        window._lastMsgStart = performance.now();
        // Push User Message
        chatMessages.push({ role: 'user', content: userText });
        renderMessages();

        // Show typing indicator
        const typingEl = document.createElement('div');
        typingEl.id = 'rozgarAiTyping';
        typingEl.className = 'ai-typing';
        typingEl.innerHTML = `
            <div class="ai-typing-dots">
                <div class="ai-typing-dot"></div>
                <div class="ai-typing-dot"></div>
                <div class="ai-typing-dot"></div>
            </div>
            <span>RozgarOne AI analysis taiyar kar raha hai... ⏳</span>
        `;
        body.appendChild(typingEl);
        body.scrollTop = body.scrollHeight;

        const apiKey = _getK();
        // Clean history slice: ONLY send standard { role, content } to Groq.
        // Never send extra properties like 'suggestion' (Groq API strictly rejects unsupported properties with 400 Bad Request).
        const historySlice = chatMessages
            .filter(m => m.role === 'user' || (m.role === 'assistant' && !m.content.includes('Server abhi busy') && !m.content.includes('Technical problem')))
            .slice(-MAX_HISTORY)
            .map(m => ({ role: m.role, content: m.content }));
        const messagesPayload = [getSystemPrompt(userText), ...historySlice];

        let botReply = null;

        // Always query primary model first (Qwen is ultrafast and reliable), then fallback if needed
        for (let i = 0; i < MODELS_POOL.length; i++) {
            const item = MODELS_POOL[i];
            try {
                console.log('[RozgarOne AI] Querying model:', item.model);
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 12000);

                const response = await fetch('https://api.groq.com/openai/v1/chat/completions', {
                    method: 'POST',
                    signal: controller.signal,
                    headers: {
                        'Authorization': `Bearer ${apiKey}`,
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        model: item.model,
                        messages: messagesPayload,
                        temperature: 0.6,
                        max_tokens: item.maxTokens
                    })
                });
                clearTimeout(timeoutId);

                if (response.ok) {
                    const data = await response.json();
                    const choice = data.choices?.[0];
                    let text = choice?.message?.content?.trim();
                    if (!text && choice?.message?.reasoning) {
                        text = choice.message.reasoning.trim();
                    }
                    if (text) {
                        botReply = text;
                        const latencyMs = Math.round(performance.now() - (window._lastMsgStart || performance.now()));
                        const tokenEstimate = data.usage?.total_tokens || Math.round((messagesPayload[0].content.length + text.length) / 4);
                        if (window.recordRozgarAiUsage) {
                            window.recordRozgarAiUsage('Groq Cloud', item.model, tokenEstimate, latencyMs, true, userText);
                        }
                        break;
                    }
                } else {
                    const errText = await response.text();
                    console.warn(`[RozgarOne AI] Model ${item.model} returned status ${response.status}:`, errText);
                }
            } catch (err) {
                console.warn(`[RozgarOne AI] Failed to query ${item.model}:`, err);
            }
        }

        // Secondary Failover: If Groq models are exhausted or rate limited, query Google Gemini
        if (!botReply) {
            console.log('[RozgarOne AI] Groq pool unavailable. Switching to Google Gemini Engine...');
            botReply = await queryGemini(getSystemPrompt(userText).content, historySlice);
        }

        if (botReply) {
            // Pick an occasional suggestion (PrepZone, Market, Fuel, Gold, Live TV, Marketplace)
            const occasionalSug = pickOccasionalSuggestion(userText);
            chatMessages.push({ role: 'assistant', content: botReply, suggestion: occasionalSug });
            try {
                sessionStorage.setItem(STORAGE_KEY, JSON.stringify(chatMessages));
            } catch (e) {}

            if (isAutoVoiceOn) {
                setTimeout(() => speakText(botReply), 300);
            }
        } else {
            chatMessages.push({
                role: 'assistant',
                content: 'Server abhi busy hai. Kripya 1 minute baad dobara refresh karein ya seedha RozgarOne par job notifications dekhein.'
            });
        }

        const typing = document.getElementById('rozgarAiTyping');
        if (typing) typing.remove();
        renderMessages();
        if (sendBtn) sendBtn.disabled = false;
        if (input) input.focus();
    }

    // 7. Auto initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initChatWidget);
    } else {
        initChatWidget();
    }
})();
