/**
 * Bharat Job Portal — Interactive App Script
 * Powers Real-Time Filtering, Search, and Clickable Rows matching User's UI
 */

(function () {
    let allJobs = [];
    let currentCategory = 'all';

    function init() {
        if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
            allJobs = window.BHARAT_JOBS;
            renderAllSections();
            bindSearch();
        } else {
            fetch('data.js')
                .catch(() => fetch('../data/master_index.json'))
                .then(r => r.json())
                .then(data => {
                    allJobs = data;
                    renderAllSections();
                    bindSearch();
                })
                .catch(err => console.error("Data load error:", err));
        }
    }

    function getLogoAndPay(job) {
        const title = (job.title || '').toLowerCase();
        const cat = (job.cat || '').toLowerCase();

        let logo = 'assets/logo-ssc.png';
        let pay = '₹ 25,500 – 81,100';
        let qual = 'Graduate';

        if (title.includes('cgl') || cat === 'ssc') {
            logo = 'assets/logo-ssc.png';
            pay = '₹ 25,500 – 81,100';
            qual = 'Graduate';
        } else if (title.includes('po') || title.includes('clerk') || cat.includes('bank')) {
            logo = 'assets/logo-ibps.png';
            pay = '₹ 36,000 – 63,800';
            qual = 'Graduate / Any Degree';
        } else if (title.includes('ntpc') || title.includes('alp') || cat === 'railways') {
            logo = 'assets/logo-railway.png';
            pay = '₹ 19,900 – 63,200';
            qual = '12th / Graduate';
        } else if (title.includes('upsc') || title.includes('civil') || cat === 'upsc') {
            logo = 'assets/logo-upsc.png';
            pay = '₹ 56,100 – 2,50,000';
            qual = 'Graduate';
        } else if (cat === 'defence' || title.includes('army') || title.includes('navy') || title.includes('airforce')) {
            logo = 'assets/logo-upsc.png';
            pay = '₹ 21,700 – 69,100';
            qual = '10th / 12th / Degree';
        }

        return { logo, pay, qual };
    }

    function renderLatestJobs(items) {
        const container = document.getElementById('latestJobsContainer');
        if (!container) return;

        if (!items || items.length === 0) {
            container.innerHTML = `
                <div class="py-8 text-center text-neutral-400 text-xs">
                    No matching government jobs found for this filter.
                </div>
            `;
            return;
        }

        container.innerHTML = items.slice(0, 6).map(j => {
            const { logo, pay, qual } = getLogoAndPay(j);
            const slug = j.id;
            const title = j.title || 'Government Recruitment';
            const org = j.org || 'Official Conducting Body';
            const dateStr = j.date ? `Last Date: ${j.date}` : 'Closing Soon';

            return `
            <div class="py-4 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 hover:bg-neutral-50/70 p-2 rounded-xl transition-colors group">
                <div class="flex items-start gap-3.5 flex-1 min-w-0">
                    <img src="${logo}" alt="Logo" class="w-11 h-11 rounded-xl p-1 bg-white border border-neutral-200 object-contain shrink-0 shadow-xs">
                    <div class="min-w-0 flex-1">
                        <h3 class="text-sm sm:text-base font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug truncate">
                            <a href="posts/${slug}.html">${title}</a>
                        </h3>
                        <p class="text-xs text-neutral-500 font-medium truncate mt-0.5">${org}</p>
                        
                        <div class="flex flex-wrap items-center gap-2 mt-2 text-[11px] font-semibold text-neutral-600">
                            <span class="text-neutral-700 bg-neutral-100 px-2 py-0.5 rounded-md">${pay}</span>
                            <span class="bg-neutral-100 px-2 py-0.5 rounded-md text-neutral-600">${qual}</span>
                            <span class="text-neutral-400 flex items-center gap-1 font-mono text-[10px]">
                                <svg class="w-3 h-3 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                                ${dateStr}
                            </span>
                        </div>
                    </div>
                </div>

                <div class="flex items-center gap-2 shrink-0 self-end sm:self-center">
                    <a href="posts/${slug}.html" 
                       class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs px-5 py-2.5 rounded-xl transition-all shadow-xs hover:shadow-sm">
                        Apply Now
                    </a>
                </div>
            </div>
            `;
        }).join('');
    }

    function renderAdmitCards(items) {
        const container = document.getElementById('admitCardsContainer');
        if (!container) return;

        const colorClasses = [
            { bg: 'bg-emerald-50 text-emerald-600', icon: 'M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2' },
            { bg: 'bg-rose-50 text-rose-600', icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z' },
            { bg: 'bg-blue-50 text-blue-600', icon: 'M15 5v2m0 4v2m0 4v2M5 5a2 2 0 00-2 2v3a2 2 0 110 4v3a2 2 0 002 2h14a2 2 0 002-2v-3a2 2 0 110-4V7a2 2 0 00-2-2H5z' },
            { bg: 'bg-purple-50 text-purple-600', icon: 'M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253' }
        ];

        container.innerHTML = items.slice(0, 4).map((j, idx) => {
            const clr = colorClasses[idx % colorClasses.length];
            return `
            <a href="posts/${j.id}.html" class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <div class="flex items-center gap-3 min-w-0">
                    <div class="w-8 h-8 rounded-lg ${clr.bg} flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="${clr.icon}"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 truncate">${j.title}</h4>
                        <span class="text-[10px] text-neutral-400">Admit Card Released</span>
                    </div>
                </div>
                <svg class="w-4 h-4 text-neutral-300 group-hover:text-blue-600 group-hover:translate-x-0.5 transition-all shrink-0 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </a>
            `;
        }).join('');
    }

    function renderResults(items) {
        const container = document.getElementById('resultsContainer');
        if (!container) return;

        const colorClasses = [
            { bg: 'bg-emerald-50 text-emerald-600' },
            { bg: 'bg-blue-50 text-blue-600' },
            { bg: 'bg-rose-50 text-rose-600' },
            { bg: 'bg-amber-50 text-amber-600' }
        ];

        container.innerHTML = items.slice(0, 4).map((j, idx) => {
            const clr = colorClasses[idx % colorClasses.length];
            return `
            <a href="posts/${j.id}.html" class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <div class="flex items-center gap-3 min-w-0">
                    <div class="w-8 h-8 rounded-lg ${clr.bg} flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-purple-600 truncate">${j.title}</h4>
                        <span class="text-[10px] text-neutral-400">Result Declared</span>
                    </div>
                </div>
                <svg class="w-4 h-4 text-neutral-300 group-hover:text-purple-600 group-hover:translate-x-0.5 transition-all shrink-0 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </a>
            `;
        }).join('');
    }

    function renderAllSections() {
        // Featured list for Latest Government Jobs
        const featuredJobs = allJobs.filter(j => 
            ['latest_jobs', 'ssc', 'upsc', 'railways', 'banking', 'defence'].includes(j.cat)
        );
        renderLatestJobs(featuredJobs);

        // Admit cards
        const admitItems = allJobs.filter(j => j.cat === 'admit_cards' || (j.status || '').toLowerCase().includes('admit'));
        renderAdmitCards(admitItems);

        // Results
        const resultItems = allJobs.filter(j => j.cat === 'results' || (j.status || '').toLowerCase().includes('result'));
        renderResults(resultItems);
    }

    window.filterByTab = function (category) {
        currentCategory = category;
        if (category === 'all') {
            renderAllSections();
            return;
        }

        const filtered = allJobs.filter(j => {
            const c = (j.cat || '').toLowerCase();
            if (category === 'banking') return c === 'banking' || c === 'banking_ibps';
            if (category === 'defence') return ['army', 'navy', 'airforce', 'coast_guard', 'defence'].includes(c);
            return c === category.toLowerCase();
        });

        renderLatestJobs(filtered);

        // Smooth scroll to jobs card
        const el = document.getElementById('latestJobsContainer');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    };

    window.triggerSearch = function () {
        const input = document.getElementById('mainSearchInput');
        if (!input) return;
        const q = input.value.toLowerCase().trim();

        if (!q) {
            renderAllSections();
            return;
        }

        const matched = allJobs.filter(j => {
            const title = (j.title || '').toLowerCase();
            const org = (j.org || '').toLowerCase();
            const cat = (j.cat || '').toLowerCase();
            return title.includes(q) || org.includes(q) || cat.includes(q);
        });

        renderLatestJobs(matched);

        const el = document.getElementById('latestJobsContainer');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    };

    function bindSearch() {
        const input = document.getElementById('mainSearchInput');
        if (input) {
            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter') triggerSearch();
            });
            input.addEventListener('input', (e) => {
                if (e.target.value.length >= 2 || e.target.value.length === 0) {
                    triggerSearch();
                }
            });
        }
    }

    init();
})();
