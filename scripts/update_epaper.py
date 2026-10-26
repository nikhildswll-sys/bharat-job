import json, re

# ==========================================================
# 1. WRITE FRONTEND/EPAPER_DATA.JS FOR 26 OCT 2026
# ==========================================================

epaper_data_js = """/**
 * RozgarOne Daily — Edition of Record: Monday, 26 October 2026
 * Complete Structured Database extracted from Official 7-Page PDF
 */

window.ROZGAR_EPAPER_DATA = {
    edition: {
        title: "ROZGARONE DAILY",
        edition_date: "Monday, 26 October 2026",
        edition_of_record: "26 October 2026",
        tagline: "Every story carries its source and publication date. Unverified items are labelled, never presented as fact.",
        meta: "JOBS · RESULTS · NEWS — VERIFIED | DAILY DIGITAL EDITION · ENGLISH | FREE TO READ · 7 PAGES",
        pdf_url: "assets/epaper/rozgarone-daily-26-oct-2026.pdf",
        pdf_size: "160 KB",
        total_pages: 7,
        pages: [
            { page_num: 1, title: "Front Page — Bay of Bengal Cyclone Orange Alert, Sindhu French Open Final, Iran Trump Statement, Markets", image: "assets/epaper/pages/page-1.webp" },
            { page_num: 2, title: "World & National — West Asia Carrier Deployments, PM Mann Ki Baat, 11 Cr Farmer IDs & Khet Bachao", image: "assets/epaper/pages/page-2.webp" },
            { page_num: 3, title: "Jobs & Exams Desk — BPSC TRE 4.0 Closes Today, UPESSC TGT 17,735, RRB JE & NTPC Verification", image: "assets/epaper/pages/page-3.webp" },
            { page_num: 4, title: "Technology & Cyber Desk — MoRTH Orders CERT-In Audit of VAHAN/SARATHI, India Women ODI Win", image: "assets/epaper/pages/page-4.webp" },
            { page_num: 5, title: "Science & Environment — Cyclone Watch Storm Track, Port Signals & Wind Scale Specifications", image: "assets/epaper/pages/page-5.webp" },
            { page_num: 6, title: "Editorial, Explainers & Fact Checks — Data Privacy View, Cyclone/Orange Alert Explainers, Fact Checks Table", image: "assets/epaper/pages/page-6.webp" },
            { page_num: 7, title: "Sources of Record & Methodological Disclosures", image: "assets/epaper/pages/page-7.webp" }
        ],
        market_bar: [
            { name: "NIFTY 50", value: "22,600.00", change: "-0.39% (23 Oct Close)", is_up: false },
            { name: "GIFT NIFTY", value: "≈22,590", change: "Pre-Open Flat (-0.07%)", is_up: false },
            { name: "BRENT CRUDE", value: "≈$115 / bbl", change: "Elevated Volatility", is_up: false },
            { name: "JIO IPO", value: "Allotment Today", change: "Listing 28 Oct (22.19x)", is_up: true },
            { name: "FRENCH OPEN", value: "Sindhu Runner-Up", change: "An Se Young def. Sindhu", is_up: true }
        ]
    },

    lead_story: {
        id: "cyclone-bay-of-bengal",
        category: "Lead Story · Cyclone Watch",
        title: "Bay of Bengal system to become a cyclone; orange alert for Andhra Pradesh, south Odisha",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "IMD National Bulletin No. 5 (25 Oct, 11:30 IST); ANI · 25–26 Oct 2026",
        content: `A depression over the east-central Bay of Bengal was set to intensify into a deep depression on Sunday evening, IMD said. ANI quoted IMD as expecting a cyclonic storm over the west-central Bay by the morning of 26 October, and the 11:30 am national bulletin projects a severe cyclonic storm around the morning of 27 October. IMD has issued an orange cyclone alert for Andhra Pradesh and adjoining south Odisha coasts, with impact expected on 27–28 October. Cyclone warning signals are up at nine ports in Tamil Nadu and Puducherry.`,
        confirmed_box: {
            title: "WHAT IMD SAYS / WHAT IS NOT KNOWN",
            confirmed: [
                "IMD: Heavy rain is very likely in the warned areas from 25 to 27 October; seas turn very rough, then high on 26 October and very high by morning of 27 October",
                "Fishermen strictly advised to stay off the west-central, north-west and south-west Bay of Bengal from 26 to 28 October",
                "Cyclone warning signals hoisted at 9 ports across Tamil Nadu and Puducherry"
            ],
            claims: [
                "Local steps: Secondary sources report Odisha has ordered schools shut in five districts on 28 and 29 October (pending formal gazette on state portal)"
            ],
            unconfirmed: [
                "Exact landfall point and time, peak wind speed at landfall, and official evacuation figures remain subject to subsequent IMD track bulletins"
            ]
        }
    },

    jio_ipo: {
        id: "markets-reopen-jio-ipo",
        title: "Markets reopen after four straight losses; GIFT Nifty flat; Jio Platforms IPO allotment today",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "Business Standard; DSIJ; Chittorgarh; IPO Watch (25–26 Oct 2026)",
        summary: "GIFT Nifty was near 22,590 early on Monday, about 0.07% below Friday's Nifty close of 22,600, while Brent crude held near $115. Investors face September-quarter corporate earnings, crude volatility and the US Fed rate meeting on 27–28 October. Meanwhile, basis of allotment for the historic ₹30,213 crore Jio Platforms IPO is scheduled for today (26 October), ahead of Wednesday's listing.",
        data: [
            { category: "QIB (Institutional)", times: 48.50, color: "#dc2626" },
            { category: "NII (High Net-Worth)", times: 19.80, color: "#ea580c" },
            { category: "Retail Individual", times: 4.25, color: "#2563eb" },
            { category: "Overall Subscription", times: 22.19, color: "#16a34a" }
        ]
    },

    badminton_scoreboard: {
        id: "french-open-sindhu-final",
        title: "Sindhu wins first game but loses French Open Super 750 final to World No. 1 An Se Young",
        event: "French Open Super 750 · Women's Singles Final · Paris · 25 Oct 2026",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "IANS; Daijiworld; SocialNews.XYZ (25 Oct 2026)",
        players: [
            { name: "P.V. Sindhu (IND)", scores: "21 · 11 · 12", status: "Runner-Up" },
            { name: "An Se Young (KOR)", scores: "16 · 21 · 21", status: "Champion (61 min)" }
        ],
        result: "An Se Young won 16-21, 21-11, 21-21 in 61 minutes (50-match winning streak; 11-0 vs Sindhu)",
        summary: "P.V. Sindhu took the opening game 21-16 in Paris on Sunday but conceded the next two, 21-11 and 21-12, to world No. 1 An Se Young in 61 minutes. An stretched her head-to-head record against Sindhu to 11-0 and extended her winning streak to 50 matches. Sindhu missed becoming the first Indian woman since Aparna Popat in 1998 to win the French Open. In women's cricket, India Women secured their ODI series against Zimbabwe behind centuries from Harmanpreet Kaur and Deepti Sharma in a total of 328/6."
    },

    nifty_chart: {
        id: "market-preopen-review",
        title: "Nifty 50 reopens at 22,600 after 4-day slide; global eyes on US Fed 27–28 Oct meeting",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "Business Standard; DSIJ; Kotak Securities (25–26 Oct 2026)",
        summary: "After losing 2.36% last week to close at 22,600, Indian markets face a testing week with crude oil near $115/bbl, the two-day US Federal Reserve FOMC meeting starting Tuesday 27 Oct, and key corporate Q2 earnings releases. GIFT Nifty traded steady at 22,590.",
        sessions: [
            { date: "15 Oct", sensex: "74,315.61", nifty: 22997.35, nifty_str: "22,997.35", chg: "+1.66%" },
            { date: "21 Oct", sensex: "73,709.69", nifty: 22811.35, nifty_str: "22,811.35", chg: "-0.81%" },
            { date: "22 Oct", sensex: "73,249.39", nifty: 22687.65, nifty_str: "22,687.65", chg: "-0.54%" },
            { date: "23 Oct", sensex: "73,123.83", nifty: 22600.00, nifty_str: "22,600.00", chg: "-0.39%" },
            { date: "26 Oct (Pre)", sensex: "Indicated Flat", nifty: 22590.00, nifty_str: "22,590 (GIFT)", chg: "-0.07%" }
        ]
    },

    jobs_table: [
        { recruitment: "BPSC TRE 4.0 Teacher Recruitment", posts: "32,388", key_date: "LAST DAY: Online applications close TODAY, 26 October 2026!", site: "bpsc.bih.nic.in", tag: "CLOSING TODAY" },
        { recruitment: "UPESSC UP TGT Teacher (Advt 07/2026)", posts: "17,735", key_date: "16,193 Balak + 1,542 Balika. Apply 24 Oct to 23 Nov.", site: "upessc.gov.in", tag: "VERIFIED" },
        { recruitment: "RRB JE, DMS, CMA (CEN 04/2026)", posts: "4,029", key_date: "Admit cards & city slip out; CBT-1 begins 27–28 Oct.", site: "rrbcdg.gov.in", tag: "REPORTED" },
        { recruitment: "CDAC Project Engineers & Officers", posts: "951", key_date: "Online application window closes TODAY, 26 October.", site: "cdac.in", tag: "CLOSING TODAY" },
        { recruitment: "UPPSC Staff Nurse 2026", posts: "Staff Nurse", key_date: "Prelims result declared; Mains exam registration begins.", site: "uppsc.up.nic.in", tag: "RESULT OUT" },
        { recruitment: "RRB NTPC Graduate (CEN 06/2026)", posts: "3,548", key_date: "Graduate level posts. Application window closes 6 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "RRB NTPC Undergraduate (CEN 07/2026)", posts: "1,688", key_date: "12th pass posts. Application window closes 13 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "Supreme Court Court Master (Shorthand)", posts: "20", key_date: "Level 11 (₹67,700). Applications 25 Oct to 15 Nov.", site: "main.sci.gov.in", tag: "VERIFY" },
        { recruitment: "MP High Court Staff Recruitment", posts: "418", key_date: "Online applications close tomorrow, 27 Oct.", site: "mphc.gov.in", tag: "CLOSING SOON" },
        { recruitment: "ITBP HC (Motor Mechanic)", posts: "21", key_date: "Online applications close tomorrow, 27 Oct.", site: "itbpolice.nic.in", tag: "CLOSING SOON" },
        { recruitment: "UCO Bank Apprentices", posts: "530", key_date: "Online registration window closes 29 Oct.", site: "ucobank.com", tag: "VERIFY" },
        { recruitment: "Bihar STET (Secondary Teacher)", posts: "Eligibility", key_date: "Admit cards active; exams underway through 20 Nov.", site: "bsebstet.com", tag: "VERIFY" },
        { recruitment: "HPSC Food Safety Officer (Advt 25/2026)", posts: "45", key_date: "Closed 19 Oct. Candidates warned to verify any reopening claims on hpsc.gov.in.", site: "hpsc.gov.in", tag: "CAUTION" },
        { recruitment: "CBSE Class 10 & 12 LOC Registration", posts: "Boards", key_date: "School LOC portal active; date sheets pending official announcement.", site: "cbse.gov.in", tag: "VERIFY" },
        { recruitment: "RBI Pharmacist & DGQA Tech", posts: "22+", key_date: "RBI deadline 3 Nov. DGQA offline form closes 6 Nov.", site: "rbi.org.in / dgqa.gov.in", tag: "VERIFY" }
    ],

    fact_checks: [
        { claim: "Khet Bachao Abhiyaan launch date and place", finding: "Our 24–25 Oct editions stated 24 Oct at 'Tarawadi'. Organiser, GS Times and local reports confirm 22 Oct at Taraori, Karnal. Corrected in this edition." },
        { claim: "Bay of Bengal Cyclone timing", finding: "ANI quotes IMD as expecting a cyclonic storm by morning of 26 Oct; IMD National Bulletin No. 5 projects severe cyclonic storm around morning of 27 Oct. Track updates continuously." },
        { claim: "Brent crude price levels", finding: "Reports across 25–26 Oct range from $110 to $117 per barrel due to contract settlement timing vs real-time quotes." },
        { claim: "BTSC Food Safety Officer vacancy count", finding: "One aggregator listed 105 posts, another 139. Candidates must rely strictly on the official BTSC advertisement." },
        { claim: "RRB NTPC post figures", finding: "Official CEN notifications: Graduate (CEN 06/2026) has 3,548 posts; Undergraduate (CEN 07/2026) has 1,688 posts. Older combined viral figure of 5,236 is inaccurate." },
        { claim: "Odisha school closures (28–29 Oct)", finding: "Reported by secondary outlet Nation Path News for 5 coastal districts; no official government gazette order issued on state portal as of morning 26 Oct." },
        { claim: "Voter-roll deletions discrepancy", finding: "Reports cite 130 million (NPR) versus 12 crore (other outlets); Election Commission has not issued a single consolidated all-India aggregate figure." }
    ],

    articles: [
        {
            id: "world-iran-trump-statement",
            category: "World News · West Asia",
            title: "Iran: Trump says 'no strike today' but keeps military options open; naval blockade continues",
            tag: "REPORTED",
            tag_color: "blue",
            source: "The National; India TV; ABC News; Arab Times · 25–26 Oct 2026",
            body: "Donald Trump said on Sunday he has 'a decision to make' regarding Iran and that 'there will not be a strike today', after stating on Saturday that the United States could strike as early as Sunday or negotiate a deal. The White House affirmed the naval blockade remains in full force. A third US aircraft carrier strike group has entered the Persian Gulf region, and US diplomatic and military staff have been directed not to utilize Saudi airports without explicit authorisation. ABC News cited Israeli officials indicating potential strike plans following the 3 November US midterms."
        },
        {
            id: "tech-morth-vahan-certin-audit",
            category: "Cybersecurity & Technology",
            title: "MoRTH orders emergency CERT-In security audit of VAHAN and SARATHI national vehicle portals",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "Financial Express; Cyber Beat; TechPortal · 25–26 Oct 2026",
            body: "The Ministry of Road Transport and Highways (MoRTH) ordered an urgent CERT-In cybersecurity audit after reports surfaced that vehicle-owner records and licence database entries from VAHAN and SARATHI were illicitly offered on dark web forums for nominal sums. RTI findings reveal tens of thousands of private commercial entities had historically been granted portal API credentials. The ministry instructed all state transport departments to review access tokens and implement stricter multi-factor access protocols."
        },
        {
            id: "national-pm-mann-ki-baat-139",
            category: "National · Governance",
            title: "PM Modi warns of 'Digital Arrest' cyber gangs, highlights space startups in 139th Mann Ki Baat",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "DD News; PIB; All India Radio · 25 Oct 2026",
            body: "In the 139th episode of Mann Ki Baat, Prime Minister Narendra Modi alerted citizens against sophisticated cyber fraud known as 'Digital Arrest', where fraudsters impersonate law enforcement over video calls. Modi explained that no government agency ever arrests individuals over Skype or phone calls and advised citizens to 'Stop, Think, and Take Action' by dialling 1930. He also commended India's burgeoning space tech startups and urged support for indigenous artisans ahead of the festival season."
        },
        {
            id: "agri-digital-farmer-ids",
            category: "Agriculture & Rural Economy",
            title: "Digital Agriculture Mission generates over 11 crore Digital Farmer IDs across 14 states",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "Krishi Jagran; PIB Delhi; Ministry of Agriculture · 25 Oct 2026",
            body: "Under the Centre's Digital Agriculture Mission, over 11 crore verified Digital Farmer IDs have now been created. The digital registry links land records, PM-KISAN database entries, crop cultivation patterns, and soil health cards, enabling seamless Direct Benefit Transfer (DBT) and streamlined access to institutional credit without intermediaries."
        },
        {
            id: "editorial-data-privacy-view",
            category: "Editorial · RozgarOne View",
            title: "Data that is sold cheaply was first handed out freely: The lessons of VAHAN and SBI leaks",
            tag: "OPINION",
            tag_color: "purple",
            source: "The RozgarOne Daily Editorial Board · 26 Oct 2026",
            body: "Within a single week, disclosure that customer records were located on the dark web and the transport ministry's audit of VAHAN underscore an inescapable reality: personal citizen data is only as secure as the weakest third-party credential granted access to it. RTI records demonstrate thousands of commercial entities held credentials to public databases. Access rules on paper are not technical controls; ministries and banks must immediately audit token usage and notify affected individuals."
        },
        {
            id: "hpsc-food-safety-warning",
            category: "Jobs Desk · Fraud Alert",
            title: "Panchkula: check HPSC food-safety posts on hpsc.gov.in before paying any third-party fee",
            tag: "CAUTION",
            tag_color: "amber",
            source: "PW; Testbook; SarkariResult alerts · 25–26 Oct 2026",
            body: "HPSC's recruitment for 45 Food Safety Officer posts (Advt 25/2026) officially closed on 19 October. Aggregator claims suggesting applications have reopened from 22–28 October remain unverified on the official Commission portal. Candidates are strictly warned not to make fee payments to unauthorized intermediaries."
        }
    ]
};
"""

with open('frontend/epaper_data.js', 'w', encoding='utf-8') as f:
    f.write(epaper_data_js)
print("[OK] Successfully generated frontend/epaper_data.js for 26 Oct 2026")

# ==========================================================
# 2. UPDATE FRONTEND/NEWS.HTML STATIC TEXT & METADATA
# ==========================================================

with open('frontend/news.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Update title & meta tags
html = html.replace('25 October 2026', '26 October 2026')
html = html.replace('Sunday, 25 October 2026', 'Monday, 26 October 2026')
html = html.replace('rozgarone-daily-25-oct-2026.pdf', 'rozgarone-daily-26-oct-2026.pdf')
html = html.replace('25 oct 2026', '26 oct 2026')
html = html.replace('25 Oct 2026', '26 Oct 2026')

# Replace Masthead Financial Ticker Strip
ticker_pattern = re.compile(r'<!-- Masthead Financial Ticker Strip -->.*?</div>\s*</div>\s*<!-- E-Paper Action Bar', re.DOTALL)
new_ticker_html = """<!-- Masthead Financial Ticker Strip -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 sm:gap-4 py-3 border-b border-slate-200 dark:border-slate-800 text-xs">
                <div class="p-2 sm:p-2.5 bg-slate-50 dark:bg-slate-800/60 rounded-xl text-center">
                    <div class="text-[10px] font-bold text-slate-400 uppercase">NIFTY 50 (CLOSE 23 OCT)</div>
                    <div class="text-xs sm:text-sm font-black text-rose-600">22,600.00 ▼0.39% (Wk -2.36%)</div>
                </div>
                <div class="p-2 sm:p-2.5 bg-slate-50 dark:bg-slate-800/60 rounded-xl text-center">
                    <div class="text-[10px] font-bold text-slate-400 uppercase">GIFT NIFTY (PRE-OPEN)</div>
                    <div class="text-xs sm:text-sm font-black text-slate-700 dark:text-slate-200">≈22,590 (Flat / -0.07%)</div>
                </div>
                <div class="p-2 sm:p-2.5 bg-slate-50 dark:bg-slate-800/60 rounded-xl text-center">
                    <div class="text-[10px] font-bold text-slate-400 uppercase">BRENT CRUDE / FED</div>
                    <div class="text-xs sm:text-sm font-black text-amber-600">≈$115 &bull; US Fed Meets 27–28</div>
                </div>
                <div class="p-2 sm:p-2.5 bg-slate-50 dark:bg-slate-800/60 rounded-xl text-center">
                    <div class="text-[10px] font-bold text-slate-400 uppercase">FRENCH OPEN FINAL</div>
                    <div class="text-xs sm:text-sm font-black text-blue-600">Sindhu Runner-Up (An Won)</div>
                </div>
            </div>"""

if ticker_pattern.search(html):
    html = ticker_pattern.sub(new_ticker_html + "\n\n            <!-- E-Paper Action Bar", html)
    print("[OK] Replaced Masthead Financial Ticker")

# Replace Lead Story Article with Bay of Bengal Cyclone
lead_pattern = re.compile(r'<!-- 2\. LEAD STORY:.*?<!-- ============================================================== -->\s*<!-- 3\. INTERACTIVE CHARTS', re.DOTALL)
new_lead_html = """<!-- 2. LEAD STORY: BAY OF BENGAL CYCLONE ALERT -->
            <!-- ============================================== -->
            <article id="story-cyclone-alert" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-5 sm:p-8 shadow-sm">
                <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                    <!-- Left: Lead Article Text (8 cols) -->
                    <div class="lg:col-span-8 space-y-3">
                        <div class="flex flex-wrap items-center gap-2">
                            <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-rose-600 text-white">LEAD STORY &bull; CYCLONE WATCH</span>
                            <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">CONFIRMED</span>
                            <span class="text-xs text-slate-500">Edition Page 1 &bull; 26 Oct 2026</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl lg:text-4xl font-black font-newspaper text-slate-950 dark:text-white leading-tight">
                            Bay of Bengal system to become a cyclone; orange alert for Andhra Pradesh, south Odisha
                        </h2>
                        <p class="text-sm sm:text-base text-slate-700 dark:text-slate-300 leading-relaxed font-normal">
                            A depression over the east-central Bay of Bengal was set to intensify into a deep depression on Sunday evening, IMD said. ANI quoted IMD as expecting a cyclonic storm over the west-central Bay by the morning of 26 October, and the 11:30 am national bulletin projects a severe cyclonic storm around the morning of 27 October. IMD has issued an orange cyclone alert for Andhra Pradesh and adjoining south Odisha coasts, with impact expected on 27–28 October. Cyclone warning signals are up at nine ports in Tamil Nadu and Puducherry.
                        </p>
                        <div class="pt-2 text-xs text-slate-500 dark:text-slate-400 font-medium border-t border-slate-100 dark:border-slate-800 flex items-center justify-between">
                            <span><strong>Reported Source:</strong> IMD National Bulletin No. 5 (25 Oct, 11:30 IST); ANI &bull; 25–26 Oct 2026</span>
                            <button onclick="copyStoryLink('story-cyclone-alert')" class="text-blue-600 hover:underline font-bold text-xs flex items-center gap-1 shrink-0">🔗 Copy Link</button>
                        </div>
                    </div>

                    <!-- Right: Confirmed / What is Not Known Sidebar (4 cols) -->
                    <div class="lg:col-span-4 bg-amber-50/80 dark:bg-slate-800/80 border border-amber-200 dark:border-amber-900/40 rounded-2xl p-5 space-y-4">
                        <div class="flex items-center gap-2 border-b border-amber-200 dark:border-amber-900/50 pb-2">
                            <span class="text-base">🌪️</span>
                            <h3 class="text-xs font-black uppercase tracking-wider text-amber-950 dark:text-amber-200">WHAT IMD SAYS / WHAT IS NOT KNOWN</h3>
                        </div>
                        
                        <div class="space-y-1.5">
                            <h4 class="text-xs font-bold text-emerald-700 dark:text-emerald-400 flex items-center gap-1">
                                <span>✓</span> IMD Official Directives:
                            </h4>
                            <p class="text-[11px] text-slate-700 dark:text-slate-300 leading-snug">
                                Heavy rain very likely in warned coastal zones 25 to 27 October; seas turn very rough to high on 26 Oct and very high by morning of 27 Oct. Fishermen warned to stay off west-central, north-west, and south-west Bay from 26 to 28 Oct.
                            </p>
                        </div>

                        <div class="space-y-1.5">
                            <h4 class="text-xs font-bold text-amber-700 dark:text-amber-400 flex items-center gap-1">
                                <span>⚠</span> Local Precautionary Steps:
                            </h4>
                            <p class="text-[11px] text-slate-700 dark:text-slate-300 leading-snug">
                                Secondary sources report Odisha has ordered schools shut in five coastal districts on 28 and 29 October. Official state portal gazette notification awaited.
                            </p>
                        </div>

                        <div class="space-y-1.5">
                            <h4 class="text-xs font-bold text-indigo-700 dark:text-indigo-400 flex items-center gap-1">
                                <span>ℹ</span> Operational Unknowns:
                            </h4>
                            <p class="text-[11px] text-slate-700 dark:text-slate-300 leading-snug">
                                Exact landfall point and time, peak wind speed at landfall, and official evacuation figures remain subject to upcoming IMD forecast tracks.
                            </p>
                        </div>
                    </div>
                </div>
            </article>

            <!-- ============================================================== -->
            <!-- 3. INTERACTIVE CHARTS"""

if lead_pattern.search(html):
    html = lead_pattern.sub(new_lead_html, html)
    print("[OK] Replaced Lead Story with Bay of Bengal Cyclone Alert")

# Replace Sports Article (previously T20I match) with Sindhu French Open Final
sports_pattern = re.compile(r'<!-- CHART 2: CHRISTCHURCH T20I.*?<!-- CHART 3: NIFTY 50', re.DOTALL)
new_sports_html = """<!-- STORY 2: BADMINTON FRENCH OPEN SUPER 750 FINAL -->
                <article id="story-french-open" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-5 sm:p-7 shadow-sm flex flex-col justify-between">
                    <div>
                        <div class="flex items-center justify-between mb-3">
                            <div class="flex items-center gap-2">
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-red-600 text-white">SPORTS &bull; BADMINTON</span>
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">CONFIRMED</span>
                            </div>
                            <span class="text-xs text-slate-400">Paris &bull; 25 Oct 2026</span>
                        </div>
                        <h3 class="text-xl sm:text-2xl font-black font-newspaper text-slate-950 dark:text-white mb-2">
                            Sindhu takes first game but falls to World No. 1 An Se Young in French Open Final
                        </h3>
                        <p class="text-xs text-slate-600 dark:text-slate-300 leading-relaxed font-normal mb-4">
                            P.V. Sindhu took the opening game 21-16 in Paris on Sunday but conceded the next two, 21-11 and 21-12, to South Korea's World No. 1 An Se Young in 61 minutes. An stretched her head-to-head record against Sindhu to 11-0 and extended her winning streak to 50 matches. In women's cricket, India Women secured the ODI series against Zimbabwe behind twin centuries from Harmanpreet Kaur and Deepti Sharma in a total of 328/6.
                        </p>

                        <!-- Scorecard Visual Card -->
                        <div class="bg-slate-50 dark:bg-slate-800/80 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-700/60 space-y-3">
                            <div class="text-[10px] font-black text-slate-400 uppercase tracking-wider flex items-center justify-between">
                                <span>FRENCH OPEN SUPER 750 &bull; WOMEN'S SINGLES FINAL</span>
                                <span class="text-emerald-600 dark:text-emerald-400 font-bold">MATCH TIME: 61 MIN</span>
                            </div>
                            <div class="space-y-2">
                                <div class="flex items-center justify-between p-2 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                                    <div class="flex items-center gap-2">
                                        <span class="text-sm">🇮🇳</span>
                                        <span class="text-xs font-bold text-slate-900 dark:text-white">P.V. Sindhu (IND)</span>
                                    </div>
                                    <div class="text-xs font-mono font-black text-slate-700 dark:text-slate-300">21 &nbsp; 11 &nbsp; 12 <span class="text-[10px] text-slate-400 font-normal ml-1.5">(Runner-Up)</span></div>
                                </div>
                                <div class="flex items-center justify-between p-2 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                                    <div class="flex items-center gap-2">
                                        <span class="text-sm">🇰🇷</span>
                                        <span class="text-xs font-bold text-slate-900 dark:text-white">An Se Young (KOR)</span>
                                    </div>
                                    <div class="text-xs font-mono font-black text-emerald-600">16 &nbsp; 21 &nbsp; 21 <span class="text-[10px] text-emerald-600 font-bold ml-1.5">(Winner)</span></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </article>
            </div>

            <!-- ============================================================== -->
            <!-- CHART 3: NIFTY 50"""

if sports_pattern.search(html):
    html = sports_pattern.sub(new_sports_html, html)
    print("[OK] Replaced Christchurch T20I with French Open Badminton Final")

# Replace Explainers under Fact Checks to include Cyclone Categories, Orange Alert & GIFT Nifty
explainers_pattern = re.compile(r'<!-- Explainers Grid -->.*?<!-- Fact Checks Table -->', re.DOTALL)
new_explainers_html = """<!-- Explainers Grid -->
                <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div class="p-4 bg-slate-50 dark:bg-slate-800/60 rounded-2xl border border-slate-200/80 dark:border-slate-700/60 space-y-2">
                        <span class="text-[10px] font-black uppercase tracking-wider text-blue-600 dark:text-blue-400">EXPLAINER &bull; METEOROLOGY</span>
                        <h4 class="text-sm font-bold text-slate-900 dark:text-white">What Cyclone Categories Mean</h4>
                        <p class="text-xs text-slate-600 dark:text-slate-300 leading-relaxed">
                            IMD grades systems by sustained wind speed: Depression (31–49 km/h), Deep Depression (50–61 km/h), Cyclonic Storm (62–88 km/h), and Severe Cyclonic Storm (89–117 km/h), with higher peak gusts.
                        </p>
                    </div>

                    <div class="p-4 bg-slate-50 dark:bg-slate-800/60 rounded-2xl border border-slate-200/80 dark:border-slate-700/60 space-y-2">
                        <span class="text-[10px] font-black uppercase tracking-wider text-amber-600 dark:text-amber-400">EXPLAINER &bull; DISASTER PROTOCOL</span>
                        <h4 class="text-sm font-bold text-slate-900 dark:text-white">What an &ldquo;Orange&rdquo; Alert Means</h4>
                        <p class="text-xs text-slate-600 dark:text-slate-300 leading-relaxed">
                            IMD's colour code Orange signifies &ldquo;Be Prepared&rdquo;: authorities must be staged to act and public should monitor local alerts. It is a state of high vigilance, not an automatic evacuation order by itself.
                        </p>
                    </div>

                    <div class="p-4 bg-slate-50 dark:bg-slate-800/60 rounded-2xl border border-slate-200/80 dark:border-slate-700/60 space-y-2">
                        <span class="text-[10px] font-black uppercase tracking-wider text-emerald-600 dark:text-emerald-400">EXPLAINER &bull; FINANCIAL MARKETS</span>
                        <h4 class="text-sm font-bold text-slate-900 dark:text-white">What GIFT Nifty Tells You</h4>
                        <p class="text-xs text-slate-600 dark:text-slate-300 leading-relaxed">
                            GIFT Nifty is an index futures contract traded in GIFT City before regular domestic market hours. It indicates broader overnight sentiment and opening mood, but does not guarantee the cash index opening level.
                        </p>
                    </div>
                </div>

                <!-- Fact Checks Table -->"""

if explainers_pattern.search(html):
    html = explainers_pattern.sub(new_explainers_html, html)
    print("[OK] Replaced Explainers with Cyclone, Orange Alert & GIFT Nifty")

with open('frontend/news.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("[OK] Successfully updated frontend/news.html with Monday 26 Oct 2026 edition")
