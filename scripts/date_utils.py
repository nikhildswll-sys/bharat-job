import re
from datetime import datetime, date

CURRENT_DATE = max(date(2026, 10, 26), date.today())

MONTH_MAP = {
    'jan': 1, 'january': 1,
    'feb': 2, 'february': 2,
    'mar': 3, 'march': 3,
    'apr': 4, 'april': 4,
    'may': 5,
    'jun': 6, 'june': 6,
    'jul': 7, 'july': 7,
    'aug': 8, 'august': 8,
    'sep': 9, 'sept': 9, 'september': 9,
    'oct': 10, 'october': 10,
    'nov': 11, 'november': 11,
    'dec': 12, 'december': 12
}

def parse_indian_date(val_str):
    """
    Parses date strings found in Indian recruitment notifications.
    Supports single dates, dates with time suffixes, and date ranges (returning the end/closing date).
    """
    if not val_str or not isinstance(val_str, str):
        return None
    val = val_str.strip()
    found = []

    # 1. DD/MM/YYYY or DD-MM-YYYY
    for m in re.finditer(r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})', val):
        try:
            d, mon, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if 1990 <= y <= 2035 and 1 <= mon <= 12 and 1 <= d <= 31:
                found.append(date(y, mon, d))
        except ValueError:
            pass

    # 2. DD Month YYYY (e.g. 25 November 2026 or 25 Nov 2026)
    for m in re.finditer(r'(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', val):
        d_str, mon_str, y_str = m.group(1), m.group(2).lower(), m.group(3)
        if mon_str in MONTH_MAP:
            try:
                d, mon, y = int(d_str), MONTH_MAP[mon_str], int(y_str)
                found.append(date(y, mon, d))
            except ValueError:
                pass

    # 3. Month DD, YYYY
    for m in re.finditer(r'([a-zA-Z]+)\s+(\d{1,2}),?\s+(\d{4})', val):
        mon_str, d_str, y_str = m.group(1).lower(), m.group(2), m.group(3)
        if mon_str in MONTH_MAP:
            try:
                d, mon, y = int(d_str), MONTH_MAP[mon_str], int(y_str)
                found.append(date(y, mon, d))
            except ValueError:
                pass

    # 4. Range with shared year like '29 October – 16 November 2026' or '29 Oct - 16 Nov 2026'
    m_range = re.search(r'(\d{1,2})\s+([a-zA-Z]+)\s*[\u2013\u2014\-to]+\s*(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', val, re.IGNORECASE)
    if m_range:
        d1, m1, d2, m2, y = m_range.group(1), m_range.group(2).lower(), m_range.group(3), m_range.group(4).lower(), m_range.group(5)
        if m1 in MONTH_MAP and m2 in MONTH_MAP:
            try:
                found.append(date(int(y), MONTH_MAP[m1], int(d1)))
                found.append(date(int(y), MONTH_MAP[m2], int(d2)))
            except ValueError:
                pass

    if found:
        # For an application window or deadline range, return the closing date (latest)
        return max(found)

    return None

def extract_deadline(job):
    """
    Extracts the application deadline from job's important_dates or other date fields.
    Intelligently handles multi-phase recruitments (Prelims -> Mains Form, Re-Open, Correction Form).
    Returns (deadline_date, deadline_str, is_expired)
    """
    title_lower = (job.get('title') or job.get('short_title') or '').lower()
    dates = job.get('important_dates') or job.get('dates') or {}
    candidates = []

    if isinstance(dates, dict):
        for k, v in dates.items():
            k_lower = str(k).lower()
            v_str = str(v).strip()

            # Exclude exam, admit card, result, answer key, merit list, etc.
            if any(ex in k_lower for ex in ['exam date', 'exam city', 'admit card', 'hall ticket', 'result', 'answer key', 'omr', 'interview', 'merit list', 'cutoff', 'cut off']):
                continue

            is_app = False
            # 1. Standard application closing terms
            if any(term in k_lower for term in ['last date for apply', 'last date to apply', 'last date apply', 'closing date', 'last date', 'end date']):
                is_app = True
            # 2. Mains application / form window
            elif 'mains' in k_lower and any(term in k_lower for term in ['form', 'apply', 'online', 'registration', 'date']):
                is_app = True
            # 3. Re-open / Correction / Extended form window
            elif any(term in k_lower for term in ['re open', 're-open', 'correction', 'extended', 'modify']) and any(term in k_lower for term in ['form', 'apply', 'online', 'date']):
                is_app = True
            # 4. Form submission / completion deadlines
            elif any(term in k_lower for term in ['complete form', 'submit form', 'receipt form', 'final form', 'daf']):
                is_app = True
            # 5. Generic online apply dates (without start/begin)
            elif 'apply online' in k_lower and ('end' in k_lower or 'date' in k_lower or 'close' in k_lower) and ('start' not in k_lower and 'begin' not in k_lower):
                is_app = True

            if is_app:
                parsed = parse_indian_date(v_str)
                if parsed:
                    weight = 1
                    # Give stage alignment bonus to title
                    if 'mains' in title_lower and 'mains' in k_lower:
                        weight += 100
                    if 'correction' in title_lower and 'correction' in k_lower:
                        weight += 100
                    if ('re open' in title_lower or 're-open' in title_lower) and ('re open' in k_lower or 're-open' in k_lower):
                        weight += 100
                    candidates.append((parsed, v_str, k, weight))

    # Fallback to direct 'date' or 'last_date' string on job if no dates found
    if not candidates:
        for fld in ['last_date', 'deadline', 'date']:
            if job.get(fld):
                parsed = parse_indian_date(str(job[fld]))
                if parsed:
                    candidates.append((parsed, str(job[fld]), fld, 1))
                    break

    if candidates:
        # Separate future/today candidates vs expired candidates
        future_candidates = [c for c in candidates if c[0] >= CURRENT_DATE]
        if future_candidates:
            # Sort future candidates: highest stage weight first, then earliest closing deadline
            future_candidates.sort(key=lambda x: (-x[3], x[0]))
            d_date, d_raw, s_key, _ = future_candidates[0]
            return d_date, d_raw, False
        else:
            # All deadlines have passed; pick the latest one
            candidates.sort(key=lambda x: x[0], reverse=True)
            d_date, d_raw, s_key, _ = candidates[0]
            return d_date, d_raw, True

    return None, None, None
