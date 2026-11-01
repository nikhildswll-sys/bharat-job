import os
import json
import re

FRONTEND_DIR = os.path.abspath('frontend')
TRENDING_PATH = os.path.join(FRONTEND_DIR, 'trending.html')
CLOSING_PATH = os.path.join(FRONTEND_DIR, 'closing-soon.html')

print("Starting Mobile Blank Screen Fix for trending.html and closing-soon.html...")

# ==========================================
# 1. FIX TRENDING.HTML
# ==========================================
with open(TRENDING_PATH, 'r', encoding='utf-8') as f:
    t_html = f.read()

# Extract trending jobs
idx = t_html.find('window.TRENDING_JOBS =')
script_end = t_html.find('</script>', idx)
raw = t_html[idx+len('window.TRENDING_JOBS ='):script_end].strip()
if raw.endswith(';'):
    raw = raw[:-1].strip()
trending_jobs = json.loads(raw)
print(f"[OK] Parsed {len(trending_jobs)} trending jobs.")

# Generate static HTML cards
trending_cards_list = []
for j in trending_jobs:
    slug = j.get('id') or j.get('slug')
    title = j.get('title') or 'Government Notification'
    org = j.get('org') or 'Government of India'
    vac = j.get('vac') if (j.get('vac') and j.get('vac') != 'Check Notification') else 'Official Vacancy'
    status = j.get('status') or 'Active'
    date_str = ('Last Date: ' + j['deadline_display']) if j.get('deadline_display') else (j.get('date') or 'Recent')
    apply_url = j.get('apply_url') or f'posts/{slug}.html'
    cat = (j.get('cat') or j.get('category_id') or 'latest_jobs').lower()
    search_text = f"{title} {org}".lower()

    card_html = f'''            <div class="trending-card bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 hover:border-amber-500 dark:hover:border-amber-500 rounded-2xl p-5 hover:shadow-md transition-all flex flex-col justify-between group" data-cat="{cat}" data-search="{search_text}">
                <div>
                    <div class="flex items-center justify-between gap-2 mb-3">
                        <span class="text-[10px] font-bold text-neutral-400 dark:text-neutral-500 uppercase tracking-wider truncate max-w-[180px]">{org}</span>
                        <span class="px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-amber-50 text-amber-700 dark:bg-amber-950/40 dark:text-amber-300 border border-amber-200 dark:border-amber-900/60 flex items-center gap-1">
                            <span class="w-1.5 h-1.5 rounded-full bg-amber-500 animate-pulse"></span>
                            TRENDING
                        </span>
                    </div>
                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-amber-600 transition-colors line-clamp-2 leading-snug mb-3">
                        <a href="posts/{slug}.html">{title}</a>
                    </h3>
                    <div class="flex flex-wrap items-center gap-1.5 mb-4 text-[10px] font-semibold">
                        <span class="bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 px-2 py-0.5 rounded-md font-bold">{vac}</span>
                        <span class="bg-emerald-50 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 px-2 py-0.5 rounded-md font-bold">{status}</span>
                    </div>
                </div>
                <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                    <div class="flex items-center gap-1.5 text-xs text-neutral-500 dark:text-neutral-400 font-medium font-mono">
                        <span>{date_str}</span>
                    </div>
                    <div class="flex items-center gap-2">
                        <a href="{apply_url}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-white font-bold text-xs transition-colors shadow-2xs">
                            Apply &rarr;
                        </a>
                        <a href="posts/{slug}.html" class="px-2.5 py-1.5 rounded-xl bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-neutral-700 dark:text-neutral-300 font-semibold text-xs transition-colors">
                            Details
                        </a>
                    </div>
                </div>
            </div>'''
    trending_cards_list.append(card_html)

pre_rendered_trending = '\n'.join(trending_cards_list)

# Replace container content
t_container_pattern = r'(<div id="trendingGridContainer"[^>]*>)(.*?)(</div>\s*</main>)'
new_t_container = r'\1\n' + pre_rendered_trending + r'\n        \3'
t_html_updated = re.sub(t_container_pattern, new_t_container, t_html, flags=re.DOTALL)

# Clean up duplicate scripts at the bottom of trending.html
# Find the footer
footer_idx = t_html_updated.find('</footer>')
before_footer = t_html_updated[:footer_idx+9]

trending_footer_scripts = f'''

    <!-- Pre-computed Trending Dataset & Interactive Filter Script -->
    <script>
    window.TRENDING_JOBS = {json.dumps(trending_jobs, ensure_ascii=False)};
    </script>
    <script>
        (function() {{
            let activeFilter = 'all';

            window.filterTrending = function(filter) {{
                activeFilter = filter;
                document.querySelectorAll('.trending-tab').forEach(b => {{
                    b.className = 'trending-tab px-4 py-2 rounded-xl text-xs font-bold transition-all bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 text-neutral-600 dark:text-neutral-300 hover:bg-neutral-50 cursor-pointer';
                }});
                const activeBtn = document.getElementById(filter === 'all' ? 'tabAll' : (filter === 'latest_jobs' ? 'tabJobs' : (filter === 'admit_cards' ? 'tabAdmit' : 'tabResults')));
                if (activeBtn) {{
                    activeBtn.className = 'trending-tab px-4 py-2 rounded-xl text-xs font-black transition-all bg-amber-500 text-white shadow-xs cursor-pointer';
                }}
                applyFilterAndSearch();
            }};

            function applyFilterAndSearch() {{
                const search = (document.getElementById('trendingSearchInput')?.value || '').toLowerCase().trim();
                const cards = document.querySelectorAll('.trending-card');
                let visibleCount = 0;

                cards.forEach(card => {{
                    const cat = card.getAttribute('data-cat') || '';
                    const searchData = card.getAttribute('data-search') || '';

                    let matchesFilter = (activeFilter === 'all') || cat.includes(activeFilter) || (activeFilter === 'latest_jobs' && (cat === 'jobs' || cat === 'latest_jobs'));
                    let matchesSearch = !search || searchData.includes(search);

                    if (matchesFilter && matchesSearch) {{
                        card.style.display = 'flex';
                        visibleCount++;
                    }} else {{
                        card.style.display = 'none';
                    }}
                }});

                let noResultsMsg = document.getElementById('noTrendingResults');
                if (visibleCount === 0) {{
                    if (!noResultsMsg) {{
                        const container = document.getElementById('trendingGridContainer');
                        if (container) {{
                            const div = document.createElement('div');
                            div.id = 'noTrendingResults';
                            div.className = 'col-span-full py-16 text-center text-neutral-400 text-xs';
                            div.textContent = 'No trending notifications match your search.';
                            container.appendChild(div);
                        }}
                    }} else {{
                        noResultsMsg.style.display = 'block';
                    }}
                }} else if (noResultsMsg) {{
                    noResultsMsg.style.display = 'none';
                }}
            }}

            document.getElementById('trendingSearchInput')?.addEventListener('input', applyFilterAndSearch);
        }})();
    </script>
    <script src="playzora-promo.js?v=1"></script>
    <script type="module" src="firebase-init.js"></script>
    <script src="bulletin-bar.js?v=1"></script>
    <script src="/affiliate_books.js?v=SYNC_2026_EXAM" defer></script>
    <script src="/assets/ai-chat.js?v=26_fix_post_date_deadline" defer></script>
</body>
</html>
'''

with open(TRENDING_PATH, 'w', encoding='utf-8') as f:
    f.write(before_footer + trending_footer_scripts)

print(f"[OK] trending.html updated with {len(trending_jobs)} pre-rendered cards and clean scripts.")


# ==========================================
# 2. FIX CLOSING-SOON.HTML
# ==========================================
with open(CLOSING_PATH, 'r', encoding='utf-8') as f:
    c_html = f.read()

# Extract closing jobs
idx = c_html.find('window.CLOSING_SOON_JOBS =')
script_end = c_html.find('</script>', idx)
raw = c_html[idx+len('window.CLOSING_SOON_JOBS ='):script_end].strip()
if raw.endswith(';'):
    raw = raw[:-1].strip()
closing_jobs = json.loads(raw)
print(f"[OK] Parsed {len(closing_jobs)} closing jobs.")

# Generate static HTML cards for closing soon
closing_cards_list = []
ending_48h_count = sum(1 for x in closing_jobs if x.get('diffDays', 99) <= 2)
ending_week_count = sum(1 for x in closing_jobs if x.get('diffDays', 99) <= 7)
total_closing_count = len(closing_jobs)

for item in closing_jobs:
    j = item['job']
    diff_days = item.get('diffDays', 0)
    deadline_display = item.get('deadlineDisplay') or item.get('deadlineStr') or 'Recent'
    slug = j.get('id') or j.get('slug')
    title = j.get('title') or 'Government Recruitment'
    org = j.get('org') or 'Official Commission'
    vac = j.get('vac') if (j.get('vac') and j.get('vac') != 'Check Notification') else 'Check Vacancies'
    qual = j.get('qualification') or 'Check Eligibility'
    apply_url = j.get('apply_url') or f'posts/{slug}.html'
    search_text = f"{title} {org}".lower()

    if diff_days == 0:
        badge_html = '<span class="px-2.5 py-1 rounded-lg text-xs font-black bg-red-600 text-white shadow-xs animate-pulse">🚨 Last Day Today!</span>'
    elif diff_days == 1:
        badge_html = '<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-rose-100 text-rose-800 border border-rose-300">🔥 1 Day Left</span>'
    elif diff_days <= 3:
        badge_html = f'<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-amber-100 text-amber-900 border border-amber-300">⏳ {diff_days} Days Left</span>'
    else:
        badge_html = f'<span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-neutral-100 text-neutral-700 border border-neutral-200 font-mono">{diff_days} Days Left</span>'

    # Default filter is 'week', so items > 7 days have initial display: none
    init_style = "" if diff_days <= 7 else 'style="display: none;"'

    card_html = f'''            <div class="closing-card bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 rounded-2xl p-5 hover:shadow-md transition-all flex flex-col justify-between group" data-diff="{diff_days}" data-search="{search_text}" {init_style}>
                <div>
                    <div class="flex items-center justify-between gap-2 mb-3">
                        <span class="text-[10px] font-bold text-neutral-400 dark:text-neutral-500 uppercase tracking-wider truncate max-w-[180px]">{org}</span>
                        {badge_html}
                    </div>
                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-rose-600 transition-colors line-clamp-2 leading-snug mb-3">
                        <a href="posts/{slug}.html">{title}</a>
                    </h3>
                    <div class="flex flex-wrap items-center gap-1.5 mb-4 text-[10px] font-semibold">
                        <span class="bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 px-2 py-0.5 rounded-md font-bold">{vac}</span>
                        <span class="bg-neutral-100 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 px-2 py-0.5 rounded-md truncate max-w-[190px]">{qual}</span>
                    </div>
                </div>
                <div class="pt-3 border-t border-neutral-100 dark:border-slate-800 flex items-center justify-between gap-2">
                    <div class="flex items-center gap-1.5 text-xs text-neutral-500 font-medium font-mono">
                        <svg class="w-3.5 h-3.5 text-rose-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                        <span>{deadline_display}</span>
                    </div>
                    <div class="flex items-center gap-2">
                        <a href="{apply_url}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs transition-colors shadow-2xs">
                            Apply &rarr;
                        </a>
                        <a href="posts/{slug}.html" class="px-2.5 py-1.5 rounded-xl bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-neutral-700 dark:text-neutral-300 font-semibold text-xs transition-colors">
                            Details
                        </a>
                    </div>
                </div>
            </div>'''
    closing_cards_list.append(card_html)

pre_rendered_closing = '\n'.join(closing_cards_list)

# Update stat boxes in HTML
c_html = re.sub(r'id="statEnding48h">[^<]*<', f'id="statEnding48h">{ending_48h_count} Posts<', c_html)
c_html = re.sub(r'id="statEndingWeek">[^<]*<', f'id="statEndingWeek">{ending_week_count} Posts<', c_html)
c_html = re.sub(r'id="statTotalClosing">[^<]*<', f'id="statTotalClosing">{total_closing_count} Posts<', c_html)

# Replace closing container content
c_container_pattern = r'(<div id="closingGridContainer"[^>]*>)(.*?)(</div>\s*</main>)'
new_c_container = r'\1\n' + pre_rendered_closing + r'\n        \3'
c_html_updated = re.sub(c_container_pattern, new_c_container, c_html, flags=re.DOTALL)

# Clean up closing scripts at footer
c_footer_idx = c_html_updated.find('</footer>')
c_before_footer = c_html_updated[:c_footer_idx+9]

closing_footer_scripts = f'''

    <!-- Pre-computed Closing Dataset & Bulletproof Instant Filtering Script -->
    <script>
    window.CLOSING_SOON_JOBS = {json.dumps(closing_jobs, ensure_ascii=False)};
    </script>
    <script>
        (function() {{
            let currentFilter = 'week';

            window.setClosingFilter = function(filterMode) {{
                currentFilter = filterMode;
                document.querySelectorAll('.closing-tab').forEach(b => {{
                    b.className = 'closing-tab px-4 py-2 rounded-xl text-xs font-bold transition-all bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 text-neutral-600 dark:text-neutral-300 hover:bg-neutral-50 cursor-pointer';
                }});
                const activeBtn = document.getElementById(filterMode === 'week' ? 'tabWeek' : (filterMode === '48h' ? 'tab48h' : 'tabMonth'));
                if (activeBtn) {{
                    activeBtn.className = 'closing-tab px-4 py-2 rounded-xl text-xs font-black transition-all bg-rose-600 text-white shadow-xs cursor-pointer';
                }}
                applyClosingFilter();
            }};

            function applyClosingFilter() {{
                const search = (document.getElementById('closingSearchInput')?.value || '').toLowerCase().trim();
                const cards = document.querySelectorAll('.closing-card');
                let visibleCount = 0;

                cards.forEach(card => {{
                    const diff = parseInt(card.getAttribute('data-diff') || '0', 10);
                    const searchData = card.getAttribute('data-search') || '';

                    let matchesFilter = true;
                    if (currentFilter === '48h') {{
                        matchesFilter = (diff <= 2);
                    }} else if (currentFilter === 'week') {{
                        matchesFilter = (diff <= 7);
                    }} // 'month' shows all

                    let matchesSearch = !search || searchData.includes(search);

                    if (matchesFilter && matchesSearch) {{
                        card.style.display = 'flex';
                        visibleCount++;
                    }} else {{
                        card.style.display = 'none';
                    }}
                }});

                let noResultsMsg = document.getElementById('noClosingResults');
                if (visibleCount === 0) {{
                    if (!noResultsMsg) {{
                        const container = document.getElementById('closingGridContainer');
                        if (container) {{
                            const div = document.createElement('div');
                            div.id = 'noClosingResults';
                            div.className = 'col-span-full py-16 text-center text-neutral-500 text-xs bg-white dark:bg-slate-900 border border-neutral-200 dark:border-slate-800 rounded-3xl p-8';
                            div.textContent = 'No recruitment notices matching this deadline filter.';
                            container.appendChild(div);
                        }}
                    }} else {{
                        noResultsMsg.style.display = 'block';
                    }}
                }} else if (noResultsMsg) {{
                    noResultsMsg.style.display = 'none';
                }}
            }}

            document.getElementById('closingSearchInput')?.addEventListener('input', applyClosingFilter);
        }})();
    </script>
    <script src="playzora-promo.js?v=1"></script>
    <script type="module" src="firebase-init.js"></script>
    <script src="bulletin-bar.js?v=1"></script>
    <script src="/affiliate_books.js?v=SYNC_2026_EXAM" defer></script>
    <script src="/assets/ai-chat.js?v=26_fix_post_date_deadline" defer></script>
</body>
</html>
'''

with open(CLOSING_PATH, 'w', encoding='utf-8') as f:
    f.write(c_before_footer + closing_footer_scripts)

print(f"[OK] closing-soon.html updated with {len(closing_jobs)} pre-rendered cards and stat counts.")
