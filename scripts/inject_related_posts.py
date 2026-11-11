"""
Injects Related Notifications / Opportunities section into all Post Pages.
For example:
- If current post is RRB / Railway -> shows top related RRB / Railway recruitments, admit cards & results.
- If SSC -> shows top related SSC recruitments, admit cards & results.
- If UPSC -> shows top related UPSC notifications.
- If Banking / IBPS -> shows top related Banking opportunities.
- If Police / Defence -> shows top related Defence/Police opportunities.
- If Teaching / TET -> shows top related Teaching opportunities.
- If Medical / Healthcare -> shows top related Medical opportunities.
"""

import os
import re
import json
import time

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")
MASTER_INDEX_FILE = os.path.join(DATA_DIR, "master_index.json")

def detect_domain(job):
    title = (job.get('title') or '').lower()
    org = (job.get('org') or '').lower()
    slug = (job.get('slug') or job.get('id') or '').lower()
    full = f" {title} {org} {slug} "
    
    # 1. Banking & Finance
    if any(k in full for k in ['ibps', ' sbi ', 'sbi-', 'state bank', ' rbi ', 'reserve bank', 'nabard', 'bank of baroda', ' pnb ', 'canara', 'bank apprentice', 'banking']):
        return 'banking', 'Banking & Insurance Sector', '🏛️', 'border-amber-200 bg-amber-50 text-amber-800'

    # 2. Railway / RRB (exclude banking ibps-rrb)
    if 'ibps' not in full and (re.search(r'\b(rrb|railway|rrc)\b', full) or any(k in full for k in ['ntpc 10+2', 'railway recruitment', 'loco pilot', ' alp ', 'rpf constable', 'rpf si', 'railway apprentice'])):
        return 'railway', 'Railway Recruitment Board (RRB)', '🚆', 'border-blue-200 bg-blue-50 text-blue-800'

    # 3. State Boards & Commissions (MUST be before Central SSC)
    if 'upsssc' in full:
        return 'upsssc', 'UPSSSC (Uttar Pradesh)', '📝', 'border-orange-200 bg-orange-50 text-orange-800'
    if 'upessc' in full:
        return 'upessc', 'UP Education Services (UPESSC)', '📚', 'border-yellow-200 bg-yellow-50 text-yellow-800'
    if 'uppsc' in full:
        return 'uppsc', 'UPPSC (Uttar Pradesh Public Service)', '🏛️', 'border-rose-200 bg-rose-50 text-rose-800'
    if 'bpsc' in full:
        return 'bpsc', 'BPSC (Bihar Public Service)', '🏢', 'border-emerald-200 bg-emerald-50 text-emerald-800'
    if 'dsssb' in full:
        return 'dsssb', 'DSSSB (Delhi Subordinate Services)', '🏢', 'border-teal-200 bg-teal-50 text-teal-800'
    if re.search(r'\b(rpsc|rajasthan)\b', full):
        return 'rajasthan', 'Rajasthan Govt & RPSC', '🏛️', 'border-amber-200 bg-amber-50 text-amber-800'
    if re.search(r'\b(mppsc|mpesb)\b', full) or 'mp esb' in full:
        return 'mp', 'Madhya Pradesh (MPPSC / MPESB)', '🏛️', 'border-cyan-200 bg-cyan-50 text-cyan-800'
    if re.search(r'\b(hssc|hpsc)\b', full) or 'haryana' in full:
        return 'haryana', 'Haryana Govt (HSSC / HPSC)', '🏛️', 'border-lime-200 bg-lime-50 text-lime-800'
    if re.search(r'\b(ukpsc|uksssc)\b', full) or 'uttarakhand' in full:
        return 'ukpsc', 'Uttarakhand (UKPSC / UKSSSC)', '🏛️', 'border-sky-200 bg-sky-50 text-sky-800'

    # 4. Central SSC (Staff Selection Commission)
    if not any(k in full for k in ['upsssc', 'upessc', 'hssc', 'bssc', 'ossc', 'uksssc', 'jssc', 'afms', 'short service commission']):
        if re.search(r'\bssc\b', full) or 'staff selection commission' in full or any(k in full for k in ['cgl', 'chsl', 'ssc gd', 'ssc mts', 'ssc cpo', 'ssc je', 'selection post']):
            return 'ssc', 'Staff Selection Commission (SSC)', '📋', 'border-indigo-200 bg-indigo-50 text-indigo-800'

    # 5. UPSC
    if re.search(r'\bupsc\b', full) or 'union public service' in full or any(k in full for k in ['civil services ias', 'ias / ifs', 'nda / na', 'combined defence services cds', 'upsc epfo', 'engineering services ese']):
        return 'upsc', 'Union Public Service Commission (UPSC)', '🏛️', 'border-purple-200 bg-purple-50 text-purple-800'

    # 6. Police & Paramilitary
    if any(k in full for k in ['police', 'constable', 'sub inspector', 'daroga', ' si ']):
        return 'police', 'Police & State Law Enforcement', '👮', 'border-blue-200 bg-blue-50 text-blue-800'

    # 7. Defence & Armed Forces
    if any(k in full for k in ['army', 'navy', 'air force', 'airforce', 'agniveer', 'crpf', 'cisf', 'bsf', 'itbp', 'ssb', 'afcat', 'coast guard', 'territorial army', 'defence', 'afms']):
        return 'defence', 'Defence & Armed Forces', '🎖️', 'border-red-200 bg-red-50 text-red-800'

    # 8. Teaching & Education
    if any(k in full for k in ['tet', 'ctet', 'kvs', 'nvs', 'teacher', 'teaching', 'prt', 'tgt', 'pgt', 'emrs', 'ugc net', 'assistant professor', 'shikshak', 'headmaster']):
        return 'teaching', 'Teaching & Faculty Opportunities', '📚', 'border-yellow-200 bg-yellow-50 text-yellow-800'

    # 9. Medical & Healthcare
    if any(k in full for k in ['medical', 'aiims', 'nursing', 'cho', 'neet', 'pgimer', 'hospital', 'doctor', 'staff nurse', 'pharmacist', 'lab technician', 'health']):
        return 'medical', 'Medical & Healthcare Sector', '🏥', 'border-rose-200 bg-rose-50 text-rose-800'

    # 10. Engineering & PSU
    if any(k in full for k in ['isro', 'drdo', 'barc', 'bhel', 'iocl', 'ongc', 'ntpc', 'gate', 'sail', 'gail', 'powergrid', 'coal india', 'engineer', 'apprentice']):
        return 'engineering', 'Engineering & PSU Sector', '⚙️', 'border-stone-200 bg-stone-50 text-stone-800'

    # 11. Courts & Judiciary
    if any(k in full for k in ['high court', 'district court', 'judiciary', 'advocate', 'judge', 'clerk typist court']):
        return 'judiciary', 'Courts & Judiciary Services', '⚖️', 'border-slate-200 bg-slate-50 text-slate-800'

    # 12. Specific Org fallback
    clean_org = (job.get('org') or '').strip()
    if clean_org and len(clean_org) > 3 and clean_org != 'Official Conducting Body':
        safe_key = 'org_' + re.sub(r'[^a-z0-9]', '', clean_org.lower())[:15]
        return safe_key, clean_org, '📌', 'border-neutral-200 bg-neutral-50 text-neutral-800'

    # 13. Category fallback
    cat = (job.get('cat') or 'latest_jobs').lower()
    cat_names = {
        'latest_jobs': 'Latest Government Jobs',
        'admit_cards': 'Exam Admit Cards',
        'results': 'Government Exam Results',
        'answer_keys': 'Official Answer Keys',
        'admissions': 'University & College Admissions'
    }
    return 'cat_' + cat, cat_names.get(cat, 'Active Government Opportunities'), '📄', 'border-neutral-200 bg-neutral-50 text-neutral-800'

def get_badge_info(j):
    title = (j.get('title') or '').lower()
    cat = (j.get('cat') or '').lower()
    
    if 'admit card' in title or cat == 'admit_cards':
        return 'ADMIT CARD', 'bg-blue-100 text-blue-800 border-blue-200'
    elif 'result' in title or cat == 'results':
        return 'RESULT', 'bg-purple-100 text-purple-800 border-purple-200'
    elif 'answer key' in title or cat == 'answer_keys':
        return 'ANSWER KEY', 'bg-teal-100 text-teal-800 border-teal-200'
    elif 'syllabus' in title or cat == 'syllabus':
        return 'SYLLABUS', 'bg-slate-100 text-slate-800 border-slate-200'
    elif 'admission' in title or cat == 'admissions':
        return 'ADMISSION', 'bg-amber-100 text-amber-800 border-amber-200'
    else:
        return 'LATEST JOB', 'bg-emerald-100 text-emerald-800 border-emerald-200'

def render_related_section(current_job, master_by_domain, master_all, max_items=6):
    current_slug = current_job.get('slug') or current_job.get('id') or ''
    domain_key, label, emoji, pill_class = detect_domain(current_job)
    
    candidates = master_by_domain.get(domain_key, [])
    
    # Filter out current post
    filtered = [j for j in candidates if (j.get('slug') or j.get('id')) != current_slug]
    
    # If not enough, fill with top master items
    if len(filtered) < max_items:
        seen = set((j.get('slug') or j.get('id')) for j in filtered)
        seen.add(current_slug)
        for j in master_all:
            jslug = j.get('slug') or j.get('id')
            if jslug and jslug not in seen:
                filtered.append(j)
                seen.add(jslug)
                if len(filtered) >= max_items:
                    break
                    
    selected = filtered[:max_items]
    if not selected:
        return ""
        
    cards_html = []
    for rel in selected:
        r_slug = rel.get('slug') or rel.get('id') or ''
        r_title = (rel.get('title') or 'Government Notification').replace('"', '&quot;')
        r_org = (rel.get('org') or 'Official Board').replace('"', '&quot;')
        r_vac = rel.get('vac') or rel.get('date') or 'View Details'
        r_date = rel.get('date') or 'Recent'
        
        badge_text, badge_class = get_badge_info(rel)
        
        card = f"""        <a href="../posts/{r_slug}.html" class="p-4 rounded-2xl bg-neutral-50 hover:bg-blue-50/50 border border-neutral-200/90 hover:border-blue-300 transition-all group flex flex-col justify-between hover:shadow-sm">
            <div>
                <div class="flex items-center justify-between gap-2 mb-2">
                    <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md border {badge_class}">
                        {badge_text}
                    </span>
                    <span class="text-[10px] font-semibold text-neutral-400">{r_date}</span>
                </div>
                <h4 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-700 leading-snug line-clamp-2">
                    {r_title}
                </h4>
                <p class="text-[11px] text-neutral-500 mt-1 line-clamp-1">{r_org}</p>
            </div>
            <div class="flex items-center justify-between pt-3 mt-3 border-t border-neutral-200/70 text-[11px]">
                <span class="font-bold text-neutral-700 truncate mr-2">{r_vac}</span>
                <span class="font-black text-blue-600 flex items-center gap-0.5 group-hover:translate-x-0.5 transition-transform shrink-0">
                    View &rarr;
                </span>
            </div>
        </a>"""
        cards_html.append(card)
        
    cards_grid_str = "\n".join(cards_html)
    
    return f"""
        <!-- RELATED NOTIFICATIONS SECTION (Auto-matched by Department / Agency) -->
        <section class="mt-8 bg-white border border-neutral-200/90 rounded-3xl p-5 sm:p-7 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-5 rounded bg-blue-600 inline-block"></span>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md border {pill_class}">
                                {emoji} More From {label}
                            </span>
                        </div>
                        <h3 class="text-base sm:text-lg font-black text-neutral-900 tracking-tight mt-1">
                            Related {label} Notifications &amp; Updates
                        </h3>
                        <p class="text-xs text-neutral-500 font-medium">
                            Explore more active recruitments, exam notices, admit cards, and results from this department
                        </p>
                    </div>
                </div>
                <a href="../index.html" class="inline-flex items-center gap-1.5 text-xs font-bold text-blue-700 bg-blue-50 hover:bg-blue-100 px-3.5 py-1.5 rounded-xl border border-blue-200 transition-colors shrink-0">
                    <span>Explore All Updates</span>
                    <span>&rarr;</span>
                </a>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
{cards_grid_str}
            </div>
        </section>
"""

def main():
    print("[*] Loading master index for related post injection...")
    if not os.path.exists(MASTER_INDEX_FILE):
        print(f"[ERROR] Master index not found at {MASTER_INDEX_FILE}")
        return

    with open(MASTER_INDEX_FILE, 'r', encoding='utf-8') as f:
        master_all = json.load(f)

    print(f"[OK] Master index loaded: {len(master_all)} jobs")

    # Index by domain
    master_by_domain = {}
    master_by_slug = {}

    for j in master_all:
        slug = j.get('slug') or j.get('id')
        if not slug:
            continue
        master_by_slug[slug] = j
        domain_key, _, _, _ = detect_domain(j)
        if domain_key not in master_by_domain:
            master_by_domain[domain_key] = []
        master_by_domain[domain_key].append(j)

    print(f"[OK] Indexed into {len(master_by_domain)} distinct domain clusters.")

    # Target: Process all html files in frontend/posts
    post_files = [f for f in os.listdir(POSTS_DIR) if f.endswith(".html")]
    print(f"[*] Found {len(post_files)} post HTML files to update...")

    start_time = time.time()
    updated_count = 0

    target_marker = '<!-- CANDIDATE UTILITY TOOLS & EXAM PREPARATION SECTION -->'

    for filename in post_files:
        filepath = os.path.join(POSTS_DIR, filename)
        slug = filename[:-5]
        current_job = master_by_slug.get(slug)
        if not current_job:
            current_job = {'slug': slug, 'title': slug.replace('-', ' ').title(), 'cat': 'latest_jobs'}

        related_html = render_related_section(current_job, master_by_domain, master_all, max_items=6)

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # If already has related section, replace it
            if '<!-- RELATED NOTIFICATIONS SECTION (Auto-matched by Department / Agency) -->' in content:
                pattern = r'<!-- RELATED NOTIFICATIONS SECTION \(Auto-matched by Department / Agency\) -->.*?</section>'
                content = re.sub(pattern, related_html.strip(), content, flags=re.DOTALL)
            elif target_marker in content:
                content = content.replace(target_marker, related_html + "\n        " + target_marker)
            else:
                # Fallback: right before </main>
                if '</main>' in content:
                    content = content.replace('</main>', related_html + "\n        </main>")

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            updated_count += 1
            if updated_count % 1000 == 0:
                print(f"[*] Processed {updated_count}/{len(post_files)} posts...")

        except Exception as e:
            print(f"[WARN] Error updating {filename}: {e}")

    elapsed = time.time() - start_time
    print(f"[SUCCESS] Injected related sections into {updated_count} post pages in {elapsed:.2f} seconds!")

if __name__ == '__main__':
    main()
