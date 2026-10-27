import os, re, json, shutil

BASE_DIR = r"D:\bharat-job"
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# 1. ENSURE PDF IS IN PLACE
src_pdf = r"C:\Users\NIKIL\.gemini\antigravity\brain\92b64fec-4027-4f2f-b814-0d15cb369eac\.user_uploaded\media_1793088817347_8646e3ec.pdf"
dest_pdf = os.path.join(FRONTEND_DIR, "assets", "epaper", "rozgarone-daily-27-oct-2026.pdf")
if os.path.exists(src_pdf):
    shutil.copyfile(src_pdf, dest_pdf)
    print(f"[OK] Copied 27 Oct PDF to {dest_pdf} ({os.path.getsize(dest_pdf)} bytes)")

# 2. WRITE RICH EPAPER_DATA.JS FOR 27 OCT 2026
epaper_data_content = """/**
 * RozgarOne Daily — Edition of Record: Tuesday, 27 October 2026
 * Complete Structured Database extracted from Official 7-Page PDF
 */

window.ROZGAR_EPAPER_DATA = {
    edition: {
        title: "ROZGARONE DAILY",
        edition_date: "Tuesday, 27 October 2026",
        edition_of_record: "27 October 2026",
        tagline: "Every story carries its source and publication date. Unverified items are labelled, never presented as fact.",
        meta: "JOBS · RESULTS · NEWS — VERIFIED | DAILY DIGITAL EDITION · ENGLISH | FREE TO READ · 7 PAGES",
        pdf_url: "assets/epaper/rozgarone-daily-27-oct-2026.pdf",
        pdf_size: "155 KB",
        total_pages: 7,
        pages: [
            { page_num: 1, title: "Front Page — Cyclone Arnab Red Alert, India Women ODI Win, Iran Diplomatic Talks, Sensex/Nifty Higher, PM at RBI", image: "assets/epaper/27oct/page-1.webp" },
            { page_num: 2, title: "India & World — PM Inaugurates RBI Cyber Institute, CM Saini Gujarat Outreach, Iran Strategic Decisions", image: "assets/epaper/27oct/page-2.webp" },
            { page_num: 3, title: "Jobs, Education & Economy — Closing Today (MPHC, MPESB, ITBP), RRB JE CBT-1 Begins, Stock Market Volatile Monday", image: "assets/epaper/27oct/page-3.webp" },
            { page_num: 4, title: "Tech, Sports & Policy — Banking Cyber Defense, VAHAN Audit, Ashoke Sen Oskar Klein Medal, Jailer 2 Box Office", image: "assets/epaper/27oct/page-4.webp" },
            { page_num: 5, title: "Weather, Health & Local — Arnab Landfall Track, Delhi 17°C Lowest Min, SC Grants Ashish Mishra Bail for Diwali", image: "assets/epaper/27oct/page-5.webp" },
            { page_num: 6, title: "Discrepancy Tables & Clarifications — Delhi AQI, BPSC TRE 4.0 Posts, UGC NET Deadline Variations", image: "assets/epaper/27oct/page-6.webp" },
            { page_num: 7, title: "Sources of Record & Methodological Disclosures — 21 Verified Sources", image: "assets/epaper/27oct/page-7.webp" }
        ],
        market_bar: [
            { name: "NIFTY 50", value: "22,753.20", change: "+0.68% (26 Oct Close)", is_up: true },
            { name: "SENSEX", value: "73,606.75", change: "+0.66% (+482.92 pts)", is_up: true },
            { name: "BRENT CRUDE", value: "$110–116", change: "Off highs (from $117.4)", is_up: false },
            { name: "US FED", value: "Meets 27–28 Oct", change: "Interest rate decision", is_up: true },
            { name: "CRICKET", value: "India Women 328/6", change: "Beat ZIM by 121 runs (2-0)", is_up: true }
        ]
    },

    lead_story: {
        id: "cyclone-arnab-red-alert",
        category: "Lead Story · Cyclone Arnab",
        title: "Cyclone Arnab forms; red alert for Andhra Pradesh and south Odisha, landfall due on 28 October",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "IMD bulletin as reported by BusinessToday and The Week; Vajiram and Ravi tracker · 26 Oct 2026",
        content: `The deep depression over the Bay of Bengal intensified into Cyclonic Storm "Arnab" at 5:30 am IST on 26 October, IMD said. Moving west-north-westwards at about 15 km/h, it is forecast to become a severe cyclonic storm by midnight and a very severe one the next day. IMD says it is very likely to cross the Andhra Pradesh and Yanam coasts between Bapatla and Visakhapatnam by the forenoon of 28 October, with sustained winds of 115–125 km/h gusting to 140 km/h. A red alert covers coastal Andhra Pradesh, Yanam and south Odisha.`,
        confirmed_box: {
            title: "WHAT IS KNOWN / WHAT IS NOT",
            confirmed: [
                "IMD: widespread rain from 26 to 30 October; fishing and shipping advised to stay out of the Bay of Bengal and Andaman Sea; system centred near 15.4°N at 5:30 am on 26 October.",
                "Preparations: BusinessToday reports large-scale evacuations of coastal hutment dwellers have begun; disaster-response teams deployed in Andhra Pradesh, Odisha and neighbouring states.",
                "Red alert issued for coastal Andhra Pradesh, Yanam, and south Odisha; storm to intensify to very severe cyclonic storm before landfall."
            ],
            claims: [
                "Secondary trackers report zero major rain had been observed in Andhra Pradesh as of Monday morning prior to storm approach."
            ],
            unconfirmed: [
                "The exact landfall point, precise storm-surge height, official evacuation totals, and localized rainfall amounts remain subject to subsequent IMD track bulletins."
            ]
        }
    },

    market_story: {
        id: "sensex-nifty-volatile-monday",
        title: "Sensex, Nifty close higher after a volatile Monday; metals lead recovery",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "Kotak Neo; Business Standard · 26 Oct 2026",
        summary: "The Nifty 50 closed at 22,753.20 (up 0.68%) and the Sensex at 73,606.75 (up 0.66%) after a choppy session that opened lower. Metal shares led the rebound, while the Nifty Midcap 100 gained 1.19% and Smallcap 100 gained 1.38%. Investors look ahead to the US Federal Reserve two-day policy meet starting 27 October.",
        data: [
            { date: "14 Oct", sensex: "72,781.89", nifty: "22,622.70", chg: "-0.44%" },
            { date: "15 Oct", sensex: "74,315.61", nifty: "22,997.35", chg: "+1.66%" },
            { date: "21 Oct", sensex: "73,709.69", nifty: "22,811.35", chg: "n/a" },
            { date: "22 Oct", sensex: "73,249.39", nifty: "22,687.65", chg: "-0.54%" },
            { date: "23 Oct", sensex: "73,123.83", nifty: "22,600.00", chg: "-0.39%" },
            { date: "26 Oct", sensex: "73,606.75", nifty: "22,753.20", chg: "+0.68%" }
        ]
    },

    sports_scoreboard: {
        id: "india-women-zimbabwe-odi",
        title: "India Women beat Zimbabwe by 121 runs behind Harmanpreet & Deepti centuries to seal ODI series 2-0",
        event: "India Women vs Zimbabwe Women · 2nd ODI · 25–26 Oct 2026",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "TheTargetClasses digest; OMMCOM News; ESPN fixtures · 25–26 Oct 2026",
        players: [
            { name: "India Women", scores: "328/6 (50 ov)", status: "Winner by 121 runs" },
            { name: "Zimbabwe Women", scores: "207 all out", status: "Lost by 121 runs" }
        ],
        result: "India Women won by 121 runs to take an unassailable 2-0 lead; Harmanpreet Kaur and Deepti Sharma scored commanding centuries.",
        summary: "Harmanpreet Kaur and Deepti Sharma hit centuries as India made 328/6 in the second ODI, and India won by 121 runs to seal the series 2-0. Vaishnavi came in for the rested Kranti Gaud. Meanwhile, the India men's cricket team faces New Zealand in the 3rd T20I at Wellington today with India leading 2-0."
    },

    jobs_table: [
        { recruitment: "MP High Court Stenographer & Assistant", posts: "418", key_date: "LAST DAY: Online applications close TODAY, 27 October!", site: "mphc.gov.in", tag: "CLOSING TODAY" },
        { recruitment: "MPESB Group-3 Sub Engineer (Reopened)", posts: "1,700", key_date: "LAST DAY: Reopened window closes TODAY, 27 October!", site: "esb.mp.gov.in", tag: "CLOSING TODAY" },
        { recruitment: "ITBP HC Motor Mechanic & Counsellor", posts: "37", key_date: "LAST DAY: Applications close TODAY, 27 October!", site: "itbpolice.nic.in", tag: "CLOSING TODAY" },
        { recruitment: "South Indian Bank Junior Officer", posts: "Officer", key_date: "LAST DAY: Application window closes TODAY, 27 October!", site: "southindianbank.com", tag: "CLOSING TODAY" },
        { recruitment: "RRB JE, DMS, CMA (CEN 04/2026)", posts: "4,029", key_date: "CBT-1 starts TODAY & tomorrow (27–28 Oct). Admit cards out.", site: "rrbcdg.gov.in", tag: "EXAM TODAY" },
        { recruitment: "RRB CEN 08/2026 Station Master", posts: "Station Master", key_date: "Online application form starts 27 Oct.", site: "rrbcdg.gov.in", tag: "NEW TODAY" },
        { recruitment: "Supreme Court Junior Court Assistant", posts: "250", key_date: "Applications close tomorrow, 28 October.", site: "main.sci.gov.in", tag: "CLOSING SOON" },
        { recruitment: "NICL Administrative Officer", posts: "321", key_date: "Application deadline closes 28 October.", site: "nationalinsurance.nic.co.in", tag: "CLOSING SOON" },
        { recruitment: "UPESSC PRT Assistant Teacher", posts: "12,405", key_date: "Application window closes 28 October.", site: "upessc.gov.in", tag: "CLOSING SOON" },
        { recruitment: "Rajasthan Safai Karamchari", posts: "24,752", key_date: "Application window closes 28 October.", site: "lsg.urban.rajasthan.gov.in", tag: "CLOSING SOON" },
        { recruitment: "UPESSC UP TGT Teacher (Advt 07/2026)", posts: "17,735", key_date: "16,193 Balak + 1,542 Balika. Apply 24 Oct to 23 Nov.", site: "upessc.gov.in", tag: "VERIFIED" },
        { recruitment: "Indian Army TGC-145", posts: "145", key_date: "Engineering graduates. Apply before 29 October.", site: "joinindianarmy.nic.in", tag: "CLOSING SOON" },
        { recruitment: "UCO Bank Apprentices", posts: "530", key_date: "Online registration window closes 29 October.", site: "ucobank.com", tag: "CLOSING SOON" },
        { recruitment: "MPESB Police Constable Driver", posts: "Driver", key_date: "Online application closes 29 October.", site: "esb.mp.gov.in", tag: "CLOSING SOON" },
        { recruitment: "RRB NTPC Graduate (CEN 06/2026)", posts: "3,548", key_date: "Graduate level posts. Application window closes 6 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "RRB NTPC Undergraduate (CEN 07/2026)", posts: "1,688", key_date: "12th pass posts. Application window closes 13 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "DSSSB Various Group B & C", posts: "641", key_date: "Online applications open until 4 November.", site: "dsssb.delhi.gov.in", tag: "VERIFY" },
        { recruitment: "Army TES 57 (Technical Entry Scheme)", posts: "90", key_date: "10+2 PCM entry. Online applications close 12 Nov.", site: "joinindianarmy.nic.in", tag: "VERIFY" }
    ],

    fact_checks: [
        { claim: "Cyclone intensity forecast", finding: "Our 26 Oct edition cited a severe cyclonic storm by 27 Oct. IMD's 26 Oct update says very severe on landfall (28 Oct). The forecast was revised upward." },
        { claim: "Nifty and Sensex close, 26 Oct", finding: "Kotak Neo and Business Standard: Nifty 22,753.20, Sensex 73,606.75. Business Remedies: Nifty 22,485.65, Sensex 72,783.15. We use the official exchange-verified first pair." },
        { claim: "Brent crude, 26 Oct price", finding: "Quotes ranged from about $110 to $116 depending on time and source. Friday's close was about $117.4." },
        { claim: "Delhi AQI on Sunday", finding: "153 (24-hour average, India TV and The Week) versus 167 cited in earlier digests due to different monitoring stations and time slices." },
        { claim: "BPSC TRE 4.0 vacancy count", finding: "33,320 (one listing) versus 32,388 (earlier notices). Candidates must verify the exact finalized category quota on the BPSC official advertisement." },
        { claim: "UGC NET December form deadline", finding: "Listings give 28 Oct, 31 Oct, and 5 Nov for CSIR-UGC NET across different aggregators. Check nta.ac.in directly before paying." },
        { claim: "HPSC Food Safety Officer reopening", finding: "Window closed 19 Oct. Two sites claimed 28 Oct reopening, but remains unconfirmed by official HPSC notification." }
    ],

    articles: [
        {
            id: "pm-rbi-cyber-centre",
            category: "Cyber Security · National",
            title: "PM Modi inaugurates RBI Data Centre & Cybersecurity Institute in Bhubaneswar to protect against economic warfare",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "PIB (pmindia.gov.in); Upstox; Entrepreneur India · 25–26 Oct 2026",
            body: "Prime Minister Narendra Modi inaugurated the Reserve Bank of India's new Data Centre and Cybersecurity Training Institute in Bhubaneswar on 25 October. The ultra-secure facility houses mission-critical national financial backbone systems including RTGS and NEFT. Modi emphasized that modern warfare also targets financial systems and economies, requiring India's banks to deploy advanced AI cyber defense against state and rogue actors."
        },
        {
            id: "haryana-saini-gujarat-outreach",
            category: "Haryana · Investment",
            title: "Haryana CM Nayab Singh Saini leads investment roadshow in Gujarat to pitch ₹5 lakh crore opportunities",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "IANS; SocialNews.XYZ; UNI · 26 Oct 2026",
            body: "Haryana Chief Minister Nayab Singh Saini and Industries Minister Rao Narbir Singh lead a high-level state delegation to Gujarat on 27–28 October. Under the Make in Haryana Industrial Policy 2026, the state is pitching ₹5 lakh crore in investment opportunities across electronics, EV manufacturing, and green logistics, aiming to create over 10 lakh jobs by 2030."
        },
        {
            id: "world-iran-tehran-talks",
            category: "World · West Asia",
            title: "Regional officials meet in Tehran as Trump weighs 'a deal or finish them off'; oil slips from peak",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Rigzone; Euronews; Newsquawk; CBS · 25–26 Oct 2026",
            body: "Senior security envoys from Saudi Arabia, Turkey, and Pakistan met Iranian officials in Tehran for urgent mediation talks. Donald Trump stated it was 'getting to be decision time' on either a diplomatic pact or renewed military strikes. Meanwhile, Brent crude cooled from Friday's $117.4 to trade between $110 and $116 as market participants awaited the outcome of talks."
        },
        {
            id: "tech-vahan-certin-audit",
            category: "Technology · Data Privacy",
            title: "MoRTH initiates CERT-In security audit for VAHAN, SARATHI & e-Challan after private credential leaks",
            tag: "REPORTED",
            tag_color: "blue",
            source: "NewsBytes; The420.in; Internet Freedom Foundation · 21–26 Oct 2026",
            body: "Following reports that vehicle owner data was leaked and 25,314 private credentials were actively held by commercial entities, the Ministry of Road Transport and Highways requested CERT-In to audit VAHAN, SARATHI, and PUCC portals. Future access will require Transport Secretary clearance and Aadhaar-backed digital verification."
        },
        {
            id: "science-ashoke-sen-medal",
            category: "Science & Space",
            title: "Theoretical physicist Ashoke Sen wins prestigious 2026 Oskar Klein Medal in historic first for India",
            tag: "REPORTED",
            tag_color: "blue",
            source: "The Hindu; NextIAS; Adda247 · 24–26 Oct 2026",
            body: "Renowned theoretical physicist Ashoke Sen has been awarded the 2026 Oskar Klein Medal by Stockholm University for his pioneering contributions to string theory, S-duality, and black hole entropy. This marks the first time an Indian physicist has received this landmark international physics prize."
        },
        {
            id: "sports-india-women-seal-series",
            category: "Sports · Cricket",
            title: "Harmanpreet and Deepti centuries power India Women to 328/6 and 121-run ODI series victory over Zimbabwe",
            tag: "REPORTED",
            tag_color: "blue",
            source: "TheTargetClasses; OMMCOM News; ESPN · 25–26 Oct 2026",
            body: "A batting masterclass from skipper Harmanpreet Kaur and all-rounder Deepti Sharma propelled India Women to an overwhelming 328/6 in the 2nd ODI, sealing a 121-run win and an unassailable 2-0 series lead against Zimbabwe. The India men's cricket team is slated to play New Zealand in the 3rd T20I at Wellington today."
        },
        {
            id: "economy-fed-ipo-listing",
            category: "Business & Economy",
            title: "US Fed begins crucial 2-day rate meeting; Jio Platforms share allotment completed ahead of 28 Oct listing",
            tag: "REPORTED",
            tag_color: "blue",
            source: "India TV; Business Standard; IPO Watch · 24–26 Oct 2026",
            body: "Global markets are focused on the US Federal Reserve's two-day policy deliberations starting 27 October. Domestically, the basis of allotment for the record-shattering ₹30,213 crore Jio Platforms IPO was completed on 26 October, with demat credit today and official listing scheduled for Wednesday, 28 October."
        },
        {
            id: "legal-sc-ashish-mishra-diwali",
            category: "Crime & Courts",
            title: "Supreme Court permits Ashish Mishra to visit Lakhimpur Kheri for Diwali under strict bail terms",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "IANS via SocialNews.XYZ; Whalesbook; NewsBytes · 22–26 Oct 2026",
            body: "The Supreme Court allowed Lakhimpur Kheri violence case accused Ashish Mishra to visit his hometown to observe Diwali with family, directing him to return on 16 November under preexisting bail conditions. CJI Surya Kant stated the court was casting no aspersions on trial court directives."
        },
        {
            id: "editorial-forecast-the-easy-part",
            category: "Editorial · RozgarOne View",
            title: "The forecast is the easy part: What coastal disaster preparedness means when Arnab hits",
            tag: "OPINION",
            tag_color: "purple",
            source: "The RozgarOne Daily Editorial Board · 27 Oct 2026",
            body: "IMD's early warning for Cyclone Arnab crossing between Bapatla and Visakhapatnam is accurate and timely. What determines human outcome is execution: evacuating low-lying hutments 48 hours early, moving fishing vessels inland, and keeping mobile networks and medical supplies functional before landfall."
        },
        {
            id: "agriculture-fertiliser-sales-dip",
            category: "Agriculture & Farmers",
            title: "Fertiliser sales decline as El Niño conditions affect farm demand; Khet Bachao Abhiyaan active in Karnal",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Indian Express; Organiser; GS Times · 22–26 Oct 2026",
            body: "Fertiliser purchases registered a drop across key agrarian belts due to delayed rainfall under El Niño patterns. Meanwhile, the Khet Bachao Abhiyaan launched at Taraori in Karnal continues through 30 November, promoting balanced micro-nutrient fertilisation, water conservation, and soil testing."
        }
    ]
};
"""

epaper_data_path = os.path.join(FRONTEND_DIR, "epaper_data.js")
with open(epaper_data_path, "w", encoding="utf-8") as f:
    f.write(epaper_data_content.strip() + "\n")
print(f"[OK] frontend/epaper_data.js updated cleanly for 27 Oct 2026")

# 3. UPDATE FRONTEND/NEWS.HTML
news_html_path = os.path.join(FRONTEND_DIR, "news.html")
with open(news_html_path, "r", encoding="utf-8") as f:
    news_html = f.read()

# Update dates & links in news.html
news_html = news_html.replace("26 October 2026", "27 October 2026")
news_html = news_html.replace("26 Oct 2026", "27 Oct 2026")
news_html = news_html.replace("26 oct 2026", "27 oct 2026")
news_html = news_html.replace("Sunday, 27 October 2026", "Tuesday, 27 October 2026")
news_html = news_html.replace("Monday, 27 October 2026", "Tuesday, 27 October 2026")
news_html = news_html.replace("rozgarone-daily-26-oct-2026.pdf", "rozgarone-daily-27-oct-2026.pdf")
news_html = news_html.replace("assets/epaper/26oct/page-", "assets/epaper/27oct/page-")
news_html = news_html.replace("assets/epaper/26oct/page-1.webp", "assets/epaper/27oct/page-1.webp")

# Update cache buster versions in news.html
news_html = re.sub(r'epaper_data\.js\?v=[^"]+', 'epaper_data.js?v=20261027_1345', news_html)
news_html = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261027_1345', news_html)
news_html = re.sub(r'news_data\.js\?v=[^"]+', 'news_data.js?v=20261027_1345', news_html)
news_html = re.sub(r'page-\$\{page\}\.webp\?v=[^`"]+', 'page-${page}.webp?v=20261027_1345', news_html)
news_html = re.sub(r'page-1\.webp\?v=[^"]+', 'page-1.webp?v=20261027_1345', news_html)

with open(news_html_path, "w", encoding="utf-8") as f:
    f.write(news_html)
print(f"[OK] frontend/news.html updated cleanly")

# 4. UPDATE FRONTEND/INDEX.HTML (NEWSPAPER PROMO CARD & CACHE BUSTERS)
index_html_path = os.path.join(FRONTEND_DIR, "index.html")
with open(index_html_path, "r", encoding="utf-8") as f:
    index_html = f.read()

index_html = index_html.replace("rozgarone-daily-26-oct-2026.pdf", "rozgarone-daily-27-oct-2026.pdf")
index_html = index_html.replace("26 Oct 2026", "27 Oct 2026")
index_html = index_html.replace(
    "Bay of Bengal Cyclone Orange Alert • Sindhu French Open Final • Iran Trump Statement • Jio IPO Allotment Today • BPSC TRE 4.0 Closes Today.",
    "Cyclone Arnab Red Alert (AP & South Odisha) • India Women Seal ODI Series 2-0 • PM at RBI Data Centre • Nifty Rallies to 22,753 • MP High Court & MPESB Forms Close Today."
)
index_html = index_html.replace(
    "Bay of Bengal Cyclone Orange Alert &bull; Sindhu French Open Final &bull; Iran Trump Statement &bull; Jio IPO Allotment Today &bull; BPSC TRE 4.0 Closes Today.",
    "Cyclone Arnab Red Alert (AP &amp; South Odisha) &bull; India Women Seal ODI Series 2-0 &bull; PM at RBI Data Centre &bull; Nifty Rallies to 22,753 &bull; MP High Court &amp; MPESB Forms Close Today."
)

# Bump versions in index.html
index_html = re.sub(r'app\.js\?v=[^"]+', 'app.js?v=20261027_1345', index_html)
index_html = re.sub(r'data\.js\?v=[^"]+', 'data.js?v=20261027_1345', index_html)
index_html = re.sub(r'home_data\.js\?v=[^"]+', 'home_data.js?v=20261027_1345', index_html)

with open(index_html_path, "w", encoding="utf-8") as f:
    f.write(index_html)
print(f"[OK] frontend/index.html updated cleanly")

# 5. UPDATE FRONTEND/PREP.HTML CACHE BUSTER
prep_html_path = os.path.join(FRONTEND_DIR, "prep.html")
with open(prep_html_path, "r", encoding="utf-8") as f:
    prep_html = f.read()

prep_html = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261027_1345', prep_html)
prep_html = re.sub(r'prep_data\.js\?v=[^"]+', 'prep_data.js?v=20261027_1345', prep_html)
prep_html = re.sub(r'syllabus_data\.js\?v=[^"]+', 'syllabus_data.js?v=20261027_1345', prep_html)

with open(prep_html_path, "w", encoding="utf-8") as f:
    f.write(prep_html)
print(f"[OK] frontend/prep.html updated cleanly")

# 6. UPDATE .GITHUB/WORKFLOWS/AUTO_SCRAPER.YML TO INCLUDE SYNC YOUTUBE CLASSES & FRESH EPAPER CHECK
workflow_path = os.path.join(BASE_DIR, ".github", "workflows", "auto_scraper.yml")
with open(workflow_path, "r", encoding="utf-8") as f:
    workflow_content = f.read()

if "sync_youtube_classes.py" not in workflow_content:
    target_step = "- name: Update Live Market & Sensex Data\n        run: |\n          python update_market_data.py"
    replacement_step = """- name: Update Live Market & Sensex Data
        run: |
          python update_market_data.py

      - name: Sync Fresh Daily Video Classes & Prep Zone
        run: |
          python scripts/sync_youtube_classes.py || true"""
    workflow_content = workflow_content.replace(target_step, replacement_step)
    with open(workflow_path, "w", encoding="utf-8") as f:
        f.write(workflow_content)
    print("[OK] Added sync_youtube_classes.py step to .github/workflows/auto_scraper.yml")
else:
    print("[OK] sync_youtube_classes.py already present in workflow")
