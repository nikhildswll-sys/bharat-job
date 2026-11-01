import os, re

samples = [
    'nielit-ccc-exam-2026', 'up-scholarship-2026', 'aadhar-card-download-correction-status-2026',
    'nta-ugc-net-december-2026-2', 'nta-jee-mains-session-i-2027', 'clat-2026',
    'rrb-ntpc-inter-level-07-2026', 'upsssc-inter-12th-level-2026',
    'up-meerut-ecce-educator-2026', 'up-budaun-ecce-educator-2026',
    'upessc-prt-assistant-teacher-2026'
]

pat = re.compile(r'(?:Official Conducting Body|Check Notification|Refer to Notification|Total Posts:\s*(?:Not Available|N/A))', re.I)

for s in samples:
    p = f'frontend/posts/{s}.html'
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as fp:
            c = fp.read()
        m = pat.findall(c)
        m_badge = re.search(r'(?:Citizen Service:|Admissions?:|Exam Scheme:|Total Posts:|Contractual Posts:)[^<]+', c)
        badge_text = m_badge.group(0) if m_badge else 'None'
        print(f'{s}: {len(m)} placeholders | Badge: "{badge_text}"')
