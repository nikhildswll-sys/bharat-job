/**
 * Bharat Job Portal — Frontend Application
 * Ultra-fast client-side search, category filter, and 24-item pagination
 */

(function () {
    let allJobs = [];
    let filteredJobs = [];
    let activeCategory = 'all';
    let searchQuery = '';
    let statusFilter = 'all';
    let sortBy = 'default';
    let currentPage = 1;
    const pageSize = 24;

    const jobsGrid = document.getElementById('jobsGrid');
    const paginationBar = document.getElementById('paginationBar');
    const searchInput = document.getElementById('searchInput');
    const statusFilterSelect = document.getElementById('statusFilter');
    const sortFilterSelect = document.getElementById('sortFilter');
    const pillButtons = document.querySelectorAll('.pill-btn');
    const resultsCountEl = document.getElementById('results-count');
    const noResultsEl = document.getElementById('noResults');

    function init() {
        if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
            allJobs = window.BHARAT_JOBS;
            updateCategoryCounts();
            applyFilters();
            bindEvents();
        } else {
            fetch('data.js')
                .catch(() => fetch('../data/master_index.json'))
                .then(r => r.json())
                .then(data => {
                    allJobs = data;
                    updateCategoryCounts();
                    applyFilters();
                    bindEvents();
                })
                .catch(err => {
                    console.error('Data load error:', err);
                    if (jobsGrid) {
                        jobsGrid.innerHTML = `
                        <div class="col-span-full p-8 text-center bg-rose-50 border border-rose-200 rounded-lg text-rose-700 text-xs">
                            Data is loading or could not be loaded. Please refresh the page.
                        </div>`;
                    }
                });
        }
    }

    function updateCategoryCounts() {
        const counts = { all: allJobs.length, trending: 0, closing: 0 };
        allJobs.forEach(j => {
            const c = j.cat || j.category_id || 'other';
            counts[c] = (counts[c] || 0) + 1;
            if (j.trend) counts.trending = (counts.trending || 0) + 1;
            if (j.close) counts.closing = (counts.closing || 0) + 1;
        });

        // Grouped counts
        counts['banking'] = (counts['banking'] || 0) + (counts['banking_ibps'] || 0);
        counts['defence'] = (counts['defence'] || 0) + (counts['army'] || 0) + (counts['navy'] || 0) + (counts['airforce'] || 0) + (counts['coast_guard'] || 0);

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

    function renderCard(job) {
        const title = job.title || 'Recruitment Notice';
        const org = job.org || 'Government of India';
        const cat = (job.cat || 'GOVT').toUpperCase();
        const vac = job.vac || 'Multiple Posts';
        const slug = job.id;
        const postDate = job.date || 'Recent';
        const pdfUrl = job.pdf;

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
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-neutral-900 text-white">
                        ${cat}
                    </span>
                    ${getStatusBadge(job.status)}
                </div>

                <h3 class="text-sm font-bold text-neutral-900 group-hover:text-neutral-700 leading-snug line-clamp-2 mb-2">
                    <a href="posts/${slug}.html">${title}</a>
                </h3>

                <div class="flex items-center gap-1.5 text-xs text-neutral-500 mb-3">
                    <span class="truncate max-w-[180px]">${org}</span>
                    <span class="text-neutral-300">•</span>
                    <span class="text-[11px] font-mono text-neutral-400">${postDate}</span>
                </div>
            </div>

            <div class="pt-4 border-t border-neutral-100 mt-2 flex items-center justify-between gap-2">
                <div class="flex items-center gap-1.5">
                    <span class="text-[11px] font-semibold text-neutral-800 bg-neutral-50 border border-neutral-200 px-2 py-1 rounded truncate max-w-[130px]">
                        ${vac}
                    </span>
                    ${pdfBtn}
                </div>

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
            // Category & Special section
            if (activeCategory === 'trending') {
                if (!job.trend) return false;
            } else if (activeCategory === 'closing') {
                if (!job.close) return false;
            } else if (activeCategory !== 'all') {
                const cId = (job.cat || '').toLowerCase();
                const act = activeCategory.toLowerCase();
                if (cId !== act) {
                    if (act === 'defence' && ['army', 'navy', 'airforce', 'coast_guard', 'defence'].includes(cId)) {
                        // match
                    } else if (act === 'banking' && (cId === 'banking_ibps' || cId === 'banking')) {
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
                const org = (job.org || '').toLowerCase();
                const cat = (job.cat || '').toLowerCase();
                return title.includes(q) || org.includes(q) || cat.includes(q);
            }

            return true;
        });

        // Sorting
        if (sortBy === 'title-asc') {
            filteredJobs.sort((a, b) => (a.title || '').localeCompare(b.title || ''));
        } else if (sortBy === 'category') {
            filteredJobs.sort((a, b) => (a.cat || '').localeCompare(b.cat || ''));
        }

        currentPage = 1;
        renderGrid();
    }

    function renderGrid() {
        if (!jobsGrid) return;

        const totalItems = filteredJobs.length;
        if (totalItems === 0) {
            jobsGrid.innerHTML = '';
            if (paginationBar) paginationBar.innerHTML = '';
            if (noResultsEl) noResultsEl.classList.remove('hidden');
            if (resultsCountEl) resultsCountEl.textContent = 'Showing 0 notifications';
            return;
        }

        if (noResultsEl) noResultsEl.classList.add('hidden');

        const totalPages = Math.ceil(totalItems / pageSize) || 1;
        if (currentPage > totalPages) currentPage = totalPages;

        const startIdx = (currentPage - 1) * pageSize;
        const endIdx = Math.min(startIdx + pageSize, totalItems);
        const pageItems = filteredJobs.slice(startIdx, endIdx);

        if (resultsCountEl) {
            resultsCountEl.textContent = `Showing ${startIdx + 1}–${endIdx} of ${totalItems} notifications`;
        }

        // Render Cards
        jobsGrid.innerHTML = pageItems.map(renderCard).join('');

        // Render Pagination Controls
        renderPagination(totalPages);
    }

    function renderPagination(totalPages) {
        if (!paginationBar) return;
        if (totalPages <= 1) {
            paginationBar.innerHTML = '';
            return;
        }

        let html = '';

        // Previous button
        if (currentPage > 1) {
            html += `<button onclick="window.changePage(${currentPage - 1})" class="px-3.5 py-1.5 text-xs font-semibold rounded-lg border border-neutral-200 bg-white hover:bg-neutral-50 text-neutral-800 transition-colors flex items-center gap-1">
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/></svg>
                Previous
            </button>`;
        } else {
            html += `<button disabled class="px-3.5 py-1.5 text-xs font-semibold rounded-lg border border-neutral-100 bg-neutral-50 text-neutral-300 cursor-not-allowed">Previous</button>`;
        }

        // Page info pill
        html += `<span class="px-3.5 py-1.5 text-xs font-bold rounded-lg bg-neutral-900 text-white">
            Page ${currentPage} of ${totalPages}
        </span>`;

        // Next button
        if (currentPage < totalPages) {
            html += `<button onclick="window.changePage(${currentPage + 1})" class="px-3.5 py-1.5 text-xs font-semibold rounded-lg border border-neutral-200 bg-white hover:bg-neutral-50 text-neutral-800 transition-colors flex items-center gap-1">
                Next
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </button>`;
        } else {
            html += `<button disabled class="px-3.5 py-1.5 text-xs font-semibold rounded-lg border border-neutral-100 bg-neutral-50 text-neutral-300 cursor-not-allowed">Next</button>`;
        }

        paginationBar.innerHTML = html;
    }

    window.changePage = function (page) {
        currentPage = page;
        renderGrid();
        const el = document.getElementById('exploreSection');
        if (el) {
            el.scrollIntoView({ behavior: 'smooth' });
        }
    };

    function bindEvents() {
        if (searchInput) {
            searchInput.addEventListener('input', (e) => {
                searchQuery = e.target.value;
                applyFilters();
            });
        }

        if (statusFilterSelect) {
            statusFilterSelect.addEventListener('change', (e) => {
                statusFilter = e.target.value;
                applyFilters();
            });
        }

        if (sortFilterSelect) {
            sortFilterSelect.addEventListener('change', (e) => {
                sortBy = e.target.value;
                applyFilters();
            });
        }

        pillButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                pillButtons.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                activeCategory = btn.getAttribute('data-category');
                applyFilters();
            });
        });
    }

    init();
})();
