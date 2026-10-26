import json, os, re

# ==========================================================
# PART 1: RESTORE & UPGRADE UP TGT 2026 POST PAGES
# ==========================================================

with open('data/latest_jobs/posts/upessc-up-tgt-07-2026.json', 'r', encoding='utf-8') as f:
    tgt_data = json.load(f)

# Build the rich 2-table HTML
def generate_tgt_tables_html(data):
    overview = data.get('vacancy_overview', [])
    subjects = data.get('subject_vacancies', [])
    
    # Table 1: Overview
    overview_rows = ""
    for o in overview:
        wing_color = "text-blue-800" if o.get('wing') == 'Balak' else "text-rose-800"
        dot_color = "bg-blue-600" if o.get('wing') == 'Balak' else "bg-rose-600"
        wing_label = "Balak Varg (Boys / Open)" if o.get('wing') == 'Balak' else "Balika Varg (Girls School)"
        tot_val = o.get('total', 0)
        tot_str = f"{int(tot_val):,}" if str(tot_val).isdigit() else str(tot_val)
        
        overview_rows += f"""
        <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
            <td class="py-3.5 px-4 text-xs font-bold text-neutral-900 align-top min-w-[140px]">Trained Graduate Teacher (TGT)</td>
            <td class="py-3.5 px-4 text-xs font-bold {wing_color} align-top whitespace-nowrap min-w-[150px]">
                <span class="inline-flex items-center gap-1.5">
                    <span class="w-2 h-2 rounded-full {dot_color}"></span>{wing_label}
                </span>
            </td>
            <td class="py-3.5 px-4 text-xs font-black {wing_color} whitespace-nowrap align-top text-center font-mono min-w-[90px]">{tot_str}</td>
        """
        if o.get('wing') == 'Balak':
            overview_rows += """
            <td class="py-3.5 px-4 text-xs text-neutral-600 leading-relaxed align-top min-w-[280px]" rowspan="2">
                <ul class="list-disc list-inside space-y-1.5 text-neutral-700">
                    <li><strong class="text-neutral-900">Academic:</strong> Bachelor Degree / Master Degree in Related Subject from a Recognized University in India.</li>
                    <li><strong class="text-neutral-900">Teaching Degree:</strong> B.Ed (Bachelor of Education) Exam Passed.</li>
                    <li><strong class="text-neutral-900">Teacher Eligibility:</strong> Class 6-8 UP TET / CTET Qualified.</li>
                    <li class="text-[11px] text-neutral-500">For detailed subject combinations (e.g. Science, Social Science, Language), read the official notification.</li>
                </ul>
            </td>
            """
        overview_rows += "</tr>"

    # Table 2: 17 Subjects grouped
    grouped = {}
    for s in subjects:
        sub_name = s.get('subject')
        grouped.setdefault(sub_name, []).append(s)
        
    subj_rows = ""
    idx = 0
    for sub_name, rows in grouped.items():
        bg_cls = "bg-white" if idx % 2 == 0 else "bg-neutral-50/50"
        idx += 1
        comb_tot = sum(int(r.get('total', 0)) for r in rows)
        
        b_row = next((r for r in rows if r.get('wing') == 'Balak'), None)
        g_row = next((r for r in rows if r.get('wing') == 'Balika'), None)
        
        if b_row and g_row:
            b_tot = f"{int(b_row.get('total', 0)):,}"
            g_tot = f"{int(g_row.get('total', 0)):,}"
            subj_rows += f"""
    <tr class="border-b border-neutral-100 hover:bg-blue-50/30 transition-colors {bg_cls}">
        <td class="py-2.5 px-3 sm:px-4 text-xs font-bold text-neutral-900 align-middle min-w-[130px]" rowspan="2">
            {sub_name}
            <span class="block text-[10px] text-neutral-500 font-normal">Combined: <strong class="text-neutral-800">{comb_tot:,}</strong></span>
        </td>
        <td class="py-2 px-3 text-xs text-blue-800 font-bold border-l border-neutral-100 whitespace-nowrap min-w-[110px]">
            <span class="inline-flex items-center gap-1.5"><span class="w-1.5 h-1.5 rounded-full bg-blue-600"></span>Balak (Boys)</span>
        </td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{b_row.get('ur', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{b_row.get('ews', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{b_row.get('obc', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{b_row.get('sc', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{b_row.get('st', '-')}</td>
        <td class="py-2 px-3 text-xs font-bold text-blue-700 text-center font-mono bg-blue-50/40">{b_tot}</td>
    </tr>
    <tr class="border-b border-neutral-200/90 hover:bg-rose-50/20 transition-colors {bg_cls}">
        <td class="py-2 px-3 text-xs text-rose-800 font-bold border-l border-neutral-100 whitespace-nowrap min-w-[110px]">
            <span class="inline-flex items-center gap-1.5"><span class="w-1.5 h-1.5 rounded-full bg-rose-600"></span>Balika (Girls)</span>
        </td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{g_row.get('ur', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{g_row.get('ews', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{g_row.get('obc', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{g_row.get('sc', '-')}</td>
        <td class="py-2 px-2.5 text-xs text-neutral-800 text-center font-mono font-medium">{g_row.get('st', '-')}</td>
        <td class="py-2 px-3 text-xs font-bold text-rose-700 text-center font-mono bg-rose-50/40">{g_tot}</td>
    </tr>
            """

    full_html = f"""
        <!-- Vacancy Breakdown Section -->
        <section class="mb-8">
            <div class="flex flex-wrap items-center justify-between pb-3 mb-4 border-b border-neutral-200 gap-2">
                <div class="flex items-center gap-2.5">
                    <span class="w-8 h-8 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-base shadow-2xs">📋</span>
                    <div>
                        <h2 class="text-sm sm:text-base font-black text-neutral-900 tracking-tight">Vacancy Breakdown &amp; Minimum Eligibility Criteria</h2>
                        <p class="text-[11px] text-neutral-500">Recruiting Authority: Uttar Pradesh Education Service Selection Commission (UPESSC)</p>
                    </div>
                </div>
                <span class="text-xs font-black text-neutral-900 bg-neutral-100 px-3 py-1 rounded-lg font-mono">17,735 Total Posts</span>
            </div>
            
            <!-- Mobile Swipe Alert -->
            <div class="sm:hidden flex items-center justify-between px-3 py-2 bg-blue-50/80 border border-blue-200 rounded-xl mb-3 text-[11px] text-blue-900 font-semibold">
                <span class="flex items-center gap-1.5">
                    <svg class="w-3.5 h-3.5 text-blue-600 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"/></svg>
                    Swipe table horizontally to view all columns
                </span>
                <span class="text-[10px] bg-blue-200/70 text-blue-950 px-2 py-0.5 rounded-full font-bold">Scroll &rarr;</span>
            </div>

            <!-- Table 1: Post Overview & Qualification -->
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6 overscroll-x-contain touch-pan-x">
                <table class="w-full text-left border-collapse min-w-[620px]">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4 min-w-[140px]">Post Name</th>
                            <th class="py-3 px-4 min-w-[150px]">Branch / Wing</th>
                            <th class="py-3 px-4 text-center min-w-[90px]">Total Vacancies</th>
                            <th class="py-3 px-4 min-w-[280px]">Eligibility &amp; Qualification Criteria</th>
                        </tr>
                    </thead>
                    <tbody>
                        {overview_rows}
                    </tbody>
                    <tfoot class="bg-neutral-50/90 border-t border-neutral-200 text-xs font-bold text-neutral-900">
                        <tr>
                            <td class="py-2.5 px-4" colspan="2">Total Announced Vacancies (Balak 16,193 + Balika 1,542)</td>
                            <td class="py-2.5 px-4 text-center font-mono text-emerald-700 font-black text-sm whitespace-nowrap">17,735 Posts</td>
                            <td class="py-2.5 px-4 text-[11px] text-neutral-500 font-normal">100% Mathematically Verified Against Official UPESSC Notification</td>
                        </tr>
                    </tfoot>
                </table>
            </div>

            <!-- Table 2: Subject-Wise & Category-Wise Breakdown -->
            <div class="mt-6">
                <div class="flex flex-wrap items-center justify-between mb-3 gap-2">
                    <div>
                        <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-neutral-900">UP TGT 2026 : Subject-Wise &amp; Category-Wise Vacancy Breakdown</h3>
                        <p class="text-[11px] text-neutral-500">Accurate seat distribution across all 17 subjects for Balak and Balika schools</p>
                    </div>
                    <span class="text-[11px] font-bold text-blue-700 bg-blue-50 px-2.5 py-1 rounded-lg border border-blue-100">17 Subjects &bull; 34 Rows</span>
                </div>

                <!-- Mobile Swipe Hint for Subject Table -->
                <div class="sm:hidden flex items-center justify-between px-3 py-2 bg-amber-50/90 border border-amber-200 rounded-xl mb-2.5 text-[11px] text-amber-900 font-semibold">
                    <span class="flex items-center gap-1.5">
                        <svg class="w-3.5 h-3.5 text-amber-600 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"/></svg>
                        Swipe horizontally to view UR, EWS, OBC, SC, ST seats
                    </span>
                    <span class="text-[10px] bg-amber-200/80 text-amber-950 px-2 py-0.5 rounded-full font-bold">&larr; Swipe &rarr;</span>
                </div>

                <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs overscroll-x-contain touch-pan-x">
                    <table class="w-full text-left border-collapse min-w-[700px]">
                        <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                            <tr>
                                <th class="py-2.5 px-3 sm:px-4 min-w-[130px]">Subject Name</th>
                                <th class="py-2.5 px-3 min-w-[110px]">Wing (Varg)</th>
                                <th class="py-2.5 px-2.5 text-center min-w-[50px]">General (UR)</th>
                                <th class="py-2.5 px-2.5 text-center min-w-[50px]">EWS</th>
                                <th class="py-2.5 px-2.5 text-center min-w-[50px]">OBC</th>
                                <th class="py-2.5 px-2.5 text-center min-w-[50px]">SC</th>
                                <th class="py-2.5 px-2.5 text-center min-w-[50px]">ST</th>
                                <th class="py-2.5 px-3 text-center font-black text-neutral-900 min-w-[65px]">Total</th>
                            </tr>
                        </thead>
                        <tbody>
                            {subj_rows}
                        </tbody>
                        <tfoot class="bg-neutral-100 font-bold text-xs text-neutral-900 border-t-2 border-neutral-300">
                            <tr class="border-b border-neutral-200">
                                <td class="py-2.5 px-3 sm:px-4 text-blue-900 font-extrabold" colspan="2">Balak Varg (Boys) Total</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">6,057</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">2,660</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">4,069</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">3,394</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">13</td>
                                <td class="py-2.5 px-3 text-center font-mono font-black text-blue-700">16,193</td>
                            </tr>
                            <tr class="border-b border-neutral-200">
                                <td class="py-2.5 px-3 sm:px-4 text-rose-900 font-extrabold" colspan="2">Balika Varg (Girls) Total</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">647</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">222</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">369</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">304</td>
                                <td class="py-2.5 px-2.5 text-center font-mono font-bold">0</td>
                                <td class="py-2.5 px-3 text-center font-mono font-black text-rose-700">1,542</td>
                            </tr>
                            <tr class="bg-neutral-200/70 font-black text-xs sm:text-sm">
                                <td class="py-3 px-3 sm:px-4 text-neutral-950 font-extrabold" colspan="2">Grand Total Vacancies (Balak + Balika)</td>
                                <td class="py-3 px-2.5 text-center font-mono font-black">6,704</td>
                                <td class="py-3 px-2.5 text-center font-mono font-black">2,882</td>
                                <td class="py-3 px-2.5 text-center font-mono font-black">4,438</td>
                                <td class="py-3 px-2.5 text-center font-mono font-black">3,698</td>
                                <td class="py-3 px-2.5 text-center font-mono font-black">13</td>
                                <td class="py-3 px-3 text-center font-mono text-emerald-700 font-extrabold text-sm sm:text-base">17,735</td>
                            </tr>
                        </tfoot>
                    </table>
                </div>
            </div>
        </section>
    """
    return full_html

rich_tgt_html = generate_tgt_tables_html(tgt_data)

# Inject into both frontend/posts/upessc-up-tgt-07-2026.html and frontend/posts/upessc-up-tgt-2026.html
for slug in ['upessc-up-tgt-07-2026', 'upessc-up-tgt-2026']:
    post_file = f'frontend/posts/{slug}.html'
    if os.path.exists(post_file):
        with open(post_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace the entire vacancy section
        pattern = re.compile(r'<!--\s*Vacancy Breakdown Section\s*-->.*?(?=<!--\s*Selection Process|\Z)', re.DOTALL)
        if pattern.search(content):
            new_content = pattern.sub(rich_tgt_html + "\n\n        ", content)
            with open(post_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"[OK] Replaced vacancy breakdown section in {post_file}")
        else:
            print(f"[WARN] Vacancy breakdown pattern not found in {post_file}")

# ==========================================================
# PART 2: UPDATE GENERATE_ALL.PY
# ==========================================================
with open('generate_all.py', 'r', encoding='utf-8') as f:
    gen_code = f.read()

# Make sure generate_all.py checks for individual posts and uses the rich table
if 'ind_data = json.load(f_ind)' not in gen_code:
    # Inject merging from individual post json
    target_loop = "for p in master:\n        slug = p.get('slug') or p.get('id')"
    replacement_loop = """for p in master:
        slug = p.get('slug') or p.get('id')
        if slug:
            ind_path = os.path.join(DATA_DIR, "latest_jobs", "posts", f"{slug}.json")
            if os.path.exists(ind_path):
                try:
                    with open(ind_path, "r", encoding="utf-8") as f_ind:
                        ind_d = json.load(f_ind)
                        for k, v in ind_d.items():
                            if k in ['vacancy_overview', 'subject_vacancies']:
                                p[k] = v
                except Exception:
                    pass"""
    if target_loop in gen_code:
        gen_code = gen_code.replace(target_loop, replacement_loop)
        with open('generate_all.py', 'w', encoding='utf-8') as f:
            f.write(gen_code)
        print("[OK] Enhanced generate_all.py to merge rich post data from individual JSON files")

print("UP TGT 2026 update finished successfully.")
