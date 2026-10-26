/**
 * RozgarOne Official AI Assistant Widget
 * Powered by Groq Ultra-Fast AI Engine with Multi-Model Auto-Fallback
 * Features smart occasional feature recommendations (PrepZone, Market, Fuel, Gold, Live TV)
 */

(function () {

    // Preload entire RozgarOne Ecosystem Data (Schemes, State Jobs, Market, Answer Keys)
    function preloadAllRozgarOneData() {
        const toLoad = [
            { key: 'ROZGAR_SCHEMES_DATA', src: '/schemes_data.js' },
            { key: 'ROZGAR_STATE_JOBS', src: '/state_jobs_data.js' },
            { key: 'ROZGAR_MARKET', src: '/market_data.js' },
            { key: 'ROZGAR_ANSWER_KEYS', src: '/answer_keys_data.js' }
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
        { model: 'qwen/qwen3.8-27b', maxTokens: 450 },     // 1. Primary: Lightning-fast (0.6s), 100% reliable Hindi & English
        { model: 'openai/gpt-oss-120b', maxTokens: 800 },  // 2. High Intelligence 120B fallback
        { model: 'openai/gpt-oss-20b', maxTokens: 800 }    // 3. 20B fallback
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
                const isExp = j.is_expired === true || (j.deadline && j.deadline < '2026-10-26') || (j.status && (j.status.toLowerCase().includes('close') || j.status.toLowerCase().includes('expired')));

                let statusText = 'Application Window Open';
                if (isRes) {
                    statusText = 'Result Declared';
                } else if (isAdm) {
                    statusText = 'Admit Card Released';
                } else if (isAns) {
                    statusText = 'Answer Key Released';
                } else if (isExp) {
                    statusText = 'Application Window Closed / Expired (Deadline Over)';
                }

                results.push({
                    type: isAdm ? 'ADMIT CARD' : isRes ? 'RESULT' : isAns ? 'ANSWER KEY' : 'RECRUITMENT',
                    title: j.short_title || j.title,
                    url: `https://rozgarone.online/posts/${id}.html`,
                    info: `Status: ${statusText} | Last Date/Deadline: ${j.deadline_display || j.date || 'Check Notification'} | Posts: ${j.total_vacancies || j.vac || 'Check Notice'}`,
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

        // Detect if candidate is currently viewing a specific job post or page
        let currentPageContext = '';
        try {
            const path = (window.location && window.location.pathname) || '';
            const docTitle = document.title || '';
            const matchSlug = path.match(/\/posts\/([^\/.]+)/);
            if (matchSlug && matchSlug[1]) {
                const curSlug = matchSlug[1];
                const allJobs = [
                    ...(Array.isArray(window.BHARAT_HOME_JOBS) ? window.BHARAT_HOME_JOBS : []),
                    ...(Array.isArray(window.BHARAT_JOBS) ? window.BHARAT_JOBS : [])
                ];
                const curJob = allJobs.find(j => (j.slug === curSlug || j.id === curSlug));
                const pageHasExpiredWarning = !!document.querySelector('.bg-amber-50, [class*="amber-50"], .text-amber-900');
                currentPageContext = `\n--- CURRENT POST CANDIDATE IS VIEWING ON SCREEN ---\n- Page Title: "${docTitle}" (Slug: ${curSlug})\n`;
                if (curJob) {
                    const isClosed = curJob.is_expired || (curJob.deadline && curJob.deadline < '2026-10-26') || pageHasExpiredWarning;
                    currentPageContext += `- Current Status: ${isClosed ? 'Application Window Closed / Expired (Deadline Over)' : curJob.status || 'Active'}\n`;
                    currentPageContext += `- Application Deadline: ${curJob.deadline_display || curJob.date || 'Check Official Notice'}\n`;
                    currentPageContext += `- Official URL: https://rozgarone.online/posts/${curSlug}.html\n`;
                } else if (pageHasExpiredWarning) {
                    currentPageContext += `- Current Status: Application Window Closed / Expired (Deadline Over)\n`;
                    currentPageContext += `- Official URL: https://rozgarone.online/posts/${curSlug}.html\n`;
                }
                currentPageContext += `---------------------------------------------------\n`;
            }
        } catch (e) {}

        // Core Top Highlights
        const admitOrder = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.admit_cards) || ['mpesb-sub-inspector-subedar-sep26', 'bank-of-baroda-so-august26', 'rrb-alp-cen-01-2026', 'uppsc-various-june23'];
        const topAdmitsStr = admitOrder.slice(0, 5).map(s => `- MPESB / BOB / RRB Live Admit Card (https://rozgarone.online/posts/${s}.html)`).join('\n');

        return {
            role: 'system',
            content: `Aap RozgarOne (rozgarone.online) ke official ALL-IN-ONE AI Career Guide & Portal Assistant hain.
CURRENT DATE: Aaj ki tareekh hai "26 October 2026".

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
1. APPLICATION WINDOW OPEN YA CLOSED CHECK:
   - Aaj ki date 26 October 2026 hai.
   - Agar student kisi bharti ya form ke baare mein pooche ki "window open hai ya close", "kya form bhara ja sakta hai", "kya date nikal gayi", etc.:
   - Check Last Date and Correction Date. Agar deadline beet chuki hai (jaise August 2026, September 2026, ya 08 October 2026 beet chuki hai):
     -> SAAF AUR SACH BATAO: "Application window CLOSED ho chuki hai (Last date over ho chuki hai)."
     -> KABHI BHI expired bharti ko "Application Open" ya "Window Open" mat batana!
     -> Example IBPS RRB 15th Recruitment (Gramin Bank): Iski apply online last date 27 September 2026 thi aur Correction window 07-08 October 2026 ko close ho chuki thi. Aaj 26 October 2026 ko iska online application window CLOSED hai! Ab candidates sirf upcoming exam (Nov-Dec 2026) aur admit card ka wait karein.
   - Agar candidate screen par kisi expired post ko dekh raha hai (niche CURRENT POST dekhein), to turant batao ki iska application window CLOSED hai.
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
                maxOutputTokens: 450
            }
        };

        const startTime = performance.now();
        const geminiModels = ['gemini-3-flash-preview', 'gemini-3.1-flash-lite', 'gemini-3.5-flash-lite', 'gemini-3.8-flash', 'gemini-3.6-flash'];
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
        /* RozgarOne AI Widget Styles */
        #rozgarAiLauncher {
            position: fixed;
            bottom: 24px;
            right: 24px;
            z-index: 99999;
            width: 54px;
            height: 54px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #1e40af, #2563eb, #3b82f6);
            color: #ffffff;
            border: 2px solid rgba(255, 255, 255, 0.4);
            box-shadow: 0 10px 25px -5px rgba(37, 99, 235, 0.55), 0 8px 10px -6px rgba(37, 99, 235, 0.35);
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            outline: none;
            padding: 0;
        }
        #rozgarAiLauncher:hover {
            transform: translateY(-2px) scale(1.08);
            box-shadow: 0 16px 32px -5px rgba(37, 99, 235, 0.65);
        }
        #rozgarAiLauncher .ai-pulse {
            position: absolute;
            top: 1px;
            right: 1px;
            width: 12px;
            height: 12px;
            background: #22c55e;
            border: 2px solid #ffffff;
            border-radius: 50%;
            animation: aiPulseAnim 2s infinite;
        }
        @keyframes aiPulseAnim {
            0% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7); }
            70% { box-shadow: 0 0 0 8px rgba(34, 197, 94, 0); }
            100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0); }
        }

        /* Mobile specific adjustments: Float above install banner if banner exists */
        @media (max-width: 640px) {
            #rozgarAiLauncher {
                bottom: 24px;
                right: 16px;
                width: 48px;
                height: 48px;
            }
            body.has-install-banner #rozgarAiLauncher {
                bottom: 165px !important;
            }
            body.has-install-banner #rozgarAiBox {
                bottom: 155px !important;
                height: 460px !important;
            }
        }

        /* Chat Modal Container */
        #rozgarAiBox {
            position: fixed;
            bottom: 85px;
            right: 24px;
            width: 380px;
            max-width: calc(100vw - 32px);
            height: 540px;
            max-height: calc(100vh - 120px);
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 25px 50px -12px rgba(15, 23, 42, 0.35), 0 0 0 1px rgba(0, 0, 0, 0.08);
            z-index: 999999;
            display: none;
            flex-direction: column;
            overflow: hidden;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .dark #rozgarAiBox {
            background: #0f172a;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7), 0 0 0 1px rgba(255, 255, 255, 0.1);
            color: #f1f5f9;
        }
        @media (max-width: 640px) {
            #rozgarAiBox {
                right: 12px;
                left: 12px;
                width: auto;
                bottom: 80px;
                height: 520px;
                max-height: calc(100vh - 100px);
            }
        }

        /* Header */
        .ai-header {
            background: linear-gradient(135deg, #1e3a8a, #2563eb);
            color: white;
            padding: 14px 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-top-left-radius: 20px;
            border-top-right-radius: 20px;
        }
        .ai-header-info {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .ai-header-avatar {
            width: 36px;
            height: 36px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.2);
            display: flex;
            align-items: center;
            justify-content: center;
            border: 1.5px solid rgba(255, 255, 255, 0.4);
            position: relative;
        }
        .ai-status-dot {
            position: absolute;
            bottom: 0;
            right: 0;
            width: 10px;
            height: 10px;
            background: #22c55e;
            border-radius: 50%;
            border: 2px solid #1e3a8a;
        }
        .ai-header-title {
            font-size: 15px;
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.01em;
        }
        .ai-header-sub {
            font-size: 11px;
            opacity: 0.85;
            font-weight: 500;
        }
        .ai-header-actions {
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .ai-hdr-btn {
            background: rgba(255, 255, 255, 0.15);
            border: none;
            color: white;
            width: 28px;
            height: 28px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            font-size: 13px;
            transition: background 0.15s;
        }
        .ai-hdr-btn:hover {
            background: rgba(255, 255, 255, 0.3);
        }

        /* Messages Area */
        .ai-body {
            flex: 1;
            overflow-y: auto;
            padding: 14px 14px 8px 14px;
            display: flex;
            flex-direction: column;
            gap: 12px;
            scroll-behavior: smooth;
        }
        .ai-msg {
            display: flex;
            flex-direction: column;
            max-width: 86%;
            font-size: 13.5px;
            line-height: 1.5;
            word-wrap: break-word;
        }
        .ai-msg-user {
            align-self: flex-end;
            background: #2563eb;
            color: #ffffff;
            padding: 10px 14px;
            border-radius: 16px 16px 4px 16px;
            box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
        }
        .ai-msg-bot {
            align-self: flex-start;
            background: #f1f5f9;
            color: #1e293b;
            padding: 12px 14px;
            border-radius: 16px 16px 16px 4px;
            border: 1px solid #e2e8f0;
        }
        .dark .ai-msg-bot {
            background: #1e293b;
            color: #f1f5f9;
            border-color: #334155;
        }
        .ai-msg-bot strong {
            color: #1d4ed8;
        }
        .dark .ai-msg-bot strong {
            color: #60a5fa;
        }
        .ai-msg-bot ul {
            margin: 6px 0 2px 18px;
            padding: 0;
        }
        .ai-msg-bot li {
            margin-bottom: 4px;
        }
        .ai-msg a, .ai-chat-link {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            color: #1d4ed8;
            background: #dbeafe;
            padding: 3px 8px;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 700;
            font-size: 12px;
            margin: 4px 0;
            transition: all 0.15s ease-in-out;
            border: 1px solid #bfdbfe;
            word-break: break-all;
        }
        .ai-msg a:hover, .ai-chat-link:hover {
            background: #2563eb;
            color: #ffffff;
            border-color: #1d4ed8;
            text-decoration: none;
            transform: translateY(-1px);
            box-shadow: 0 2px 4px rgba(37, 99, 235, 0.2);
        }
        .dark .ai-msg a, .dark .ai-chat-link {
            color: #93c5fd;
            background: #1e3a8a;
            border-color: #2563eb;
        }
        .dark .ai-msg a:hover, .dark .ai-chat-link:hover {
            background: #3b82f6;
            color: #ffffff;
        }

        /* Occasional Feature Recommendation Box */
        .ai-sug-box {
            margin-top: 10px;
            padding: 8px 10px;
            background: rgba(37, 99, 235, 0.08);
            border: 1px dashed rgba(37, 99, 235, 0.35);
            border-radius: 12px;
            font-size: 12px;
        }
        .dark .ai-sug-box {
            background: rgba(30, 58, 138, 0.25);
            border-color: rgba(96, 165, 250, 0.35);
        }
        .ai-sug-header {
            font-size: 10.5px;
            font-weight: 700;
            color: #1e40af;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            margin-bottom: 5px;
        }
        .dark .ai-sug-header {
            color: #93c5fd;
        }
        .ai-sug-link {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            padding: 7px 10px;
            background: #ffffff;
            border: 1px solid #bfdbfe;
            border-radius: 8px;
            text-decoration: none;
            color: #1e293b;
            transition: all 0.15s ease;
            font-size: 12px;
            font-weight: 600;
        }
        .ai-sug-link:hover {
            background: #2563eb;
            color: #ffffff;
            border-color: #2563eb;
            transform: translateX(2px);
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
        .ai-sug-arr {
            font-weight: bold;
            color: #3b82f6;
        }
        .ai-sug-link:hover .ai-sug-arr {
            color: #ffffff;
        }

        /* Quick Suggestion Chips */
        .ai-chips-wrap {
            padding: 6px 12px 8px 12px;
            display: flex;
            gap: 6px;
            overflow-x: auto;
            scrollbar-width: none;
            -webkit-overflow-scrolling: touch;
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
            font-weight: 600;
            padding: 5px 11px;
            border-radius: 9999px;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .ai-chip:hover {
            background: #2563eb;
            color: #ffffff;
            border-color: #2563eb;
        }
        .dark .ai-chip {
            background: #1e293b;
            color: #93c5fd;
            border-color: #3b82f6;
        }
        .dark .ai-chip:hover {
            background: #2563eb;
            color: #ffffff;
        }

        /* Typing Indicator */
        .ai-typing {
            display: flex;
            align-items: center;
            gap: 4px;
            padding: 10px 14px;
            background: #f1f5f9;
            border-radius: 16px 16px 16px 4px;
            align-self: flex-start;
            border: 1px solid #e2e8f0;
        }
        .dark .ai-typing {
            background: #1e293b;
            border-color: #334155;
        }
        .ai-typing-dot {
            width: 7px;
            height: 7px;
            background: #3b82f6;
            border-radius: 50%;
            animation: aiTypingBounce 1.4s infinite ease-in-out both;
        }
        .ai-typing-dot:nth-child(1) { animation-delay: -0.32s; }
        .ai-typing-dot:nth-child(2) { animation-delay: -0.16s; }
        @keyframes aiTypingBounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }

        /* Input Footer */
        .ai-footer {
            padding: 10px 12px;
            border-top: 1px solid #e2e8f0;
            display: flex;
            align-items: center;
            gap: 8px;
            background: #ffffff;
            border-bottom-left-radius: 20px;
            border-bottom-right-radius: 20px;
        }
        .dark .ai-footer {
            background: #0f172a;
            border-color: #334155;
        }
        .ai-input {
            flex: 1;
            padding: 10px 14px;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            font-size: 13.5px;
            outline: none;
            background: #f8fafc;
            color: #0f172a;
            transition: border-color 0.15s;
        }
        .dark .ai-input {
            background: #1e293b;
            border-color: #475569;
            color: #f8fafc;
        }
        .ai-input:focus {
            border-color: #2563eb;
            background: #ffffff;
        }
        .dark .ai-input:focus {
            background: #0f172a;
            border-color: #3b82f6;
        }
        .ai-send-btn {
            background: #2563eb;
            color: white;
            border: none;
            width: 40px;
            height: 40px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: background 0.15s;
            flex-shrink: 0;
        }
        .ai-send-btn:hover {
            background: #1d4ed8;
        }
        .ai-send-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        /* Voice Mic Button */
        .ai-mic-btn {
            background: #f1f5f9;
            color: #475569;
            border: 1px solid #cbd5e1;
            width: 40px;
            height: 40px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.2s ease;
            flex-shrink: 0;
        }
        .ai-mic-btn:hover {
            background: #e2e8f0;
            color: #1e293b;
        }
        .ai-mic-btn.is-recording {
            background: #ef4444 !important;
            color: #ffffff !important;
            border-color: #dc2626 !important;
            animation: aiMicPulse 1s infinite alternate;
        }
        @keyframes aiMicPulse {
            from { transform: scale(1); box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.6); }
            to { transform: scale(1.08); box-shadow: 0 0 0 8px rgba(239, 68, 68, 0); }
        }
        .dark .ai-mic-btn {
            background: #1e293b;
            border-color: #334155;
            color: #94a3b8;
        }
        .dark .ai-mic-btn:hover {
            background: #334155;
            color: #f8fafc;
        }

        /* Message Audio Speak Button */
        .ai-speak-btn {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            margin-top: 8px;
            padding: 4px 10px;
            border-radius: 9999px;
            background: #eff6ff;
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
            font-size: 11.5px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .ai-speak-btn:hover {
            background: #dbeafe;
            color: #1e40af;
        }
        .ai-speak-btn.is-speaking {
            background: #ef4444 !important;
            border-color: #dc2626 !important;
            color: #ffffff !important;
            animation: aiMicPulse 1.2s infinite alternate;
        }
        .dark .ai-speak-btn {
            background: #1e293b;
            border-color: #3b82f6;
            color: #93c5fd;
        }
        .dark .ai-speak-btn:hover {
            background: #2563eb;
            color: #ffffff;
        }
    `;
    document.head.appendChild(styleEl);

    // Voice Assistant Engine (High-Fidelity Google Indian Hindi Audio + Web Speech API)
    let isAutoVoiceOn = false;
    let recognition = null;
    let isRecording = false;
    let currentAudio = null;
    let currentAudioBtn = null;
    let ttsQueue = [];
    let ttsQueueIdx = 0;

    function cleanTextForSpeech(text) {
        if (!text) return '';
        return text
            .replace(/[*#_~`>]/g, '')
            .replace(/https?:\/\/\S+/g, '')
            .replace(/\n+/g, '. ')
            .trim();
    }

    function stopSpeaking() {
        if (currentAudio) {
            currentAudio.pause();
            currentAudio.currentTime = 0;
            currentAudio = null;
        }
        if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
            window.speechSynthesis.cancel();
        }
        document.querySelectorAll('.ai-speak-btn').forEach(b => {
            b.classList.remove('is-speaking');
            const span = b.querySelector('span');
            if (span) span.textContent = 'Aawaz Sunein 🔊';
        });
        currentAudioBtn = null;
    }

    function chunkTextForTTS(text, maxLen = 130) {
        if (!text) return [];
        const rawParts = text.split(/[\n•\-*|]+/).map(p => p.trim()).filter(Boolean);
        const chunks = [];
        for (const part of rawParts) {
            if (part.length <= maxLen) {
                chunks.push(part);
            } else {
                const subParts = part.split(/[,.?!]+/).map(s => s.trim()).filter(Boolean);
                for (const sub of subParts) {
                    if (sub.length <= maxLen) {
                        chunks.push(sub);
                    } else {
                        const words = sub.split(/\s+/);
                        let acc = '';
                        for (const w of words) {
                            if ((acc + ' ' + w).length <= maxLen) {
                                acc = (acc + ' ' + w).trim();
                            } else {
                                if (acc) chunks.push(acc);
                                acc = w;
                            }
                        }
                        if (acc) chunks.push(acc);
                    }
                }
            }
        }
        return chunks;
    }

        async function queryGeminiTTS(text) {
        const key = _getG();
        if (!key) return null;
        const clean = (text || '').trim();
        if (!clean) return null;

        // Keep concise natural speech summary (first 350 chars) for lightning-fast voice response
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
        if (btnEl && btnEl.classList.contains('is-speaking')) {
            stopSpeaking();
            return;
        }

        stopSpeaking();

        const clean = cleanTextForSpeech(text);
        if (!clean) return;

        if (btnEl) {
            btnEl.classList.add('is-speaking');
            const span = btnEl.querySelector('span');
            if (span) span.textContent = 'Aawaz Load Ho Rahi Hai ⏳...';
            currentAudioBtn = btnEl;
        }

        // 1. Primary: Google Gemini Unlimited Studio AI TTS Model (Audio WAV)
        try {
            const ttsAudio = await queryGeminiTTS(clean);
            if (ttsAudio && ttsAudio.data) {
                if (btnEl) {
                    const span = btnEl.querySelector('span');
                    if (span) span.textContent = 'Rokein ⏹️';
                }
                const audio = new Audio(`data:${ttsAudio.mimeType || 'audio/wav'};base64,${ttsAudio.data}`);
                currentAudio = audio;
                audio.onended = () => stopSpeaking();
                audio.onerror = () => fallbackSpeechSynthesis(clean, btnEl);
                await audio.play();
                return;
            }
        } catch (err) {
            console.warn('[RozgarOne AI] Gemini TTS audio play error:', err);
        }

        // 2. Fallback: Fast client-side Web Speech Synthesis API
        if (btnEl) {
            const span = btnEl.querySelector('span');
            if (span) span.textContent = 'Rokein ⏹️';
        }
        fallbackSpeechSynthesis(clean, btnEl);
    }

    function fallbackSpeechSynthesis(cleanText, btnEl) {
        if (!('speechSynthesis' in window)) {
            stopSpeaking();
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
        window.speechSynthesis.speak(utterance);
    }

    if (typeof window !== 'undefined' && 'speechSynthesis' in window && window.speechSynthesis.onvoiceschanged !== undefined) {
        window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
    }

    // 4. Create Launcher and Chat Box DOM
    function initChatWidget() {
        if (document.getElementById('rozgarAiLauncher')) return;

        // Launcher Button (Clean, compact, perfect round circle)
        const launcher = document.createElement('button');
        launcher.id = 'rozgarAiLauncher';
        launcher.setAttribute('aria-label', 'Open RozgarOne AI Assistant');
        launcher.setAttribute('title', 'RozgarOne AI Saathi');
        launcher.innerHTML = `
            <div class="ai-pulse"></div>
            <svg width="25" height="25" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M20 12C20 7.58172 16.4183 4 12 4C7.58172 4 4 7.58172 4 12C4 13.8487 4.62881 15.551 5.68886 16.9077L4.5 20.5L8.31885 19.4676C9.44498 19.8118 10.6936 20 12 20C16.4183 20 20 16.4183 20 12Z" fill="white" fill-opacity="0.18" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M12 7.5L13.2 10.3L16 11.5L13.2 12.7L12 15.5L10.8 12.7L8 11.5L10.8 10.3L12 7.5Z" fill="#FDE047" stroke="#FEF08A" stroke-width="0.8" stroke-linejoin="round"/>
            </svg>
        `;
        document.body.appendChild(launcher);

        // Chat Box Modal
        const chatBox = document.createElement('div');
        chatBox.id = 'rozgarAiBox';
        chatBox.innerHTML = `
            <div class="ai-header">
                <div class="ai-header-info">
                    <div class="ai-header-avatar">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <path d="M20 12C20 7.58172 16.4183 4 12 4C7.58172 4 4 7.58172 4 12C4 13.8487 4.62881 15.551 5.68886 16.9077L4.5 20.5L8.31885 19.4676C9.44498 19.8118 10.6936 20 12 20C16.4183 20 20 16.4183 20 12Z" fill="white" fill-opacity="0.25" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                            <path d="M12 7.5L13.2 10.3L16 11.5L13.2 12.7L12 15.5L10.8 12.7L8 11.5L10.8 10.3L12 7.5Z" fill="#FDE047" stroke="#FEF08A" stroke-width="0.8" stroke-linejoin="round"/>
                        </svg>
                        <div class="ai-status-dot"></div>
                    </div>
                    <div>
                        <div class="ai-header-title">RozgarOne AI</div>
                        <div class="ai-header-sub">Online &bull; 24/7 Career Guide</div>
                    </div>
                </div>
                <div class="ai-header-actions">
                    <button class="ai-hdr-btn" id="rozgarAiVoiceToggle" title="Auto Voice (Aawaz On/Off)">🔇</button>
                    <button class="ai-hdr-btn" id="rozgarAiClearBtn" title="Clear Conversation">&#x1F5D1;&#xFE0F;</button>
                    <button class="ai-hdr-btn" id="rozgarAiCloseBtn" title="Close Chat">&times;</button>
                </div>
            </div>
            <div class="ai-body" id="rozgarAiBody"></div>
            <div class="ai-chips-wrap" id="rozgarAiChips">
                <button class="ai-chip" data-prompt="12th pass ke liye kaun si latest sarkari naukri open hai?">🎓 12th Pass Jobs</button>
                <button class="ai-chip" data-prompt="SSC CGL Tier 1 ka syllabus aur pattern kya hai?">📚 SSC Syllabus</button>
                <button class="ai-chip" data-prompt="Upcoming sarkari exam dates bataiye is mahine ke.">📅 Exam Dates</button>
                <button class="ai-chip" data-prompt="Admit Card download karne ka sabse aasan tarika kya hai?">📝 Admit Card</button>
            </div>
            <div class="ai-footer">
                <input type="text" class="ai-input" id="rozgarAiInput" placeholder="Sawal likhein ya mic se bol kar poochein..." maxlength="300" autocomplete="off" />
                <button class="ai-mic-btn" id="rozgarAiMicBtn" title="Bol kar poochhein (Voice Mic)">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path>
                        <path d="M19 10v2a7 7 0 0 1-14 0v-2"></path>
                        <line x1="12" y1="19" x2="12" y2="23"></line>
                        <line x1="8" y1="23" x2="16" y2="23"></line>
                    </svg>
                </button>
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
        function toggleChat() {
            isOpen = !isOpen;
            chatBox.style.display = isOpen ? 'flex' : 'none';
            if (isOpen) {
                renderMessages();
                setTimeout(() => input.focus(), 100);
            }
        }

        launcher.addEventListener('click', toggleChat);
        closeBtn.addEventListener('click', toggleChat);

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

        // Default greeting if empty
        if (chatMessages.length === 0) {
            const welcomeMsg = document.createElement('div');
            welcomeMsg.className = 'ai-msg ai-msg-bot';
            welcomeMsg.innerHTML = `
                <div><strong>Namaste! 🙏 Main RozgarOne AI Assistant hoon.</strong></div>
                <div style="margin-top:6px;">Sarkari naukri ki eligibility, age limit, syllabus, admit card ya prep guidance ke baare mein kuch bhi poochiye!</div>
            `;
            body.appendChild(welcomeMsg);
            return;
        }

        chatMessages.forEach((msg) => {
            const el = document.createElement('div');
            el.className = `ai-msg ${msg.role === 'user' ? 'ai-msg-user' : 'ai-msg-bot'}`;
            let html = formatMarkdown(msg.content);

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

            // Add Listen in Voice button for bot replies
            if (msg.role === 'assistant' && !msg.content.includes('Server abhi busy')) {
                html += `
                    <button class="ai-speak-btn" data-msg-idx="${chatMessages.indexOf(msg)}" title="Aawaz mein sunein (Listen in Hindi)">
                        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
                            <path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path>
                        </svg>
                        <span>Aawaz Sunein 🔊</span>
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
    function formatMarkdown(text) {
        if (!text) return '';
        let sanitized = text.replace(/</g, '&lt;').replace(/>/g, '&gt;');

        // Markdown Links: [Link Title](https://...)
        sanitized = sanitized.replace(/\[([^\]]+)\]\((https?:\/\/[^\s\)\"\']+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer" class="ai-chat-link">$1 ↗</a>');

        // Standalone raw URLs: https://... (that aren't already part of an <a> tag)
        sanitized = sanitized.replace(/(^|[\s(])(https?:\/\/[^\s\<\>\"\'\)]+)/g, '$1<a href="$2" target="_blank" rel="noopener noreferrer" class="ai-chat-link">$2 ↗</a>');

        // Bold
        sanitized = sanitized.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');

        // Lists
        const lines = sanitized.split('\n');
        let inList = false;
        let formatted = '';

        lines.forEach((line) => {
            const trimmed = line.trim();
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
                if (trimmed) formatted += `<div>${trimmed}</div>`;
            }
        });
        if (inList) formatted += '</ul>';

        return formatted;
    }

    // 6. Send Message to Groq API with Auto-Failover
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
            <div class="ai-typing-dot"></div>
            <div class="ai-typing-dot"></div>
            <div class="ai-typing-dot"></div>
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
