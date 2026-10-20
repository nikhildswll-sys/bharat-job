/**
 * Bharat Job Portal - Interactive Frontend Engine
 */

let currentPage = 1;
let currentCategory = 'all';
let currentStatus = 'all';
let currentSearch = '';
let searchDebounce = null;

document.addEventListener('DOMContentLoaded', () => {
    if (window.lucide) window.lucide.createIcons();
    loadStats();
    loadJobs();
});

// Load Overview Statistics
async function loadStats() {
    try {
        const res = await fetch('/api/stats');
        const data = await res.json();
        
        document.getElementById('stat-total-jobs').innerText = data.total_jobs || '145+';
        document.getElementById('stat-total-pdfs').innerText = data.total_pdf_links || '850+';
        document.getElementById('stat-total-cats').innerText = (data.total_categories || 50) + '+';
        if (data.updated_at) {
            document.getElementById('stat-last-update').innerText = data.updated_at.split(' ')[0];
        }
    } catch (e) {
        // Fallback for direct file viewing
        try {
            const res = await fetch('../data/stats.json');
            const data = await res.json();
            document.getElementById('stat-total-jobs').innerText = data.total_jobs || '145+';
            document.getElementById('stat-total-pdfs').innerText = data.total_pdf_links || '850+';
        } catch (err) {}
    }
}

// Load Jobs with Category, Status, Search, and Pagination
async function loadJobs() {
    const container = document.getElementById('jobs-container');
    container.innerHTML = `
        <div class="col-span-full py-16 text-center space-y-3">
            <i data-lucide="loader-2" class="w-8 h-8 text-orange-600 animate-spin mx-auto"></i>
            <p class="text-xs text-slate-500 font-semibold">Fetching official notifications...</p>
        </div>
    `;
    if (window.lucide) window.lucide.createIcons();

    let queryParams = `?page=${currentPage}&limit=21`;
    if (currentCategory && currentCategory !== 'all') {
        queryParams += `&category=${encodeURIComponent(currentCategory)}`;
    }
    if (currentStatus && currentStatus !== 'all') {
        queryParams += `&status=${encodeURIComponent(currentStatus)}`;
    }
    if (currentSearch && currentSearch.trim()) {
        queryParams += `&search=${encodeURIComponent(currentSearch.trim())}`;
    }

    try {
        let jobs = [];
        let total = 0;
        let totalPages = 1;

        const res = await fetch(`/api/jobs${queryParams}`);
        if (res.ok) {
            const data = await res.json();
            jobs = data.jobs || [];
            total = data.total || 0;
            totalPages = data.total_pages || 1;
        } else {
            throw new Error("API not available, fallback to local index");
        }

        renderJobsList(jobs, total, totalPages);
    } catch (e) {
        // Direct local data fallback
        try {
            const res = await fetch('../data/master_index.json');
            let data = await res.json();
            
            if (currentCategory !== 'all') {
                data = data.filter(j => (j.category_id || '').toLowerCase() === currentCategory.toLowerCase() || (j.organization || '').toLowerCase().includes(currentCategory.toLowerCase()));
            }
            if (currentStatus !== 'all') {
                data = data.filter(j => (j.status || '').toLowerCase().includes(currentStatus.toLowerCase()));
            }
            if (currentSearch) {
                const s = currentSearch.toLowerCase();
                data = data.filter(j => (j.title || '').toLowerCase().includes(s) || (j.organization || '').toLowerCase().includes(s));
            }

            renderJobsList(data.slice(0, 30), data.length, 1);
        } catch (err) {
            container.innerHTML = `
                <div class="col-span-full py-12 text-center text-slate-500 text-xs">
                    <p>No job postings found matching your filter criteria.</p>
                </div>
            `;
        }
    }
}

// Render Job Cards into Grid
function renderJobsList(jobs, total, totalPages) {
    const container = document.getElementById('jobs-container');
    container.innerHTML = '';

    if (!jobs || jobs.length === 0) {
        container.innerHTML = `
            <div class="col-span-full py-16 text-center space-y-2 bg-white rounded-3xl border border-slate-200 p-8">
                <i data-lucide="inbox" class="w-10 h-10 text-slate-300 mx-auto"></i>
                <h4 class="font-black text-slate-800 text-base">No Notifications Found</h4>
                <p class="text-xs text-slate-500">Try changing your search keywords or switching category filters.</p>
                <button onclick="filterCategory('all'); filterStatus('all');" class="mt-2 px-4 py-2 rounded-xl bg-orange-600 text-white font-bold text-xs">Reset All Filters</button>
            </div>
        `;
        if (window.lucide) window.lucide.createIcons();
        return;
    }

    jobs.forEach(job => {
        const card = document.createElement('div');
        card.className = "bg-white rounded-3xl border border-slate-200/90 p-5 sm:p-6 flex flex-col justify-between hover:shadow-lg hover:border-orange-400/80 transition duration-300 space-y-4 group";

        // Status badge class
        let statusBadge = "badge-active";
        const st = (job.status || '').toLowerCase();
        if (st.includes('result')) statusBadge = "badge-result";
        else if (st.includes('admit')) statusBadge = "badge-admit";
        else if (st.includes('answer')) statusBadge = "badge-answer";

        // Count PDF links
        const pdfCount = (job.all_links || []).filter(l => l.is_pdf).length;

        // Key Dates String
        let dateSnippet = job.post_date || 'Active Today';
        if (job.important_dates && job.important_dates['Last Date for Apply Online']) {
            dateSnippet = `Last Date: ${job.important_dates['Last Date for Apply Online']}`;
        } else if (job.important_dates && job.important_dates['Exam Date']) {
            dateSnippet = `Exam: ${job.important_dates['Exam Date']}`;
        }

        card.innerHTML = `
            <div class="space-y-3">
                <div class="flex items-center justify-between gap-2">
                    <span class="px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-700 font-extrabold text-[10px] uppercase tracking-wide">
                        ${job.category_id || 'Govt Job'}
                    </span>
                    <span class="px-2.5 py-0.5 rounded-full text-[10px] font-extrabold border ${statusBadge}">
                        ${job.status || 'Active'}
                    </span>
                </div>

                <div>
                    <h4 class="font-extrabold text-sm sm:text-base text-slate-900 group-hover:text-orange-600 transition leading-snug">
                        ${job.title}
                    </h4>
                    <p class="text-xs text-slate-500 font-medium mt-1 truncate">
                        ${job.organization || 'Government of India'}
                    </p>
                </div>

                <div class="flex flex-wrap items-center gap-2 pt-1 text-[11px] font-bold">
                    ${job.total_vacancies ? `
                        <span class="px-2 py-0.5 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">
                            👥 ${job.total_vacancies}
                        </span>
                    ` : ''}
                    ${pdfCount > 0 ? `
                        <span class="px-2 py-0.5 rounded-lg bg-red-50 text-red-700 border border-red-200 flex items-center gap-1">
                            <i data-lucide="file-text" class="w-3 h-3 text-red-600"></i>
                            <span>${pdfCount} Official PDFs</span>
                        </span>
                    ` : ''}
                </div>
            </div>

            <div class="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
                <span class="text-[11px] font-semibold text-slate-500">${dateSnippet}</span>
                <button onclick="openDetailsModal('${job.id || job.slug}')" class="px-3.5 py-2 rounded-xl bg-slate-900 hover:bg-orange-600 text-white font-extrabold transition flex items-center gap-1.5 shadow-sm">
                    <span>View & Download</span>
                    <i data-lucide="arrow-right" class="w-3.5 h-3.5"></i>
                </button>
            </div>
        `;

        container.appendChild(card);
    });

    if (window.lucide) window.lucide.createIcons();

    // Pagination update
    const pagEl = document.getElementById('pagination-controls');
    if (totalPages > 1) {
        pagEl.classList.remove('hidden');
        document.getElementById('page-indicator').innerText = `Page ${currentPage} of ${totalPages} (${total} Total Notifications)`;
        document.getElementById('btn-prev').disabled = currentPage <= 1;
        document.getElementById('btn-next').disabled = currentPage >= totalPages;
    } else {
        pagEl.classList.add('hidden');
    }
}

// Open Detailed View Modal with PDFs & Links
async function openDetailsModal(postId) {
    const modal = document.getElementById('details-modal');
    if (!modal) return;

    try {
        let post = null;
        const res = await fetch(`/api/jobs/${postId}`);
        if (res.ok) {
            post = await res.json();
        } else {
            // Local fallback
            const masterRes = await fetch('../data/master_index.json');
            const master = await masterRes.json();
            post = master.find(j => j.id === postId || j.slug === postId);
        }

        if (!post) {
            alert("Notification details not found");
            return;
        }

        document.getElementById('modal-title').innerText = post.title || 'Job Notification';
        document.getElementById('modal-org').innerText = post.organization || 'Official Portal';
        document.getElementById('modal-category').innerText = (post.category_id || 'Govt').toUpperCase();
        document.getElementById('modal-status').innerText = post.status || 'Active';
        document.getElementById('modal-vacancies').innerText = post.total_vacancies ? `Total Posts: ${post.total_vacancies}` : 'Official Notification';

        // Populate Action Links (PDFs, Apply, Admit, Result)
        const linksBox = document.getElementById('modal-links-container');
        linksBox.innerHTML = '';
        const allLinks = post.all_links || [];

        if (allLinks.length === 0) {
            linksBox.innerHTML = `<p class="col-span-full text-slate-500 text-xs">Direct links are updating shortly from official gazette.</p>`;
        } else {
            allLinks.forEach(link => {
                const btn = document.createElement('a');
                btn.href = link.url;
                btn.target = "_blank";
                btn.rel = "noopener noreferrer";

                let bgClass = "bg-white border-slate-200 text-slate-700 hover:border-orange-500";
                let iconName = "external-link";

                if (link.is_pdf) {
                    bgClass = "bg-red-50 border-red-200 text-red-800 hover:bg-red-100 font-bold";
                    iconName = "file-down";
                } else if (link.label.toLowerCase().includes('apply')) {
                    bgClass = "bg-emerald-600 text-white hover:bg-emerald-500 font-extrabold shadow-sm";
                    iconName = "send";
                } else if (link.label.toLowerCase().includes('result')) {
                    bgClass = "bg-red-600 text-white hover:bg-red-500 font-extrabold";
                    iconName = "award";
                }

                btn.className = `p-2.5 rounded-xl border flex items-center justify-between gap-2 transition ${bgClass}`;
                btn.innerHTML = `
                    <div class="truncate">
                        <span class="block font-black text-[10px] uppercase text-slate-500">${link.label}</span>
                        <span class="block text-xs font-bold truncate">${link.text || 'Open Link'}</span>
                    </div>
                    <i data-lucide="${iconName}" class="w-4 h-4 flex-shrink-0"></i>
                `;
                linksBox.appendChild(btn);
            });
        }

        // Important Dates
        const datesBox = document.getElementById('modal-dates');
        datesBox.innerHTML = '';
        if (post.important_dates && Object.keys(post.important_dates).length > 0) {
            for (const [k, v] of Object.entries(post.important_dates)) {
                datesBox.innerHTML += `
                    <div class="flex justify-between py-1">
                        <span class="text-slate-500">${k}:</span>
                        <span class="font-extrabold text-slate-800">${v}</span>
                    </div>
                `;
            }
        } else {
            datesBox.innerHTML = `<span class="text-slate-400">Refer to official notification PDF.</span>`;
        }

        // Application Fee
        const feeBox = document.getElementById('modal-fee');
        feeBox.innerHTML = '';
        if (post.application_fee && Object.keys(post.application_fee).length > 0) {
            for (const [k, v] of Object.entries(post.application_fee)) {
                feeBox.innerHTML += `
                    <div class="flex justify-between py-1">
                        <span class="text-slate-500">${k}:</span>
                        <span class="font-extrabold text-slate-800">${v}</span>
                    </div>
                `;
            }
        } else {
            feeBox.innerHTML = `<span class="text-slate-400">No application fee details specified.</span>`;
        }

        // Age Limit
        const ageBox = document.getElementById('modal-age');
        ageBox.innerHTML = '';
        if (post.age_limit && Object.keys(post.age_limit).length > 0) {
            for (const [k, v] of Object.entries(post.age_limit)) {
                ageBox.innerHTML += `
                    <div class="flex justify-between py-1">
                        <span class="text-slate-500">${k}:</span>
                        <span class="font-extrabold text-slate-800">${v}</span>
                    </div>
                `;
            }
        } else {
            ageBox.innerHTML = `<span class="text-slate-400">Age relaxation as per government rules.</span>`;
        }

        // Eligibility
        const eligBox = document.getElementById('modal-eligibility');
        eligBox.innerHTML = '';
        if (post.eligibility_summary && post.eligibility_summary.length > 0) {
            eligBox.innerHTML = post.eligibility_summary.slice(0, 3).map(e => `<p class="mb-1">• ${e}</p>`).join('');
        } else {
            eligBox.innerHTML = `<p class="text-slate-400">10th / 12th / Bachelor Degree as per specific department vacancy requirements.</p>`;
        }

        // Vacancy Table
        const vacTable = document.getElementById('modal-vacancy-table').querySelector('tbody');
        vacTable.innerHTML = '';
        if (post.vacancies && post.vacancies.length > 0) {
            post.vacancies.slice(0, 10).forEach((row, i) => {
                const tr = document.createElement('tr');
                tr.className = i % 2 === 0 ? "bg-white" : "bg-slate-50";
                tr.innerHTML = row.map(cell => `<td class="p-2.5 font-semibold text-slate-700">${cell}</td>`).join('');
                vacTable.appendChild(tr);
            });
        } else {
            vacTable.innerHTML = `<tr><td class="p-3 text-slate-400">Multiple department vacancies. Read official PDF below.</td></tr>`;
        }

        modal.classList.add('is-open');
        if (window.lucide) window.lucide.createIcons();

    } catch (e) {
        alert("Failed to load details: " + e.message);
    }
}

function closeDetailsModal() {
    const modal = document.getElementById('details-modal');
    if (modal) modal.classList.remove('is-open');
}

// Category and Status Filters
function filterCategory(catId) {
    currentCategory = catId;
    currentPage = 1;
    document.querySelectorAll('.cat-pill').forEach(btn => {
        btn.classList.remove('active', 'bg-slate-900', 'text-white', 'border-slate-900');
        btn.classList.add('bg-white', 'text-slate-700', 'border-slate-200');
    });

    const activeBtn = document.getElementById(`cat-btn-${catId}`);
    if (activeBtn) {
        activeBtn.classList.add('active', 'bg-slate-900', 'text-white', 'border-slate-900');
        activeBtn.classList.remove('bg-white', 'text-slate-700');
    }

    const label = document.getElementById('active-category-label');
    label.innerText = catId === 'all' ? 'Showing All Categories' : `Filtered: ${catId.toUpperCase()}`;

    loadJobs();
}

function filterStatus(statusId) {
    currentStatus = statusId;
    currentPage = 1;
    document.querySelectorAll('.status-tab').forEach(btn => {
        btn.classList.remove('active', 'bg-orange-600', 'text-white');
        btn.classList.add('bg-slate-100', 'text-slate-700');
    });

    const activeBtn = document.getElementById(`status-btn-${statusId}`);
    if (activeBtn) {
        activeBtn.classList.add('active', 'bg-orange-600', 'text-white');
        activeBtn.classList.remove('bg-slate-100', 'text-slate-700');
    }

    loadJobs();
}

function handleSearch(val) {
    clearTimeout(searchDebounce);
    searchDebounce = setTimeout(() => {
        currentSearch = val;
        currentPage = 1;
        loadJobs();
    }, 350);
}

function clearSearch() {
    const input = document.getElementById('search-input');
    if (input) input.value = '';
    currentSearch = '';
    currentPage = 1;
    loadJobs();
}

function prevPage() {
    if (currentPage > 1) {
        currentPage--;
        loadJobs();
        window.scrollTo({ top: 300, behavior: 'smooth' });
    }
}

function nextPage() {
    currentPage++;
    loadJobs();
    window.scrollTo({ top: 300, behavior: 'smooth' });
}

// Scraper Trigger Modal Controls
function triggerScraperModal() {
    const modal = document.getElementById('scraper-modal');
    if (modal) modal.classList.add('is-open');
}

function closeScraperModal() {
    const modal = document.getElementById('scraper-modal');
    if (modal) modal.classList.remove('is-open');
}

async function executeScraper() {
    const select = document.getElementById('scrape-category-select');
    const cat = select.value;
    const btn = document.getElementById('btn-run-scrape');
    const statusBox = document.getElementById('scrape-status-box');

    btn.disabled = true;
    btn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i><span>Scraping Live Feeds...</span>`;
    statusBox.classList.remove('hidden');
    statusBox.innerText = `Connecting to official portal for ${cat.toUpperCase()}... Please wait ~10-15 seconds.`;
    if (window.lucide) window.lucide.createIcons();

    try {
        const res = await fetch(`/api/scrape/trigger?category=${cat}&limit=20`, { method: 'POST' });
        const data = await res.json();
        statusBox.innerText = `[Success] Scraper initiated for ${cat.toUpperCase()}! Fetching new PDFs and vacancy details in background.`;
        
        setTimeout(() => {
            btn.disabled = false;
            btn.innerHTML = `<i data-lucide="check" class="w-4 h-4"></i><span>Scrape Triggered!</span>`;
            loadStats();
            loadJobs();
        }, 3000);
    } catch (e) {
        statusBox.innerText = `Error triggering scraper: ${e.message}`;
        btn.disabled = false;
        btn.innerHTML = `<span>Retry</span>`;
    }
}
