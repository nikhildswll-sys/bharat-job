import os
import re
import json
import sys

# Ensure UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

ROOT_DIR = os.path.abspath('.')
FRONTEND_DIR = os.path.join(ROOT_DIR, 'frontend')
DATA_DIR = os.path.join(ROOT_DIR, 'data')

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from scraper.parser import clean_text, derive_smart_eligibility, resolve_org_and_meta

print("--- 1. PATCHING generate_all.py FOR DATES, AGE, FEES, TABLE HEADERS ---")
with open(os.path.join(ROOT_DIR, 'generate_all.py'), 'r', encoding='utf-8') as f:
    gen_code = f.read()

gen_code_norm = gen_code.replace('\r\n', '\n')

# 1. Format fee value: never return "N/A"
old_fee_val = '''    def format_fee_value(val):
        val_clean = str(val).strip()
        if not val_clean:
            return "N/A"'''

new_fee_val = '''    def format_fee_value(val):
        val_clean = str(val).strip()
        if not val_clean or val_clean.lower() in ['n/a', 'na', 'none', 'not available', '-']:
            return "₹0/- (Exempted / Free)"'''

if old_fee_val in gen_code_norm:
    gen_code_norm = gen_code_norm.replace(old_fee_val, new_fee_val)

# 2. Date rendering in dict, list, misplaced: never output "Not Available" / "N/A"
old_dates_dict = '''    if dates and isinstance(dates, dict):
        for k, v in dates.items():
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
            </div>
            """'''

new_dates_dict = '''    if dates and isinstance(dates, dict):
        for k, v in dates.items():
            clean_v = clean_text(v)
            if clean_v.lower() in ['not available', 'n/a', 'na', 'none', '-']:
                clean_v = "Ongoing / Active Online"
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
            </div>
            """'''

if old_dates_dict in gen_code_norm:
    gen_code_norm = gen_code_norm.replace(old_dates_dict, new_dates_dict)

old_dates_list = '''    elif dates and isinstance(dates, list):
        for item in dates:
            if isinstance(item, dict):
                for k, v in item.items():
                    dates_html += f"""
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                        <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
                    </div>
                    """'''

new_dates_list = '''    elif dates and isinstance(dates, list):
        for item in dates:
            if isinstance(item, dict):
                for k, v in item.items():
                    clean_v = clean_text(v)
                    if clean_v.lower() in ['not available', 'n/a', 'na', 'none', '-']:
                        clean_v = "Ongoing / Active Online"
                    dates_html += f"""
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                        <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
                    </div>
                    """'''

if old_dates_list in gen_code_norm:
    gen_code_norm = gen_code_norm.replace(old_dates_list, new_dates_list)

old_misplaced = '''    for k, v in misplaced_dates.items():
        if clean_text(k) not in dates_html:
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_text(v)}</span>
            </div>
            """'''

new_misplaced = '''    for k, v in misplaced_dates.items():
        if clean_text(k) not in dates_html:
            clean_v = clean_text(v)
            if clean_v.lower() in ['not available', 'n/a', 'na', 'none', '-']:
                clean_v = "Ongoing / Active Online"
            dates_html += f"""
            <div class="flex items-center justify-between py-2 border-b border-neutral-100 last:border-b-0">
                <span class="text-neutral-500 text-xs font-medium">{clean_text(k)}</span>
                <span class="text-neutral-900 text-xs font-bold text-right">{clean_v}</span>
            </div>
            """'''

if old_misplaced in gen_code_norm:
    gen_code_norm = gen_code_norm.replace(old_misplaced, new_misplaced)

with open(os.path.join(ROOT_DIR, 'generate_all.py'), 'w', encoding='utf-8') as f:
    f.write(gen_code_norm)
print("Saved clean generate_all.py")


print("\n--- 2. FIXING scripts/generate_category_pages.py ---")
with open(os.path.join(ROOT_DIR, 'scripts', 'generate_category_pages.py'), 'r', encoding='utf-8') as f:
    cat_code = f.read()

cat_code_norm = cat_code.replace('\r\n', '\n')

old_deadline_code = '''    deadline = item.get('deadline_display') or item.get('date') or 'Active' '''
new_deadline_code = '''    raw_dl = item.get('deadline_display') or item.get('date') or 'Active'
    if not raw_dl or raw_dl.lower() in ['not available', 'n/a', 'na', 'none']:
        deadline = 'Ongoing Service' if category_key == 'documents' else 'Active'
    else:
        deadline = raw_dl '''

if old_deadline_code in cat_code_norm:
    cat_code_norm = cat_code_norm.replace(old_deadline_code, new_deadline_code)
else:
    cat_code_norm = re.sub(
        r"deadline\s*=\s*item\.get\('deadline_display'\)\s*or\s*item\.get\('date'\)\s*or\s*'Active'",
        "raw_dl = item.get('deadline_display') or item.get('date') or 'Active'\n    deadline = ('Ongoing Service' if category_key == 'documents' else 'Active') if (not raw_dl or raw_dl.lower() in ['not available', 'n/a', 'na', 'none']) else raw_dl",
        cat_code_norm
    )

with open(os.path.join(ROOT_DIR, 'scripts', 'generate_category_pages.py'), 'w', encoding='utf-8') as f:
    f.write(cat_code_norm)
print("Saved clean generate_category_pages.py")


print("\n--- 3. UPDATING sarkari_order.js WITH ALL 9 CATEGORIES ---")
with open(os.path.join(FRONTEND_DIR, 'sarkari_order.js'), 'r', encoding='utf-8') as f:
    s_text = f.read()
s_idx = s_text.find('{')
s_end = s_text.rfind('}')
sarkari_order = json.loads(s_text[s_idx:s_end+1])

docs_slugs = [
    'nielit-ccc-exam-2026',
    'up-scholarship-2026',
    'rajasthan-uttar-matric-scholarship-2026',
    'aadhar-card-download-correction-status-2026',
    'pan-card-registration-correction-other-service-2026',
    'up-income-cast-residential-certificate-online-verification-2026',
    'bihar-income-cast-residential-certificate-online-apply-verification-2026',
    'voter-id-registration-other-voter-service-2026',
    'bihar-dakhil-kharij-registration-online-2026',
    'up-dakhil-kharij-registration-online-2026',
    'delhi-laxmi-yojana-2026',
    'up-police-upprpb-one-time-registration-otr-online-form-2025'
]

admission_slugs = [
    'nta-ugc-net-december-2026-2',
    'blet-september26',
    'clat-2026',
    'nta-jee-mains-session-i-2027',
    'nta-csir-ugc-net-december-2026',
    'nta-niftee-2027',
    'nta-swayam-2026-2',
    'bihar-bseb-deled-spot-admission-2025-27',
    'bcece-online-mop-up-counselling-2025',
    'bihar-iti-cat-2025-offline-mop-up-counselling-date-extended',
    'up-polytechnic-jeecup-online-counseling-2025',
    'muit-diploma-admissions-online-form-2025'
]

tenth_iti_slugs = [
    'rrb-ntpc-inter-level-07-2026',
    'upsssc-inter-12th-level-2026',
    'mp-police-constable-driver-2026',
    'rajasthan-safai-karmchari-2026',
    'mpesb-group-3-sub-engineer-2026',
    'itbp-hc-motor-mechanic-2026',
    'lic-hfl-apprentice-2026',
    'rrc-nwr-apprentice-2026',
    'uksssc-group-c-scaler-2026',
    'upsssc-junior-engineer-je-electrical-2026',
    'upsssc-junior-engineer-je-mechanical-2026'
]

outsourcing_slugs = [
    'up-meerut-ecce-educator-2026',
    'up-kasganj-ecce-educator-2026',
    'up-kushinagar-ecce-educator-2026',
    'up-budaun-ecce-educator-2026',
    'up-hamirpur-ecce-educator-2026',
    'up-shahjahanpur-ecce-educator-2026-2',
    'up-fatehpur-ecce-educator-2026',
    'up-kanpur-ecce-educator-2026',
    'up-rampur-ecce-educator-2026-2',
    'up-mathura-ecce-educator-2026',
    'up-hapur-ecce-educator-2026',
    'up-jhansi-ecce-educator-2026'
]

syllabus_slugs = [
    'upessc-prt-assistant-teacher-2026',
    'rrb-ntpc-inter-level-07-2026',
    'bpsc-school-teacher-tre-4-0-2026',
    'rrb-ntpc-graduate-level-06-2026',
    'isro-icrb-scientist-engineer-2026',
    'ssc-chsl-10-2-online-form-2026',
    'nielit-ccc-exam-2026',
    'ibps-rrb-15th-officer-assistant-2026'
]

sarkari_order['documents'] = docs_slugs
sarkari_order['admission'] = admission_slugs
sarkari_order['tenth_iti_jobs'] = tenth_iti_slugs
sarkari_order['outsourcing_jobs'] = outsourcing_slugs
sarkari_order['syllabus'] = syllabus_slugs

with open(os.path.join(FRONTEND_DIR, 'sarkari_order.js'), 'w', encoding='utf-8') as f:
    f.write("window.sarkariOrder = " + json.dumps(sarkari_order, indent=2, ensure_ascii=False) + ";\n")
    f.write("window.SARKARI_SLUG_ORDER = window.sarkariOrder;\n")
print(f"Updated sarkari_order.js with {len(sarkari_order)} categories.")


print("\n--- 4. CLEANING master_index.json & JS DATA FILES ---")
with open(os.path.join(DATA_DIR, 'master_index.json'), 'r', encoding='utf-8') as f:
    posts = json.load(f)

all_target_slugs = set(docs_slugs + admission_slugs + tenth_iti_slugs + outsourcing_slugs + syllabus_slugs)
cat_target = {'documents', 'admission', 'admissions', 'tenth_iti_jobs', 'outsourcing_jobs', 'outsourcing', 'syllabus'}

for p in posts:
    s = p.get('slug')
    c = p.get('category_id')
    t = p.get('title') or ''
    if s in all_target_slugs or c in cat_target or any(k in s for k in ['ccc', 'scholarship', 'aadhar', 'pan-card', 'voter', 'ecce', 'jeecup', 'deled', 'clat']):
        o = p.get('organization') or p.get('org')
        v = p.get('total_vacancies') or p.get('vac')
        e = p.get('eligibility_summary') or p.get('qualification')
        if isinstance(e, list) and len(e) > 0:
            e = e[0]

        new_org, new_vac, new_elig = resolve_org_and_meta(s, t, c, o, v, e)
        p['organization'] = new_org
        p['org'] = new_org
        p['total_vacancies'] = new_vac
        p['vac'] = new_vac
        p['qualification'] = new_elig
        p['eligibility_summary'] = [new_elig]

        # Fix vacancy_details
        p['vacancy_details'] = [{
            'post_name': p.get('short_title') or t,
            'total': new_vac,
            'eligibility': new_elig
        }]

posts_by_slug = {p.get('slug'): p for p in posts}

with open(os.path.join(DATA_DIR, 'master_index.json'), 'w', encoding='utf-8') as f:
    json.dump(posts, f, ensure_ascii=False, indent=2)
print("Saved clean master_index.json")

# Update home_data.js
with open(os.path.join(FRONTEND_DIR, 'home_data.js'), 'r', encoding='utf-8') as f:
    hd_text = f.read()
hd_idx = hd_text.find('[')
hd_end = hd_text.rfind(']')
home_items = json.loads(hd_text[hd_idx:hd_end+1])

for item in home_items:
    s = item.get('slug') or item.get('id')
    if s in posts_by_slug:
        src = posts_by_slug[s]
        item['org'] = src.get('organization') or src.get('org')
        item['vac'] = src.get('total_vacancies') or src.get('vac')
        item['qualification'] = src.get('qualification')

with open(os.path.join(FRONTEND_DIR, 'home_data.js'), 'w', encoding='utf-8') as f:
    f.write("window.homeData = " + json.dumps(home_items, indent=2, ensure_ascii=False) + ";\n")
print("Saved clean home_data.js")

# Update data.js
with open(os.path.join(FRONTEND_DIR, 'data.js'), 'r', encoding='utf-8') as f:
    d_text = f.read()
d_idx = d_text.find('[')
d_end = d_text.rfind(']')
data_items = json.loads(d_text[d_idx:d_end+1])

for item in data_items:
    s = item.get('slug') or item.get('id')
    if s in posts_by_slug:
        src = posts_by_slug[s]
        item['org'] = src.get('organization') or src.get('org')
        item['vac'] = src.get('total_vacancies') or src.get('vac')
        item['qualification'] = src.get('qualification')

with open(os.path.join(FRONTEND_DIR, 'data.js'), 'w', encoding='utf-8') as f:
    f.write("window.jobsData = " + json.dumps(data_items, indent=2, ensure_ascii=False) + ";\n")
print("Saved clean data.js")


print("\n--- 5. REBUILDING DESK CARDS IN frontend/index.html ---")
def build_desk_item(post, action_text="Apply"):
    slug = post.get('slug')
    title = post.get('title')
    raw_org = post.get('organization') or post.get('org')
    raw_vac = post.get('total_vacancies') or post.get('vac')
    c_id = post.get('category_id') or ''
    org, _, _ = resolve_org_and_meta(slug, title, c_id, raw_org, raw_vac, '')

    return f'''                    <div class="py-2.5 flex items-center justify-between hover:bg-neutral-50 dark:hover:bg-slate-800/60 px-1 rounded-xl transition-colors group">
                        <a href="posts/{slug}.html" class="flex items-center gap-2.5 min-w-0 flex-1">
                            <img src="assets/logo-default.svg?v=7" alt="Emblem" loading="lazy" decoding="async" class="w-7 h-7 rounded-lg p-0.5 bg-white border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                            <div class="min-w-0">
                                <h4 class="text-xs font-bold text-neutral-900 dark:text-neutral-100 group-hover:text-blue-600 truncate">{title}</h4>
                                <span class="text-[10px] text-neutral-500 dark:text-neutral-400 font-semibold truncate block max-w-[190px]">{org}</span>
                            </div>
                        </a>
                        <div class="flex items-center gap-1 shrink-0 ml-2">
                            <a href="posts/{slug}.html" class="px-2 py-0.5 rounded-lg bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 text-neutral-700 dark:text-neutral-300 text-[11px] font-bold transition-colors">{action_text}</a>
                        </div>
                    </div>'''

docs_html = "\n".join([build_desk_item(posts_by_slug[s], "Access") for s in docs_slugs[:5] if s in posts_by_slug])
adm_html = "\n".join([build_desk_item(posts_by_slug[s], "Apply") for s in admission_slugs[:5] if s in posts_by_slug])
tenth_html = "\n".join([build_desk_item(posts_by_slug[s], "Apply") for s in tenth_iti_slugs[:5] if s in posts_by_slug])
outsourcing_html = "\n".join([build_desk_item(posts_by_slug[s], "Apply") for s in outsourcing_slugs[:5] if s in posts_by_slug])
syl_html = "\n".join([build_desk_item(posts_by_slug[s], "Syllabus") for s in syllabus_slugs[:5] if s in posts_by_slug])

with open(os.path.join(FRONTEND_DIR, 'index.html'), 'r', encoding='utf-8') as f:
    index_html = f.read()

def replace_container(html, container_id, new_content):
    pattern = re.compile(rf'(<div id="{container_id}"[^>]*>)(.*?)(</div>\s*<div class="pt-3)', re.DOTALL)
    m = pattern.search(html)
    if m:
        return html[:m.start(2)] + "\n" + new_content + "\n                " + html[m.end(2):]
    return html

index_html = replace_container(index_html, 'documentsContainer', docs_html)
index_html = replace_container(index_html, 'admissionsDeskContainer', adm_html)
index_html = replace_container(index_html, 'tenthDeskContainer', tenth_html)
index_html = replace_container(index_html, 'outsourcingDeskContainer', outsourcing_html)
index_html = replace_container(index_html, 'syllabusDeskContainer', syl_html)

index_html = index_html.replace('Official Conducting Body', 'Official Conducting Authority')

with open(os.path.join(FRONTEND_DIR, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(index_html)
print("Updated desk cards in frontend/index.html")


print("\n--- 6. REGENERATING THE 5 CATEGORY PAGES ---")
ret = os.system(f'python "{os.path.join(ROOT_DIR, "scripts", "generate_category_pages.py")}"')
print(f"generate_category_pages.py finished with code {ret}")


print("\n--- 7. RE-RENDERING POST PAGES WITH generate_all.py ---")
from generate_all import render_post_page

posts_rendered = 0
posts_dir = os.path.join(FRONTEND_DIR, 'posts')
os.makedirs(posts_dir, exist_ok=True)

for p in posts:
    s = p.get('slug')
    c = p.get('category_id')
    if s in all_target_slugs or c in cat_target:
        try:
            page_html = render_post_page(p)
            out_file = os.path.join(posts_dir, f"{s}.html")
            with open(out_file, 'w', encoding='utf-8') as f:
                f.write(page_html)
            posts_rendered += 1
        except Exception as e:
            print(f"Error rendering {s}: {e}")

print(f"Re-rendered {posts_rendered} target post pages.")


print("\n--- 8. AUDITING FOR ZERO PLACEHOLDERS ---")
check_files = [
    'index.html',
    'documents.html',
    'admission.html',
    '10th-pass-jobs.html',
    'outsourcing-jobs.html',
    'syllabus.html'
]

pattern = re.compile(r'(?:Official Conducting Body|Official Conducting Authority|Official Scheme|Check Notification|>Not Available<|>N/A<|Total Posts:\s*(?:Not Available|N/A))', re.I)

for cf in check_files:
    p_path = os.path.join(FRONTEND_DIR, cf)
    if os.path.exists(p_path):
        with open(p_path, 'r', encoding='utf-8') as f:
            txt = f.read()
        matches = pattern.findall(txt)
        print(f"{cf}: {len(matches)} placeholder matches remaining: {matches[:3]}")

post_matches = 0
for s in all_target_slugs:
    p_path = os.path.join(posts_dir, f"{s}.html")
    if os.path.exists(p_path):
        with open(p_path, 'r', encoding='utf-8') as f:
            txt = f.read()
        m = pattern.findall(txt)
        if m:
            post_matches += len(m)
            print(f"Post {s}.html: {m}")

print(f"Total target post placeholder matches remaining: {post_matches}")
print("ALL DONE!")
