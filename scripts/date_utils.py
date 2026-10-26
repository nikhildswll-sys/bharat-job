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
    if not val_str or not isinstance(val_str, str):
        return None
    val = val_str.strip()

    # 1. DD/MM/YYYY or DD-MM-YYYY
    m = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})', val)
    if m:
        try:
            d, mon, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if 1990 <= y <= 2035 and 1 <= mon <= 12 and 1 <= d <= 31:
                return date(y, mon, d)
        except ValueError:
            pass

    # 2. DD Month YYYY (e.g. 25 November 2026 or 25 Nov 2026)
    m = re.search(r'(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', val)
    if m:
        d_str, mon_str, y_str = m.group(1), m.group(2).lower(), m.group(3)
        if mon_str in MONTH_MAP:
            try:
                d, mon, y = int(d_str), MONTH_MAP[mon_str], int(y_str)
                return date(y, mon, d)
            except ValueError:
                pass

    # 3. Month DD, YYYY
    m = re.search(r'([a-zA-Z]+)\s+(\d{1,2}),?\s+(\d{4})', val)
    if m:
        mon_str, d_str, y_str = m.group(1).lower(), m.group(2), m.group(3)
        if mon_str in MONTH_MAP:
            try:
                d, mon, y = int(d_str), MONTH_MAP[mon_str], int(y_str)
                return date(y, mon, d)
            except ValueError:
                pass

    return None

def extract_deadline(job):
    """
    Extracts the application deadline from job's important_dates or other date fields.
    Returns (deadline_date, deadline_str, is_expired, status)
    """
    dates = job.get('important_dates') or job.get('dates') or {}
    candidates = []

    if isinstance(dates, dict):
        for k, v in dates.items():
            k_lower = str(k).lower()
            v_str = str(v).strip()
            # Look for last date / apply online last date / closing date
            if any(term in k_lower for term in ['last date for apply', 'last date to apply', 'last date apply', 'closing date', 'last date']):
                parsed = parse_indian_date(v_str)
                if parsed:
                    candidates.append((parsed, v_str, k))
            elif 'apply online' in k_lower and 'end' in k_lower:
                parsed = parse_indian_date(v_str)
                if parsed:
                    candidates.append((parsed, v_str, k))

    # Fallback to direct 'date' string on job if not found
    if not candidates and job.get('date'):
        parsed = parse_indian_date(str(job['date']))
        if parsed:
            candidates.append((parsed, str(job['date']), 'last_date'))

    if candidates:
        # Choose the candidate: prefer 'last date for apply'
        candidates.sort(key=lambda x: x[0], reverse=True)
        deadline_date, deadline_raw, source_key = candidates[0]
        is_expired = deadline_date < CURRENT_DATE
        return deadline_date, deadline_raw, is_expired

    return None, None, None
