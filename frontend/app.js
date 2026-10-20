/**
 * Bharat Job Portal — Frontend App Script
 * Minimalist, high performance, zero external framework dependencies
 */

(function () {
    let allJobs = [];
    let filteredJobs = [];
    let activeCategory = 'all';
    let searchQuery = '';
    let statusFilter = 'all';
    let sortBy = 'default';

    const jobsGrid = document.getElementById('jobsGrid');
    const searchInput = document.getElementById('searchInput');
    const statusFilterSelect = document.getElementById('statusFilter');
    const sortFilterSelect = document.getElementById('sortFilter');
    const pillButtons = document.querySelectorAll('.pill-btn');
    const resultsCountEl = document.getElementById('results-count');
    const noResultsEl = document.getElementById('noResults');

    // Init data loading
    async function loadData() {
        if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
            allJobs = window.BHARAT_JOBS;
            initPortal();
            return;
        }

        try {
            const res = await fetch('../data/master_index.json');
            if (res.ok) {
                allJobs = await res.json();
                initPortal();
            } else {
                throw new Error('Fetch failed');
            }
        } catch (err) {
            console.warn('Fallback: checking data.js or API...', err);
            try {
                const apiRes = await fetch('/api/jobs');
                if (apiRes.ok) {
                    const data = await apiRes.json();
                    allJobs = data.jobs || [];
                    initPortal();
                }
            } catch (apiErr) {
                console.error('Failed to load job datasets:', apiErr);
                if (jobsGrid) {
                    jobsGrid.innerHTML = `
                    <div class="col-span-full p-8 text-center bg-rose-50 border border-rose-200 rounded-lg text-rose-700 text-xs">
                        Failed to load data. Please ensure <code class="font-mono bg-white px-2 py-0.5 rounded">data.js</code> or <code class="font-mono bg-white px-2 py-0.5 rounded">master_index.json</code> is accessible.
                    </div>`;
                }
            }
        }
    }

    function initPortal() {
        updateCategoryCounts();
        applyFilters();
        bindEvents();
    }

    function updateCategoryCounts() {
        const counts = { all: allJobs.length, trending: 0, closing: 0 };
        allJobs.forEach(j => {
            const c = j.category_id || 'other';
            counts[c] = (counts[c] || 0) + 1;
            if (j.is_trending) counts.trending = (counts.trending || 0) + 1;
            if (j.is_closing) counts.closing = (counts.closing || 0) + 1;
        });

        // Grouped aliases
        counts['banking'] = (counts['banking'] || 0) + (counts['banking_ibps'] || 0);

        for (const [key, count] of Object.entries(counts)) {
            const el = document.getElementById(`count-${key}`);
            if (el) el.textContent = count;
        }
    }

    function getStatusBadge(status) {
        const st = (status || '').toLowerCase();
        if (st.includes('result')) {
            return `<span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-rose-50 text-rose-700 border border-rose-200">Result Released</span>`;
        } else if (st.includes('admit')) {
            return `<span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-amber-50 text-amber-700 border border-amber-200">Admit Card</span>`;
        } else if (st.includes('answer')) {
            return `<span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-indigo-50 text-indigo-700 border border-indigo-200">Answer Key</span>`;
        } else if (st.includes('apply') || st.includes('active')) {
            return `<span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-emerald-50 text-emerald-700 border border-emerald-200">Apply Online</span>`;
        }
        return `<span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-neutral-100 text-neutral-600 border border-neutral-200">Active</span>`;
    }

    function getPdfUrl(job) {
        if (!job.important_links) return null;
        const notifs = job.important_links.download_notification || [];
        for (const n of notifs) {
            if (n.url && (n.is_pdf || n.url.toLowerCase().includes('.pdf'))) {
                return n.url;
            }
        }
        return null;
    }

    function renderCard(job) {
        const title = job.title || job.short_title || 'Recruitment Notice';
        const org = job.organization || 'Government of India';
        const cat = (job.category_id || 'GOVT').toUpperCase();
        const vac = job.total_vacancies || 'Check Notification';
        const slug = job.slug || job.id;
        const postDate = job.post_date || 'Recent';
        const pdfUrl = getPdfUrl(job);

        const pdfBtn = pdfUrl ? `
            <a href="${pdfUrl}" target="_blank" rel="noopener noreferrer" 
               class="text-[11px] font-semibold px-2 py-1 rounded bg-neutral-100 text-neutral-700 hover:bg-neutral-200 transition-colors flex items-center gap-1">
                <svg class="w-3 h-3 text-neutral-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                PDF
            </a>
        ` : '';

        return `
        <div class="group bg-white border border-neutral-200 hover:border-neutral-400 rounded-xl p-5 flex flex-col justify-between transition-all hover:shadow-[0_2px_12px_rgba(0,0,0,0.03)]">
            <div>
                <!-- Top Pills -->
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-neutral-900 text-white">
                        ${cat}
                    </span>
                    ${getStatusBadge(job.status)}
                </div>

                <!-- Post Title -->
                <h3 class="text-sm font-bold text-neutral-900 group-hover:text-neutral-700 leading-snug line-clamp-2 mb-2">
                    <a href="posts/${slug}.html">${title}</a>
                </h3>

                <!-- Meta Line -->
                <div class="flex items-center gap-1.5 text-xs text-neutral-500 mb-3">
                    <span class="truncate max-w-[180px]">${org}</span>
                    <span class="text-neutral-300">•</span>
                    <span class="text-[11px] font-mono text-neutral-400">${postDate}</span>
                </div>
            </div>

            <!-- Bottom Row -->
            <div class="pt-4 border-t border-neutral-100 mt-2 flex items-center justify-between gap-2">
                <div class="flex items-center gap-1.5">
                    <span class="text-[11px] font-semibold text-neutral-800 bg-neutral-50 border border-neutral-200 px-2 py-1 rounded">
                        ${vac}
                    </span>
                    ${pdfBtn}
                </div>

                <!-- Dedicated Page Link Button -->
                <a href="posts/${slug}.html" 
                   class="text-xs font-semibold text-neutral-900 bg-neutral-100 hover:bg-neutral-900 hover:text-white px-3 py-1.5 rounded-lg transition-colors flex items-center gap-1">
                    <span>Details</span>
                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                </a>
            </div>
        </div>
        `;
    }

    function applyFilters() {
        const q = searchQuery.toLowerCase().trim();

        filteredJobs = allJobs.filter(job => {
            // Category & Special Section match
            if (activeCategory === 'trending') {
                if (!job.is_trending) return false;
            } else if (activeCategory === 'closing') {
                if (!job.is_closing) return false;
            } else if (activeCategory !== 'all') {
                const cId = (job.category_id || '').toLowerCase();
                const act = activeCategory.toLowerCase();
                if (cId !== act) {
                    // Group similar categories if needed
                    if (act === 'defence' && (cId === 'army' || cId === 'navy' || cId === 'airforce' || cId === 'coast_guard')) {
                        // match
                    } else if (act === 'banking' && cId === 'banking_ibps') {
                        // match
                    } else {
                        return false;
                    }
                }
            }

            // Status match
            if (statusFilter !== 'all') {
                const st = (job.status || '').toLowerCase();
                const sf = statusFilter.toLowerCase();
                if (!st.includes(sf)) {
                    return false;
                }
            }

            // Text search
            if (q) {
                const title = (job.title || '').toLowerCase();
                const org = (job.organization || '').toLowerCase();
                const cat = (job.category_id || '').toLowerCase();
                const info = (job.short_info || '').toLowerCase();
                return title.includes(q) || org.includes(q) || cat.includes(q) || info.includes(q);
            }

            return true;
        });

        // Sorting
        if (sortBy === 'title-asc') {
            filteredJobs.sort((a, b) => (a.title || '').localeCompare(b.title || ''));
        } else if (sortBy === 'category') {
            filteredJobs.sort((a, b) => (a.category_id || '').localeCompare(b.category_id || ''));
        }

        renderGrid();
    }

    function renderGrid() {
        if (!jobsGrid) return;

        if (filteredJobs.length === 0) {
            jobsGrid.innerHTML = '';
            if (noResultsEl) noResultsEl.classList.remove('hidden');
            if (resultsCountEl) resultsCountEl.textContent = 'Showing 0 notifications';
            return;
        }

        if (noResultsEl) noResultsEl.classList.add('hidden');
        if (resultsCountEl) {
            resultsCountEl.textContent = `Showing ${filteredJobs.length} notifications`;
        }

        jobsGrid.innerHTML = filteredJobs.map(renderCard).join('');
    }

    function bindEvents() {
        // Search Input
        if (searchInput) {
            searchInput.addEventListener('input', (e) => {
                searchQuery = e.target.value;
                applyFilters();
            });
        }

        // Status Filter
        if (statusFilterSelect) {
            statusFilterSelect.addEventListener('change', (e) => {
                statusFilter = e.target.value;
                applyFilters();
            });
        }

        // Sort Filter
        if (sortFilterSelect) {
            sortFilterSelect.addEventListener('change', (e) => {
                sortBy = e.target.value;
                applyFilters();
            });
        }

        // Category Pills
        pillButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                pillButtons.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                activeCategory = btn.getAttribute('data-category');
                applyFilters();
            });
        });
    }

    // Load data
    loadData();
})();
