import json
import re

# 1. Update closing-soon.html
with open('frontend/closing-soon.html', 'r', encoding='utf-8') as f:
    closing_html = f.read()

# Load the generated closing_data
with open('frontend/closing_data.js', 'r', encoding='utf-8') as f:
    closing_js_content = f.read()

closing_data_json = closing_js_content.replace('window.CLOSING_SOON_JOBS = ', '').rstrip(';\n')

replacement_closing_script = f'''    <!-- Dedicated Pre-computed Datasets (Ultra-fast instant load) -->
    <script>
    window.CLOSING_SOON_JOBS = {closing_data_json};
    </script>
    <script src="closing_data.js?v=20261101_V2"></script>
    <script src="data.js?v=20261101_V2" defer></script>
    <script>
    (function() {{
        let currentFilter = 'week';
        let closingDataList = window.CLOSING_SOON_JOBS || [];

        function isJobExpired(j) {{
            if (!j) return false;
            if (j.is_expired === true) return true;
            const s = (j.status || '').toLowerCase();
            if (s.includes('closed') || s.includes('expired') || s.includes('last date over') || s.includes('ended')) return true;
            return false;
        }}

        function updateStatsAndRender() {{
            const ending48h = closingDataList.filter(x => x.diffDays <= 2).length;
            const endingWeek = closingDataList.filter(x => x.diffDays <= 7).length;
            const total = closingDataList.length;

            const el48 = document.getElementById('statEnding48h');
            const elWeek = document.getElementById('statEndingWeek');
            const elTotal = document.getElementById('statTotalClosing');
            if (el48) el48.textContent = ending48h + ' Posts';
            if (elWeek) elWeek.textContent = endingWeek + ' Posts';
            if (elTotal) elTotal.textContent = total + ' Posts';

            renderCards();
        }}

        function calculateClosingList() {{
            const allJobs = window.BHARAT_JOBS || [];
            if (!allJobs.length) return;
            const today = new Date();
            const todayDateOnly = new Date(today.getFullYear(), today.getMonth(), today.getDate());

            const result = [];

            allJobs.forEach(j => {{
                if (isJobExpired(j)) return;
                let dStr = j.deadline;
                let rawDisplayDate = j.deadline_display || '';

                if (!dStr && j.important_dates && typeof j.important_dates === 'object') {{
                    for (let k in j.important_dates) {{
                        const kl = k.toLowerCase();
                        if (kl.includes('last date') && (kl.includes('apply') || kl.includes('registration') || kl.includes('online') || kl.includes('form'))) {{
                            rawDisplayDate = j.important_dates[k];
                            break;
                        }}
                    }}
                }}

                if (!dStr && (rawDisplayDate || j.date)) {{
                    const targetText = rawDisplayDate || j.date;
                    const m = targetText.match(/(\\d{{1,2}})[\\/.-](\\d{{1,2}})[\\/.-](\\d{{4}})/);
                    if (m) dStr = `${{m[3]}}-${{m[2].padStart(2, '0')}}-${{m[1].padStart(2, '0')}}`;
                }}
                if (!dStr) return;

                const parts = dStr.split('-');
                let diffDays;
                if (parts.length === 3) {{
                    const targetDate = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
                    diffDays = Math.round((targetDate.getTime() - todayDateOnly.getTime()) / (1000 * 60 * 60 * 24));
                }} else {{
                    const dDate = new Date(dStr);
                    if (isNaN(dDate.getTime())) return;
                    diffDays = Math.round((dDate.getTime() - todayDateOnly.getTime()) / (1000 * 60 * 60 * 24));
                }}

                if (diffDays >= 0) {{
                    result.push({{
                        job: j,
                        diffDays: diffDays,
                        deadlineStr: dStr,
                        deadlineDisplay: j.deadline_display || j.date || dStr
                    }});
                }}
            }});

            result.sort((a, b) => a.diffDays - b.diffDays);
            if (result.length > 0) {{
                closingDataList = result;
                updateStatsAndRender();
            }}
        }}

        window.setClosingFilter = function(filterMode) {{
            currentFilter = filterMode;
            document.querySelectorAll('.closing-tab').forEach(b => {{
                b.className = 'closing-tab px-4 py-2 rounded-xl text-xs font-bold transition-all bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 text-neutral-700 dark:text-neutral-300 hover:bg-neutral-100 cursor-pointer';
            }});
            const activeBtn = document.getElementById(filterMode === 'week' ? 'tabBtnWeek' : (filterMode === '48h' ? 'tabBtn48h' : 'tabBtnAll'));
            if (activeBtn) {{
                activeBtn.className = 'closing-tab active-tab px-4 py-2 rounded-xl text-xs font-black transition-all bg-rose-600 text-white shadow-xs cursor-pointer';
            }}
            renderCards();
        }};

        window.filterClosingCards = function() {{
            renderCards();
        }};

        function renderCards() {{
            const container = document.getElementById('closingGridContainer');
            if (!container) return;

            const searchTerm = (document.getElementById('closingSearchInput')?.value || '').toLowerCase().trim();

            let filtered = closingDataList.filter(item => {{
                if (currentFilter === '48h') return item.diffDays <= 2;
                if (currentFilter === 'week') return item.diffDays <= 7;
                return true;
            }});

            if (searchTerm) {{
                filtered = filtered.filter(item => {{
                    const t = (item.job.title || '').toLowerCase();
                    const o = (item.job.org || '').toLowerCase();
                    return t.includes(searchTerm) || o.includes(searchTerm);
                }});
            }}

            if (filtered.length === 0) {{
                container.innerHTML = '<div class="col-span-full py-16 text-center text-neutral-500 text-xs bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 rounded-3xl p-8">No recruitment notices matching this deadline filter.</div>';
                return;
            }}

            container.innerHTML = filtered.map(({{ job: j, diffDays, deadlineDisplay }}) => {{
                const slug = j.id || j.slug;
                const title = j.title || 'Government Recruitment';
                const org = j.org || 'Official Commission';
                const vac = (j.vac && j.vac !== 'Check Notification') ? j.vac : 'Check Vacancies';
                const qual = j.qualification || 'Check Eligibility';
                const applyUrl = j.apply_url || `posts/${{slug}}.html`;

                let badgeHtml = '';
                if (diffDays === 0) {{
                    badgeHtml = '<span class="px-2.5 py-1 rounded-lg text-xs font-black bg-red-600 text-white shadow-xs animate-pulse">🚨 Last Day Today!</span>';
                }} else if (diffDays === 1) {{
                    badgeHtml = '<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-rose-100 text-rose-800 border border-rose-300">🔥 1 Day Left</span>';
                }} else if (diffDays <= 3) {{
                    badgeHtml = `<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-amber-100 text-amber-900 border border-amber-300">⏳ ${{diffDays}} Days Left</span>`;
                }} else {{
                    badgeHtml = `<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-neutral-100 text-neutral-700 border border-neutral-200 font-mono">${{diffDays}} Days Left</span>`;
                }}

                return `
                <div class="bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 rounded-2xl p-5 hover:shadow-md transition-all flex flex-col justify-between group">
                    <div>
                        <div class="flex items-center justify-between gap-2 mb-3">
                            <span class="text-[10px] font-bold text-neutral-400 dark:text-neutral-500 uppercase tracking-wider truncate max-w-[180px]">${{org}}</span>
                            ${{badgeHtml}}
                        </div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-rose-600 transition-colors line-clamp-2 leading-snug mb-3">
                            <a href="posts/${{slug}}.html">${{title}}</a>
                        </h3>
                        <div class="flex flex-wrap items-center gap-1.5 mb-4 text-[10px] font-semibold">
                            <span class="bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 px-2 py-0.5 rounded-md font-bold">${{vac}}</span>
                            <span class="bg-neutral-100 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 px-2 py-0.5 rounded-md truncate max-w-[190px]">${{qual}}</span>
                        </div>
                    </div>
                    <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                        <div class="flex items-center gap-1.5 text-xs text-neutral-500 font-medium font-mono">
                            <svg class="w-3.5 h-3.5 text-rose-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                            <span>${{deadlineDisplay}}</span>
                        </div>
                        <div class="flex items-center gap-2">
                            <a href="${{applyUrl}}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs transition-colors shadow-2xs">
                                Apply &rarr;
                            </a>
                            <a href="posts/${{slug}}.html" class="px-2.5 py-1.5 rounded-xl bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-neutral-700 dark:text-neutral-300 font-semibold text-xs transition-colors">
                                Details
                            </a>
                        </div>
                    </div>
                </div>
                `;
            }}).join('');
        }}

        // Render immediately from preloaded data
        if (closingDataList.length > 0) {{
            updateStatsAndRender();
        }}

        // Also listen for full dataset if needed
        let pollCount = 0;
        function tryFullDataset() {{
            if (window.BHARAT_JOBS && window.BHARAT_JOBS.length > 0) {{
                calculateClosingList();
            }} else if (pollCount < 30) {{
                pollCount++;
                setTimeout(tryFullDataset, 200);
            }}
        }}
        tryFullDataset();
    }})();
    </script>'''

# Replace from `<script src="data.js` to end before </body>
idx = closing_html.find('<!-- Dataset & Real-Time Closing Soon Engine -->')
if idx != -1:
    end_idx = closing_html.rfind('</body>')
    closing_html = closing_html[:idx] + replacement_closing_script + '\n' + closing_html[end_idx:]
    with open('frontend/closing-soon.html', 'w', encoding='utf-8') as f:
        f.write(closing_html)
    print('Updated closing-soon.html with preloaded data and instant render!')
else:
    print('Pattern not found in closing-soon.html')

# 2. Update trending.html
with open('frontend/trending.html', 'r', encoding='utf-8') as f:
    trending_html = f.read()

with open('frontend/trending_data.js', 'r', encoding='utf-8') as f:
    trending_js_content = f.read()

trending_data_json = trending_js_content.replace('window.TRENDING_JOBS = ', '').rstrip(';\n')

replacement_trending_script = f'''    <!-- Dedicated Pre-computed Datasets (Ultra-fast instant load) -->
    <script>
    window.TRENDING_JOBS = {trending_data_json};
    </script>
    <script src="trending_data.js?v=20261101_V2"></script>
    <script src="data.js?v=20261101_V2" defer></script>
    <script>
        (function() {{
            let activeFilter = 'all';
            let trendingList = window.TRENDING_JOBS || [];

            window.setTrendingFilter = function(filter) {{
                activeFilter = filter;
                document.querySelectorAll('.trending-tab').forEach(b => {{
                    b.className = 'trending-tab px-4 py-2 rounded-xl text-xs font-bold transition-all bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 text-neutral-700 dark:text-neutral-300 hover:bg-neutral-100 cursor-pointer';
                }});
                const activeBtn = document.getElementById(filter === 'all' ? 'tabAll' : (filter === 'latest_jobs' ? 'tabJobs' : (filter === 'admit_cards' ? 'tabAdmit' : 'tabResults')));
                if (activeBtn) {{
                    activeBtn.className = 'trending-tab px-4 py-2 rounded-xl text-xs font-black transition-all bg-amber-500 text-white shadow-xs cursor-pointer';
                }}
                renderTrendingCards();
            }};

            window.renderTrendingCards = function() {{
                const container = document.getElementById('trendingGridContainer');
                if (!container) return;

                const search = (document.getElementById('trendingSearchInput')?.value || '').toLowerCase().trim();
                let list = trendingList;

                if (activeFilter !== 'all') {{
                    list = list.filter(j => {{
                        const c = (j.cat || j.category_id || '').toLowerCase();
                        return c.includes(activeFilter) || (activeFilter === 'latest_jobs' && (c === 'jobs' || c === 'latest_jobs'));
                    }});
                }}

                if (search) {{
                    list = list.filter(j => {{
                        const t = (j.title || '').toLowerCase();
                        const o = (j.org || '').toLowerCase();
                        return t.includes(search) || o.includes(search);
                    }});
                }}

                if (list.length === 0) {{
                    container.innerHTML = '<div class="col-span-full py-16 text-center text-neutral-400 text-xs">No trending notifications match your search.</div>';
                    return;
                }}

                container.innerHTML = list.map(j => {{
                    const slug = j.id || j.slug;
                    const title = j.title || 'Government Notification';
                    const org = j.org || 'Government of India';
                    const vac = (j.vac && j.vac !== 'Check Notification') ? j.vac : 'Official Vacancy';
                    const status = j.status || 'Active';
                    const dateStr = j.deadline_display ? 'Last Date: ' + j.deadline_display : (j.date || 'Recent');
                    const applyUrl = j.apply_url || ('posts/' + slug + '.html');

                    return `
                    <div class="bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 hover:border-amber-500 dark:hover:border-amber-500 rounded-2xl p-5 hover:shadow-md transition-all flex flex-col justify-between group">
                        <div>
                            <div class="flex items-center justify-between gap-2 mb-3">
                                <span class="text-[10px] font-bold text-neutral-400 dark:text-neutral-500 uppercase tracking-wider truncate max-w-[180px]">${{org}}</span>
                                <span class="px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-amber-50 text-amber-700 dark:bg-amber-950/40 dark:text-amber-300 border border-amber-200 dark:border-amber-900/60 flex items-center gap-1">
                                    <span class="w-1.5 h-1.5 rounded-full bg-amber-500 animate-pulse"></span>
                                    TRENDING
                                </span>
                            </div>
                            <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-amber-600 transition-colors line-clamp-2 leading-snug mb-3">
                                <a href="posts/${{slug}}.html">${{title}}</a>
                            </h3>
                            <div class="flex flex-wrap items-center gap-1.5 mb-4 text-[10px] font-semibold">
                                <span class="bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 px-2 py-0.5 rounded-md font-bold">${{vac}}</span>
                                <span class="bg-emerald-50 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 px-2 py-0.5 rounded-md font-bold">${{status}}</span>
                            </div>
                        </div>
                        <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                            <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 font-medium font-mono">
                                <span>${{dateStr}}</span>
                            </div>
                            <div class="flex items-center gap-2">
                                <a href="${{applyUrl}}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-white font-bold text-xs transition-colors shadow-2xs">
                                    Apply &rarr;
                                </a>
                                <a href="posts/${{slug}}.html" class="px-2.5 py-1.5 rounded-xl bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-neutral-700 dark:text-neutral-300 font-semibold text-xs transition-colors">
                                    Details
                                </a>
                            </div>
                        </div>
                    </div>
                    `;
                }}).join('');
            }};

            // Immediate render
            renderTrendingCards();
        }})();
    </script>'''

# Replace from `<script src="data.js` to before `playzora-promo`
idx2 = trending_html.find('<script src="data.js')
if idx2 != -1:
    end_idx2 = trending_html.find('<script src="playzora-promo.js', idx2)
    trending_html = trending_html[:idx2] + replacement_trending_script + '\n    ' + trending_html[end_idx2:]
    with open('frontend/trending.html', 'w', encoding='utf-8') as f:
        f.write(trending_html)
    print('Updated trending.html with preloaded data and instant render!')
else:
    print('Pattern not found in trending.html')
