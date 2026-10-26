with open('scripts/sync_youtube_classes.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Add bad keywords filter to search_yt
old_func = """                results.append({
                    'videoId': vid,
                    'title': title,
                    'channel': channel,
                    'publishedAt': pub
                })"""

new_func = """                bad_words = ['coupon', 'offer', 'discount', 'code today', 'batch join', 'unboxing', 'reaction']
                if any(w in title.lower() for w in bad_words):
                    continue
                results.append({
                    'videoId': vid,
                    'title': title,
                    'channel': channel,
                    'publishedAt': pub
                })"""

text = text.replace(old_func, new_func)

# Also ensure Next Exam, Krati Ma'am, and Crazy Gk Trick are the top 3 Daily Current Affairs
old_ca = """    # 2. Daily Current Affairs Classes (Order = Date)
    print("  Fetching Daily Current Affairs...")
    ca_items = []
    # Query 1: Next Exam
    next_exam = search_yt("Next Exam Current Affairs in Hindi", max_results=2, order_by_date=True)
    if next_exam: ca_items.append(next_exam[0])

    # Query 2: Crazy Gk Trick
    crazy_gk = search_yt("Crazy Gk Trick Current Affairs Today", max_results=2, order_by_date=True)
    if crazy_gk: ca_items.append(crazy_gk[0])

    # Query 3: Adda247 / Testbook
    adda_ca = search_yt("Current Affairs Today 2026 Adda247", max_results=2, order_by_date=True)
    if adda_ca: ca_items.append(adda_ca[0])"""

new_ca = """    # 2. Daily Current Affairs Classes (Order = Date)
    print("  Fetching Daily Current Affairs...")
    ca_items = []
    # 1. Next Exam Daily Dose
    ne_res = search_yt("Next Dose Current Affairs Next Exam in Hindi", max_results=3, order_by_date=True)
    if ne_res:
        ca_items.append(ne_res[0])
    else:
        ca_items.append({"videoId": "cmDJ6R72T1A", "title": "Next Dose | 26 October 2026 Current Affairs | Daily Current Affairs | Next Exam", "channel": "Next Exam"})

    # 2. Krati Ma'am Testbook Daily Current Affairs
    km_res = search_yt("Current Affairs Today Krati Maam Testbook", max_results=3, order_by_date=True)
    if km_res:
        ca_items.append(km_res[0])
    else:
        ca_items.append({"videoId": "xJY72569gwQ", "title": "Current Affairs Today | 26 October 2026 | Daily Current Affairs by Krati Ma'am", "channel": "Testbook"})

    # 3. Crazy Gk Trick Daily Current Affairs
    cg_res = search_yt("Crazy Gk Trick Daily Current Affairs Today", max_results=3, order_by_date=True)
    if cg_res:
        ca_items.append(cg_res[0])
    else:
        ca_items.append({"videoId": "IVsvl6K6Bps", "title": "Daily Current Affairs | Current Affairs Today | Crazy Gk Trick", "channel": "Crazy GkTrick"})"""

text = text.replace(old_ca, new_ca)

with open('scripts/sync_youtube_classes.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated scripts/sync_youtube_classes.py with clean search filtering and dedicated top CA channels")
