import sys, os
sys.path.insert(0, r'D:\bharat-job')
import json
from datetime import datetime, date
from scripts.date_utils import extract_deadline, parse_indian_date, CURRENT_DATE
from scripts.job_verifier import (
    clean_organization, extract_qualification, extract_salary,
    detect_state, extract_advt_no
)

def run_enrichment():
    master_path = r'D:\bharat-job\data\master_index.json'
    with open(master_path, 'r', encoding='utf-8') as f:
        master = json.load(f)

    print(f"Loaded {len(master)} posts from master_index.")

    # Deduplicate by slug and title
    seen_slugs = set()
    deduped_master = []
    duplicate_count = 0

    for job in master:
        slug = str(job.get('slug') or job.get('id') or '').strip().lower()
        if not slug or slug in seen_slugs:
            duplicate_count += 1
            continue
        seen_slugs.add(slug)
        deduped_master.append(job)

    print(f"Deduplicated: {duplicate_count} duplicate slugs removed. Remaining: {len(deduped_master)}")

    enriched_jobs = []
    active_jobs = []
    expired_count = 0
    active_count = 0
    flagged_count = 0

    for job in deduped_master:
        slug = job.get('slug') or job.get('id')
        title = job.get('title') or job.get('short_title') or 'Recruitment Notification'
        cat_id = (job.get('category_id') or 'latest_jobs').lower()

        # Clean Org
        org = clean_organization(job)
        
        # Qualification & Salary
        qualification = extract_qualification(job)
        salary = extract_salary(job)
        state = detect_state(job)
        advt_no = extract_advt_no(job)

        # Dates & Expiry
        d_date, d_str, is_exp = extract_deadline(job)

        # Determine exact status and expiry
        flagged_reasons = []
        if is_exp is True:
            is_expired = True
            expired_count += 1
            if cat_id == 'results':
                status = "Result Declared"
            elif cat_id == 'admit_cards':
                status = "Admit Card Released"
            elif cat_id == 'answer_keys':
                status = "Answer Key Released"
            elif cat_id in ['admission', 'admissions']:
                status = "Admission Closed"
            else:
                status = "Application Closed"
        elif is_exp is False:
            is_expired = False
            active_count += 1
            if cat_id == 'results':
                status = "Result Declared"
            elif cat_id == 'admit_cards':
                status = "Admit Card Released"
            elif cat_id == 'answer_keys':
                status = "Answer Key Released"
            elif cat_id in ['admission', 'admissions']:
                status = "Admission Open"
            else:
                status = "Application Open"
        else:
            # Deadline is missing/unparseable
            if cat_id == 'results':
                status = "Result Declared"
                is_expired = False
            elif cat_id == 'admit_cards':
                status = "Admit Card Released"
                is_expired = False
            elif cat_id == 'answer_keys':
                status = "Answer Key Released"
                is_expired = False
            else:
                status = "Check Notification"
                is_expired = True
                flagged_reasons.append("Missing or unparseable application deadline")
                flagged_count += 1
                expired_count += 1

        # Vacancy count
        raw_vac = str(job.get('total_vacancies') or job.get('vac') or '').strip()
        if not raw_vac or raw_vac.lower() in ['various', 'none', 'null', '']:
            # Try to find digit in vacancies
            vac_count = "Check Notification"
        else:
            vac_count = raw_vac if 'post' in raw_vac.lower() else f"{raw_vac} Posts"

        # Links
        apply_url = None
        pdf_url = None
        imp = job.get('important_links', {})
        if isinstance(imp, dict):
            for k, items in imp.items():
                if isinstance(items, list):
                    for it in items:
                        u = it.get('url', '').strip()
                        if not u: continue
                        lbl = (it.get('label') or '').lower()
                        if not apply_url and ('apply' in lbl or 'registration' in lbl):
                            apply_url = u
                        if not pdf_url and ('notification' in lbl or 'advt' in lbl or u.endswith('.pdf')):
                            pdf_url = u
        
        if not apply_url and job.get('apply_url'):
            apply_url = job.get('apply_url')

        if not apply_url:
            flagged_reasons.append("Missing direct application URL")

        is_flagged = len(flagged_reasons) > 0

        job_obj = {
            "id": slug,
            "slug": slug,
            "title": title,
            "org": org,
            "category_id": cat_id,
            "cat": cat_id,
            "advt_no": advt_no,
            "vac": vac_count,
            "qualification": qualification,
            "salary": salary,
            "status": status,
            "is_expired": is_expired,
            "date": d_str or (d_date.strftime("%d/%m/%Y") if d_date else "Check Notification"),
            "deadline": str(d_date) if d_date else None,
            "deadline_display": d_date.strftime("%d %b %Y") if d_date else "Check Notification",
            "apply_url": apply_url or f"posts/{slug}.html",
            "pdf_url": pdf_url or f"posts/{slug}.html",
            "state": state,
            "last_verified_at": "2026-10-22T23:30:00+05:30",
            "flagged": is_flagged,
            "flagged_reasons": flagged_reasons,
            "is_trending": not is_expired and cat_id == 'latest_jobs',
            "is_closing": not is_expired and d_date is not None and (d_date - CURRENT_DATE).days <= 7
        }

        enriched_jobs.append(job_obj)

        if not is_expired and cat_id in ['latest_jobs', 'state_psc', 'upsc', 'ssc', 'railways', 'bank', 'police', 'defence']:
            active_jobs.append(job_obj)

    print(f"\nAudit & Enrichment Summary:")
    print(f"Total Enriched Jobs: {len(enriched_jobs)}")
    print(f"Active Jobs (Future Deadline): {len(active_jobs)}")
    print(f"Expired Jobs (Deadline Passed): {expired_count}")
    print(f"Flagged for Review: {flagged_count}")

    # Sort active jobs by deadline (closing soonest first)
    active_jobs.sort(key=lambda x: x.get('deadline') or '9999-99-99')

    # 1. Update frontend/data.js (All jobs, with accurate flags)
    # Put Active recruitment jobs at the very beginning so candidates & admin see live recruitments first!
    def sort_key(job):
        is_exp = job.get('is_expired', True)
        cat = str(job.get('category_id') or job.get('cat') or '').lower()
        is_other = cat in ['results', 'admit_cards', 'answer_keys']
        dl = job.get('deadline')
        
        # Priority 0: Active genuine recruitments & admissions with future deadlines (closing soonest first)
        if not is_exp and not is_other:
            return (0, dl or '9999-99-99')
        # Priority 1: Active Admit Cards
        elif not is_exp and cat == 'admit_cards':
            return (1, dl or '9999-99-99')
        # Priority 2: Active Results
        elif not is_exp and cat == 'results':
            return (2, dl or '9999-99-99')
        # Priority 3: Other active items (answer keys, etc.)
        elif not is_exp:
            return (3, dl or '9999-99-99')
        # Priority 4: Expired records
        else:
            return (4, dl or '0000-00-00')

    sorted_all_jobs = sorted(enriched_jobs, key=sort_key)

    data_js_path = r'D:\bharat-job\frontend\data.js'
    with open(data_js_path, 'w', encoding='utf-8') as f:
        f.write('window.BHARAT_JOBS = ' + json.dumps(sorted_all_jobs, ensure_ascii=False) + ';')
    print(f"Saved {len(sorted_all_jobs)} jobs to frontend/data.js (Active jobs prioritized)")

    # 2. Update frontend/home_data.js (ONLY active jobs and genuine results/admit cards)
    # Take active jobs + top results + top admit cards
    results_items = [j for j in enriched_jobs if j.get('category_id') == 'results'][:15]
    admit_items = [j for j in enriched_jobs if j.get('category_id') == 'admit_cards'][:15]
    answer_items = [j for j in enriched_jobs if j.get('category_id') == 'answer_keys'][:10]
    
    home_feed = active_jobs + results_items + admit_items + answer_items

    home_js_path = r'D:\bharat-job\frontend\home_data.js'
    with open(home_js_path, 'w', encoding='utf-8') as f:
        f.write('window.BHARAT_HOME_JOBS = ' + json.dumps(home_feed, ensure_ascii=False) + ';')
    print(f"Saved {len(home_feed)} active/featured jobs to frontend/home_data.js")

    # 3. Save validation report
    report = {
        "audit_timestamp": "2026-10-22T23:30:00+05:30",
        "current_date": str(CURRENT_DATE),
        "total_jobs": len(enriched_jobs),
        "active_jobs_count": len(active_jobs),
        "expired_jobs_count": expired_count,
        "flagged_jobs_count": flagged_count,
        "duplicate_slugs_removed": duplicate_count,
        "flagged_sample": [j for j in enriched_jobs if j['flagged']][:20]
    }
    with open(r'D:\bharat-job\data\validation_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("Saved validation report to data/validation_report.json")

if __name__ == '__main__':
    run_enrichment()
