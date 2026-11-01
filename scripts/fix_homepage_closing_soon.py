import os
import json
import re
from datetime import datetime

BASE_DIR = os.path.abspath('.')
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')
DATA_DIR = os.path.join(BASE_DIR, 'data')

print("Starting fix for Homepage Closing Soon widget...")

months = {
    'jan': 1, 'january': 1, 'feb': 2, 'february': 2, 'mar': 3, 'march': 3,
    'apr': 4, 'april': 4, 'may': 5, 'june': 6, 'jun': 6, 'july': 7, 'jul': 7,
    'aug': 8, 'august': 8, 'sep': 9, 'september': 9, 'oct': 10, 'october': 10,
    'nov': 11, 'november': 11, 'dec': 12, 'december': 12
}

def extract_deadline(p):
    imp = p.get('important_dates') or {}
    raw_date = None
    for k, v in imp.items():
        kl = k.lower()
        if 'last date' in kl and ('apply' in kl or 'online' in kl or 'form' in kl or 'registration' in kl):
            raw_date = v
            break
    if not raw_date:
        for k, v in imp.items():
            if 'last date' in k.lower():
                raw_date = v
                break
    if not raw_date:
        raw_date = p.get('last_date')

    if not raw_date:
        return None, None

    clean = re.sub(r'\(.*?\)|extended|available soon|notify later', '', str(raw_date), flags=re.I).strip()
    m1 = re.search(r'(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', clean)
    if m1:
        d = int(m1.group(1))
        mon_str = m1.group(2).lower()
        y = int(m1.group(3))
        if mon_str in months:
            m = months[mon_str]
            return f'{y:04d}-{m:02d}-{d:02d}', str(raw_date)

    m2 = re.search(r'(\d{1,2})[\/\.-](\d{1,2})[\/\.-](\d{4})', clean)
    if m2:
        d = int(m2.group(1))
        m = int(m2.group(2))
        y = int(m2.group(3))
        return f'{y:04d}-{m:02d}-{d:02d}', str(raw_date)

    return None, str(raw_date)

# 1. Update master_index.json
master_index_path = os.path.join(DATA_DIR, 'master_index.json')
with open(master_index_path, 'r', encoding='utf-8') as f:
    master = json.load(f)

updated_count = 0
for p in master:
    if not p.get('deadline'):
        d_iso, d_disp = extract_deadline(p)
        if d_iso:
            p['deadline'] = d_iso
            p['deadline_display'] = d_disp
            updated_count += 1

print(f"[OK] Added deadlines to {updated_count} posts in master_index.")
with open(master_index_path, 'w', encoding='utf-8') as f:
    json.dump(master, f, ensure_ascii=False, indent=2)

# 2. Update home_data.js
home_data_path = os.path.join(FRONTEND_DIR, 'home_data.js')
with open(home_data_path, 'r', encoding='utf-8') as f:
    c = f.read()
idx = c.find('[')
end_idx = c.rfind(']')
home_jobs = json.loads(c[idx:end_idx+1])

master_map = {p.get('slug') or p.get('id'): p for p in master}
for hj in home_jobs:
    s = hj.get('slug') or hj.get('id')
    if s in master_map:
        mp = master_map[s]
        if mp.get('deadline'):
            hj['deadline'] = mp['deadline']
            hj['deadline_display'] = mp.get('deadline_display')
        if mp.get('important_dates'):
            hj['important_dates'] = mp['important_dates']

with open(home_data_path, 'w', encoding='utf-8') as f:
    f.write("// RozgarOne Home Feed - Live 1-to-1 Synced from SarkariResult\n")
    f.write("window.BHARAT_HOME_JOBS = " + json.dumps(home_jobs, separators=(',', ':'), ensure_ascii=False) + ";\n")
print(f"[OK] Updated home_data.js with deadlines.")

# 3. Regenerate closing_data.js
today = datetime.now().date()
print(f"Reference date today: {today}")

closing_list = []
for p in master:
    d_str = p.get('deadline')
    if not d_str:
        continue
    try:
        d = datetime.strptime(d_str, '%Y-%m-%d').date()
        diff = (d - today).days
        if diff >= 0:
            closing_list.append({
                "job": {
                    "id": p.get('slug') or p.get('id'),
                    "slug": p.get('slug') or p.get('id'),
                    "title": p.get('title') or p.get('short_title') or 'Government Recruitment',
                    "org": p.get('organization') or p.get('org') or 'Official Body',
                    "cat": p.get('category_id') or p.get('cat') or 'latest_jobs',
                    "vac": p.get('total_vacancies') or p.get('vac') or 'Check Vacancies',
                    "qualification": p.get('qualification'),
                    "apply_url": p.get('apply_url') or p.get('apply_online') or f"posts/{p.get('slug') or p.get('id')}.html",
                    "status": p.get('status') or 'Application Open'
                },
                "diffDays": diff,
                "deadlineStr": d_str,
                "deadlineDisplay": p.get('deadline_display') or p.get('date') or d_str
            })
    except Exception:
        pass

closing_list.sort(key=lambda x: x['diffDays'])
print(f"[OK] Found {len(closing_list)} active closing notices.")

closing_js_path = os.path.join(FRONTEND_DIR, 'closing_data.js')
with open(closing_js_path, 'w', encoding='utf-8') as f:
    f.write("// Pre-computed Closing Soon Feed\n")
    f.write("window.CLOSING_SOON_JOBS = " + json.dumps(closing_list, ensure_ascii=False) + ";\n")

# 4. Generate Pre-rendered HTML for the top 4 closing soon items
top_closing = closing_list[:4]
closing_html_items = []

for item in top_closing:
    j = item['job']
    diff = item.get('diffDays', 0)
    slug = j.get('id') or j.get('slug')
    title = j.get('title') or 'Government Recruitment'
    short_title = title
    for pat in [r'Recruitment\s*20\d\d.*', r'Apply Online.*', r'for\s*\d+\s*Post.*', r':.*']:
        short_title = re.sub(pat, '', short_title, flags=re.I).strip()
    if len(short_title) > 28:
        short_title = short_title[:26] + '...'
    date_display = item.get('deadlineDisplay') or item.get('deadlineStr') or 'Closing Soon'

    if diff == 0:
        days_text = '🚨 Last Day Today!'
        badge_color = 'bg-rose-100 text-rose-800 border-rose-300 animate-pulse'
    elif diff == 1:
        days_text = '🔥 1 Day Left'
        badge_color = 'bg-rose-50 text-rose-700 border-rose-200'
    else:
        days_text = f'⏳ {diff} Days Left'
        badge_color = 'bg-rose-50 text-rose-700 border-rose-200' if diff <= 3 else 'bg-amber-50 text-amber-700 border-amber-200'

    closing_html_items.append(f'''    <a href="posts/{slug}.html" class="py-2 sm:py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded transition-colors group" title="{title}">
        <div class="flex items-center gap-1.5 sm:gap-2 min-w-0 pr-2">
            <svg class="w-3.5 h-3.5 text-rose-500 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            <span class="truncate text-xs font-semibold text-neutral-800 dark:text-neutral-200 group-hover:text-rose-600 transition-colors">{short_title}</span>
        </div>
        <div class="flex items-center gap-1.5 shrink-0">
            <span class="text-[10px] text-neutral-400 font-mono hidden sm:inline">{date_display}</span>
            <span class="text-[10px] font-black px-2 py-0.5 rounded-full border shadow-2xs whitespace-nowrap {badge_color}">{days_text}</span>
        </div>
    </a>''')

pre_rendered_closing_html = '\n'.join(closing_html_items)

# 5. Patch frontend/index.html to include pre-rendered cards inside #closingSoonContainer
index_path = os.path.join(FRONTEND_DIR, 'index.html')
with open(index_path, 'r', encoding='utf-8') as f:
    idx_content = f.read()

# Replace inner content of closingSoonContainer
closing_cont_pattern = r'(<div[^>]*id="closingSoonContainer"[^>]*>)(.*?)(</div>\s*</div>\s*</div>\s*<!-- Live Weather)'
new_closing_block = r'\1\n' + pre_rendered_closing_html + r'\n\3'

idx_content = re.sub(closing_cont_pattern, new_closing_block, idx_content, flags=re.DOTALL)

# Add closing_data.js script tag to index.html if not already present
if 'closing_data.js' not in idx_content:
    idx_content = idx_content.replace(
        '<script src="home_data.js',
        '<script src="closing_data.js?v=20261101_LIVE"></script>\n<script src="home_data.js'
    )
    print("[OK] Added closing_data.js script to index.html.")

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(idx_content)

print("[OK] frontend/index.html updated with pre-rendered Closing Soon cards.")

# 6. Update frontend/app.js to prioritize window.CLOSING_SOON_JOBS and never wipe out pre-rendered cards
app_path = os.path.join(FRONTEND_DIR, 'app.js')
with open(app_path, 'r', encoding='utf-8') as f:
    app_content = f.read()

# Update renderClosingSoon in app.js
render_closing_target = '''    function renderClosingSoon(items) {
        const container = document.getElementById('closingSoonContainer');
        if (!container) return;'''

render_closing_replacement = '''    function renderClosingSoon(items) {
        const container = document.getElementById('closingSoonContainer');
        if (!container) return;

        // Priority 1: Use pre-computed verified closing notices if available
        if (window.CLOSING_SOON_JOBS && Array.isArray(window.CLOSING_SOON_JOBS) && window.CLOSING_SOON_JOBS.length > 0) {
            const displayList = window.CLOSING_SOON_JOBS.slice(0, 4);
            container.innerHTML = displayList.map(({ job: j, diffDays, deadlineDisplay }) => {
                let title = j.title || 'Government Recruitment';
                let shortTitle = title.replace(/Recruitment\\s*20\\d\\d.*/i, '')
                                     .replace(/Apply Online.*/i, '')
                                     .replace(/for\\s*\\d+\\s*Post.*/i, '')
                                     .replace(/:.*/, '')
                                     .trim();
                if (shortTitle.length > 28) shortTitle = shortTitle.slice(0, 26) + '...';
                let dateDisplay = deadlineDisplay || j.deadline_display || j.date || 'Closing Soon';

                let daysText = '';
                let badgeColor = '';
                if (diffDays === 0) {
                    daysText = '🚨 Last Day Today!';
                    badgeColor = 'bg-rose-100 text-rose-800 border-rose-300 animate-pulse';
                } else if (diffDays === 1) {
                    daysText = '🔥 1 Day Left';
                    badgeColor = 'bg-rose-50 text-rose-700 border-rose-200';
                } else {
                    daysText = `⏳ ${diffDays} Days Left`;
                    badgeColor = diffDays <= 3 
                        ? 'bg-rose-50 text-rose-700 border-rose-200' 
                        : 'bg-amber-50 text-amber-700 border-amber-200';
                }

                return `
                <a href="posts/${j.id || j.slug}.html" class="py-2 sm:py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded transition-colors group" title="${escapeHTML(j.title)}">
                    <div class="flex items-center gap-1.5 sm:gap-2 min-w-0 pr-2">
                        <svg class="w-3.5 h-3.5 text-rose-500 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                        <span class="truncate text-xs font-semibold text-neutral-800 dark:text-neutral-200 group-hover:text-rose-600 transition-colors">${escapeHTML(shortTitle)}</span>
                    </div>
                    <div class="flex items-center gap-1.5 shrink-0">
                        <span class="text-[10px] text-neutral-400 font-mono hidden sm:inline">${escapeHTML(dateDisplay)}</span>
                        <span class="text-[10px] font-black px-2 py-0.5 rounded-full border shadow-2xs whitespace-nowrap ${badgeColor}">${daysText}</span>
                    </div>
                </a>
                `;
            }).join('');
            return;
        }'''

if render_closing_target in app_content:
    app_content = app_content.replace(render_closing_target, render_closing_replacement)
    with open(app_path, 'w', encoding='utf-8') as f:
        f.write(app_content)
    print("[OK] Updated renderClosingSoon in frontend/app.js.")
else:
    print("[!] Target renderClosingSoon not found in app.js")

# Also do not overwrite if container already has children
no_active_old = '''        if (displayList.length === 0) {
            container.innerHTML = '<div class="py-4 text-center text-xs text-neutral-400">No active applications closing in the next 7 days.</div>';
            return;
        }'''

no_active_new = '''        if (displayList.length === 0) {
            if (!container.children || container.children.length === 0) {
                container.innerHTML = '<div class="py-4 text-center text-xs text-neutral-400">No active applications closing in the next 7 days.</div>';
            }
            return;
        }'''

if no_active_old in app_content:
    app_content = app_content.replace(no_active_old, no_active_new)
    with open(app_path, 'w', encoding='utf-8') as f:
        f.write(app_content)
    print("[OK] Guarded against overwriting pre-rendered cards in app.js.")

print("\nFix applied successfully!")
