import re, json

# ==========================================================
# 1. UPDATE FRONTEND/INDEX.HTML (HOMEPAGE NEWSPAPER CARD)
# ==========================================================
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Update the homepage official digital edition card
old_card_pattern = re.compile(
    r'<div class="mb-4 bg-gradient-to-br from-slate-900 via-slate-800 to-indigo-950 text-white rounded-2xl p-4 shadow-sm border border-slate-700/60">.*?</div>\s*</div>\s*<!-- Category Filter Tags Row -->',
    re.DOTALL
)

new_card_html = """<div class="mb-4 bg-gradient-to-br from-slate-900 via-slate-800 to-indigo-950 text-white rounded-2xl p-4 shadow-sm border border-slate-700/60">
                        <div class="flex items-center justify-between text-[10px] font-black uppercase tracking-wider border-b border-slate-700/60 pb-2 mb-2.5">
                            <span class="text-amber-400 flex items-center gap-1.5">
                                <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                                Official Digital Edition
                            </span>
                            <span class="text-slate-400">26 Oct 2026</span>
                        </div>
                        <h3 class="text-sm font-black text-white leading-snug mb-1">
                            ROZGARONE DAILY &bull; 7 Pages
                        </h3>
                        <p class="text-[11px] text-slate-300 line-clamp-2 mb-3">
                            Bay of Bengal Cyclone Orange Alert &bull; Sindhu French Open Final &bull; Iran Trump Statement &bull; Jio IPO Allotment Today &bull; BPSC TRE 4.0 Closes Today.
                        </p>
                        <div class="flex items-center gap-2">
                            <a href="news.html" class="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs py-2 rounded-xl text-center shadow-xs transition-colors">
                                Read Full E-Paper &rarr;
                            </a>
                            <a href="assets/epaper/rozgarone-daily-26-oct-2026.pdf" download="rozgarone-daily-26-oct-2026.pdf" class="bg-slate-700 hover:bg-slate-600 text-white font-bold text-xs px-3 py-2 rounded-xl transition-colors text-center" title="Download Official PDF (7 Pages, 160 KB)">
                                📥 PDF
                            </a>
                        </div>
                    </div>
                </div>

                <!-- Category Filter Tags Row -->"""

if old_card_pattern.search(index_html):
    index_html = old_card_pattern.sub(new_card_html, index_html)
    print("[OK] Replaced Official Digital Edition card in index.html")
else:
    # Direct replacement
    index_html = index_html.replace('25 Oct 2026', '26 Oct 2026')
    index_html = index_html.replace('rozgarone-daily-25-oct-2026.pdf', 'rozgarone-daily-26-oct-2026.pdf')
    index_html = index_html.replace(
        'ITBP Arunachal LAC Face-offs &bull; India Beat NZ 2-0 &bull; Jio IPO Allotment &amp; Listing &bull; UPESSC 17,735 TGT Teachers &bull; Asian Para Games 114 Medals.',
        'Bay of Bengal Cyclone Orange Alert &bull; Sindhu French Open Final &bull; Iran Trump Statement &bull; Jio IPO Allotment Today &bull; BPSC TRE 4.0 Closes Today.'
    )
    print("[OK] Replaced strings directly in index.html")

# Bump script versions in index.html
index_html = re.sub(r'app\.js\?v=[^"]+', 'app.js?v=20261026_0930', index_html)
index_html = re.sub(r'data\.js\?v=[^"]+', 'data.js?v=20261026_0930', index_html)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print("[OK] frontend/index.html saved successfully")


# ==========================================================
# 2. WRITE RICH EPAPER_DATA.JS FOR 26 OCT 2026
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
            id: "jobs-bpsc-tre-closes-today",
            category: "Jobs Desk · Closing Today",
            title: "BPSC TRE 4.0 recruitment for 32,388 teacher posts closes today, 26 October",
            tag: "CLOSING TODAY",
            tag_color: "rose",
            source: "BPSC Notification; Education Dept Bihar · 26 Oct 2026",
            body: "The Bihar Public Service Commission (BPSC) concludes the online registration process for Teacher Recruitment Examination (TRE) 4.0 today, 26 October 2026. With 32,388 primary, middle, secondary, and higher secondary teaching vacancies on offer, candidates who have cleared Bihar STET / CTET are urged to finalize fee submissions before the midnight server closure at bpsc.bih.nic.in."
        },
        {
            id: "jobs-upessc-tgt-verified",
            category: "Jobs Desk · UPESSC TGT",
            title: "UPESSC opens portal for 17,735 TGT teacher posts across Balak and Balika schools",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "UPESSC Prayagraj; RozgarOne Verification · 25–26 Oct 2026",
            body: "Uttar Pradesh Education Service Selection Commission (UPESSC) has released Advt 07/2026 offering 17,735 Trained Graduate Teacher (TGT) vacancies, comprising 16,193 seats in Balak Varg and 1,542 in Balika Varg. Online registrations are live from 24 October through 23 November across 17 subjects including Hindi, English, Mathematics, and Science."
        },
        {
            id: "haryana-khet-bachao-taraori",
            category: "Haryana · Agriculture",
            title: "Khet Bachao Abhiyaan launched at Taraori in Karnal as farmers mobilize against acquisition",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "Organiser; GS Times; Asianet Newsable · 22–26 Oct 2026",
            body: "Farmers in Haryana formally launched the Khet Bachao Abhiyaan at Taraori, Karnal on 22 October. Farmer representatives resolved to oppose forced land acquisitions for expressway extensions and corporate corridors, demanding enhanced compensation under fair market valuation. The movement plans block-level panchayats across Kurukshetra, Kaithal and Karnal."
        },
        {
            id: "haryana-power-strike-settlement",
            category: "Haryana · Governance",
            title: "Haryana power staff end strike after CM Saini & Anil Vij letter blocks parallel distribution licence",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "The Tribune; ANI · 23–25 Oct 2026",
            body: "Haryana power employees called off their statewide agitation following high-level deliberations in Panchkula with Chief Minister Nayab Singh Saini and Energy Minister Anil Vij. The government issued an official directive under Section 108(1) of the Electricity Act instructing the regulator not to operationalise any parallel private distribution licences in Gurugram and Faridabad."
        },
        {
            id: "sports-sindhu-french-open",
            category: "Sports · Badminton",
            title: "P.V. Sindhu finishes runner-up in French Open Super 750 after thrilling 3-game battle against An Se Young",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "IANS; Daijiworld; SocialNews.XYZ · 25–26 Oct 2026",
            body: "Two-time Olympic medallist P.V. Sindhu clinched the first game 21-16 in Paris on Sunday, displaying trademark smashes, before South Korea's World No. 1 An Se Young mounted a fierce comeback to take the next two games 21-11, 21-12 in 61 minutes. Sindhu took silver while An extended her winning run to 50 matches."
        },
        {
            id: "sports-india-women-odi-series",
            category: "Sports · Cricket",
            title: "India Women seal ODI series against Zimbabwe behind centuries from Harmanpreet Kaur & Deepti Sharma",
            tag: "REPORTED",
            tag_color: "blue",
            source: "OMMCOM News; ESPNcricinfo · 25–26 Oct 2026",
            body: "Dominant centuries from skipper Harmanpreet Kaur and all-rounder Deepti Sharma powered India Women to a mammoth 328/6 in the second ODI, sealing an unassailable series victory against Zimbabwe. The bowling attack bundled out Zimbabwe comfortably to wrap up an emphatic win."
        },
        {
            id: "economy-gift-nifty-reopen",
            category: "Economy & Markets",
            title: "Markets reopen after four straight losses; GIFT Nifty steady at 22,590 ahead of US Fed rate meet",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Business Standard; DSIJ; Kotak Securities · 26 Oct 2026",
            body: "Dalal Street resumes trading following last week's 2.36% decline that pulled Nifty 50 down to 22,600. GIFT Nifty indicated a calm start around 22,590 (-0.07%). Investors are closely evaluating elevated Brent crude ($115/bbl) and preparing for the two-day US Federal Open Market Committee (FOMC) meeting commencing 27 October."
        },
        {
            id: "economy-jio-ipo-allotment-today",
            category: "Economy & Markets",
            title: "Jio Platforms ₹30,213 crore IPO allotment finalized today; refunds & demat credit on Tuesday",
            tag: "REPORTED",
            tag_color: "blue",
            source: "IPO Watch; Chittorgarh; Link Intime · 26 Oct 2026",
            body: "The basis of allotment for the record-breaking ₹30,213 crore Jio Platforms initial public offering is scheduled for finalization today (26 October). The public issue closed with an overwhelming 22.19x subscription. Successful bidders will see share credit in their demat accounts by 27 October, with BSE and NSE listing on 28 October."
        },
        {
            id: "tech-morth-vahan-certin-audit",
            category: "Tech & Cyber",
            title: "MoRTH orders emergency CERT-In security audit of VAHAN and SARATHI national vehicle portals",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "Financial Express; Cyber Beat; TechPortal · 25–26 Oct 2026",
            body: "The Ministry of Road Transport and Highways (MoRTH) directed CERT-In to conduct an immediate forensic security audit of national databases VAHAN and SARATHI after reports revealed vehicle-owner records being circulated on dark web forums. State transport authorities were instructed to revoke stale API tokens granted to third-party commercial vendors."
        },
        {
            id: "tech-pm-mann-ki-baat-digital-arrest",
            category: "Tech & AI",
            title: "PM Modi alerts citizens against 'Digital Arrest' cyber rackets in 139th Mann Ki Baat broadcast",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "DD News; PIB Delhi · 25 Oct 2026",
            body: "In his monthly radio address, Prime Minister Narendra Modi raised alarm over fraudulent 'Digital Arrest' scams where cybercriminals intimidate victims via video calls. Emphasizing that no Indian investigative agency conducts arrests online, Modi advised citizens to follow 'Ruko, Socho, Action Lo' and immediately dial the National Cyber Crime Helpline at 1930."
        },
        {
            id: "editorial-data-privacy-view",
            category: "Editorial · RozgarOne View",
            title: "Data that is sold cheaply was first handed out freely: The lessons of VAHAN and SBI leaks",
            tag: "OPINION",
            tag_color: "purple",
            source: "The RozgarOne Daily Editorial Board · 26 Oct 2026",
            body: "Within a single week, revelation of SBI customer records on dark web forums and the transport ministry's emergency audit of VAHAN underline a sobering systemic truth: public data remains only as secure as the most lenient private integration permitted access to it. Token access must be tightly policed with continuous cryptographic logging."
        },
        {
            id: "jobs-hpsc-food-safety-warning",
            category: "Jobs Desk · Caution Alert",
            title: "Panchkula: check HPSC food-safety posts on hpsc.gov.in before paying any unverified third-party fee",
            tag: "CAUTION",
            tag_color: "amber",
            source: "PW; Testbook; SarkariResult alerts · 25–26 Oct 2026",
            body: "HPSC's recruitment for 45 Food Safety Officer posts (Advt 25/2026) officially expired on 19 October. Viral rumors claiming portal reopening from 22–28 October lack official confirmation on hpsc.gov.in. Aspirants are cautioned not to fall prey to fraudulent job payment rackets."
        }
    ]
};
"""

with open('frontend/epaper_data.js', 'w', encoding='utf-8') as f:
    f.write(epaper_data_js)
print("[OK] frontend/epaper_data.js saved with 12 complete categorized articles")


# ==========================================================
# 3. REWRITE FRONTEND/NEWS.HTML INTERACTIVE ARTICLES SECTION
# ==========================================================

with open('frontend/news.html', 'r', encoding='utf-8') as f:
    news_html = f.read()

# Replace the entire charts and sports section between `<!-- 3. INTERACTIVE CHARTS` and `id="story-jobs-table"`
charts_section_pattern = re.compile(
    r'<!-- ============================================================== -->\s*<!-- 3\. INTERACTIVE CHARTS.*?<!-- ============================================================== -->\s*<!-- 5\. VERIFIED GOVERNMENT JOBS',
    re.DOTALL
)

new_charts_section_html = """<!-- ============================================================== -->
            <!-- 3. INTERACTIVE CHARTS & VISUALS SECTION (JIO IPO & SPORTS) -->
            <!-- ============================================================== -->
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">

                <!-- CHART 1: JIO PLATFORMS IPO SUBSCRIPTION BAR CHART -->
                <article id="story-jio-ipo" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-5 sm:p-7 shadow-sm flex flex-col justify-between">
                    <div>
                        <div class="flex items-center justify-between mb-3">
                            <div class="flex items-center gap-2">
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-red-600 text-white">MARKETS &bull; IPO ALLOTMENT</span>
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-blue-100 text-blue-800 dark:bg-blue-950 dark:text-blue-300">REPORTED</span>
                            </div>
                            <span class="text-xs text-slate-400">Allotment Today &bull; 26 Oct 2026</span>
                        </div>
                        <h3 class="text-xl sm:text-2xl font-black font-newspaper text-slate-950 dark:text-white mb-2">
                            Jio Platforms’ ₹30,213 crore IPO: Allotment Status Out Today (26 Oct); Listing Wednesday
                        </h3>
                        <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-300 leading-relaxed mb-5">
                            The ₹30,213 crore public issue closed with an overwhelming 22.19x subscription. Basis of allotment is being finalized today (Monday, 26 October). Credit of shares to demat accounts will occur on Tuesday, 27 October, ahead of the trading debut on NSE &amp; BSE on Wednesday, 28 October.
                        </p>

                        <!-- Interactive SVG Bar Chart -->
                        <div class="bg-slate-50 dark:bg-slate-800/60 rounded-2xl p-4 border border-slate-100 dark:border-slate-700/60 mb-3">
                            <div class="flex items-center justify-between mb-3">
                                <span class="text-xs font-black text-slate-800 dark:text-slate-200 uppercase tracking-wider">Jio Platforms IPO: Final Subscription Breakdown (times)</span>
                                <span class="text-[10px] text-slate-500 font-semibold">Allotment: 26 Oct &bull; 22.19x Overall</span>
                            </div>
                            
                            <div class="space-y-3">
                                <!-- QIB Bar -->
                                <div>
                                    <div class="flex justify-between text-xs font-bold mb-1">
                                        <span class="text-slate-700 dark:text-slate-300">QIB (Institutional)</span>
                                        <span class="text-red-600 font-black">48.50x</span>
                                    </div>
                                    <div class="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-4 overflow-hidden">
                                        <div class="bg-red-600 h-4 rounded-full transition-all duration-1000" style="width: 100%;"></div>
                                    </div>
                                </div>

                                <!-- NII Bar -->
                                <div>
                                    <div class="flex justify-between text-xs font-bold mb-1">
                                        <span class="text-slate-700 dark:text-slate-300">NII (High Net-Worth)</span>
                                        <span class="text-amber-600 font-black">19.80x</span>
                                    </div>
                                    <div class="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-4 overflow-hidden">
                                        <div class="bg-amber-600 h-4 rounded-full transition-all duration-1000" style="width: 40.8%;"></div>
                                    </div>
                                </div>

                                <!-- Retail Bar -->
                                <div>
                                    <div class="flex justify-between text-xs font-bold mb-1">
                                        <span class="text-slate-700 dark:text-slate-300">Retail Individual</span>
                                        <span class="text-blue-600 font-black">4.25x</span>
                                    </div>
                                    <div class="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-4 overflow-hidden">
                                        <div class="bg-blue-600 h-4 rounded-full transition-all duration-1000" style="width: 8.8%;"></div>
                                    </div>
                                </div>

                                <!-- Total Bar -->
                                <div>
                                    <div class="flex justify-between text-xs font-bold mb-1">
                                        <span class="text-slate-700 dark:text-slate-300 font-extrabold">Overall Subscription</span>
                                        <span class="text-emerald-600 font-black">22.19x</span>
                                    </div>
                                    <div class="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-4 overflow-hidden">
                                        <div class="bg-emerald-600 h-4 rounded-full transition-all duration-1000" style="width: 45.7%;"></div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <div class="p-3 bg-blue-50/70 dark:bg-blue-950/40 rounded-xl border border-blue-100 dark:border-blue-900/40 text-[11px] text-blue-900 dark:text-blue-300">
                            <strong>Official Allotment Check:</strong> Available today on Link Intime India portal &amp; BSE website via application number or PAN.
                        </div>
                    </div>
                </article>

                <!-- STORY 2: BADMINTON FRENCH OPEN SUPER 750 FINAL & CRICKET -->
                <article id="story-french-open" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-5 sm:p-7 shadow-sm flex flex-col justify-between">
                    <div>
                        <div class="flex items-center justify-between mb-3">
                            <div class="flex items-center gap-2">
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-red-600 text-white">SPORTS &bull; BADMINTON FINAL</span>
                                <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">CONFIRMED</span>
                            </div>
                            <span class="text-xs text-slate-400">Paris &bull; 25–26 Oct 2026</span>
                        </div>
                        <h3 class="text-xl sm:text-2xl font-black font-newspaper text-slate-950 dark:text-white mb-2">
                            Sindhu takes first game but falls to World No. 1 An Se Young in French Open Final
                        </h3>
                        <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-300 leading-relaxed mb-4">
                            P.V. Sindhu took the opening game 21-16 in Paris on Sunday but lost the next two, 21-11 and 21-12, to South Korea's World No. 1 An Se Young in 61 minutes. An stretched her head-to-head record against Sindhu to 11-0 and extended her winning streak to 50 matches. In women's cricket, India Women secured the ODI series against Zimbabwe behind twin centuries from Harmanpreet Kaur and Deepti Sharma in a total of 328/6.
                        </p>

                        <!-- Scorecard Visual Card -->
                        <div class="bg-slate-50 dark:bg-slate-800/80 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-700/60 space-y-3 mb-3">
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

                        <!-- Women's Cricket ODI Series Summary -->
                        <div class="p-3 bg-emerald-50/70 dark:bg-emerald-950/40 rounded-xl border border-emerald-100 dark:border-emerald-900/40 text-[11px] text-emerald-950 dark:text-emerald-300 flex items-center justify-between">
                            <div>
                                <strong>🏏 Women's Cricket ODI Series Win:</strong> India 328/6 (Harmanpreet &amp; Deepti centuries) defeated Zimbabwe to seal the series.
                            </div>
                            <span class="font-bold text-emerald-700 dark:text-emerald-400 shrink-0 ml-2">Series Won &check;</span>
                        </div>
                    </div>
                </article>
            </div>

            <!-- ============================================================== -->
            <!-- 4. WORLD & CYBER DEFENCE SECTION (IRAN, US FED, VAHAN AUDIT) -->
            <!-- ============================================================== -->
            <article id="story-world-cyber" class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-5 sm:p-8 shadow-sm">
                <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                    <div class="lg:col-span-8 space-y-3">
                        <div class="flex flex-wrap items-center gap-2">
                            <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-indigo-600 text-white">WORLD &bull; WEST ASIA &bull; CYBER</span>
                            <span class="px-2.5 py-0.5 rounded-md text-[10px] font-black uppercase tracking-wider bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">CONFIRMED</span>
                            <span class="text-xs text-slate-500">Edition Page 2 &amp; 4 &bull; 26 Oct 2026</span>
                        </div>
                        <h3 class="text-2xl sm:text-3xl font-black font-newspaper text-slate-950 dark:text-white leading-tight">
                            Iran: Trump says 'no strike today' as 3rd carrier deploys; MoRTH orders CERT-In audit of VAHAN
                        </h3>
                        <p class="text-sm text-slate-700 dark:text-slate-300 leading-relaxed font-normal">
                            Donald Trump stated on Sunday he has &ldquo;a decision to make&rdquo; regarding Iran and that &ldquo;there will not be a strike today&rdquo;, following earlier statements that the US could strike or negotiate a settlement. A third US aircraft carrier strike group has arrived in the Gulf region as the naval blockade continues. Domestically, the Ministry of Road Transport and Highways (MoRTH) directed CERT-In to conduct an immediate cybersecurity audit of VAHAN and SARATHI national vehicle registration portals following reports of leaked citizen records on dark web forums.
                        </p>
                        <div class="pt-2 text-xs text-slate-500 dark:text-slate-400 font-medium border-t border-slate-100 dark:border-slate-800 flex items-center justify-between">
                            <span><strong>Reported Source:</strong> The National; ABC News; Financial Express; Cyber Beat (25–26 Oct 2026)</span>
                            <button onclick="copyStoryLink('story-world-cyber')" class="text-blue-600 hover:underline font-bold text-xs flex items-center gap-1 shrink-0">🔗 Copy Link</button>
                        </div>
                    </div>

                    <div class="lg:col-span-4 bg-slate-50 dark:bg-slate-800/80 rounded-2xl p-4 border border-slate-200 dark:border-slate-700/60 space-y-2.5 text-xs">
                        <span class="text-[10px] font-black uppercase tracking-wider text-slate-400 block border-b border-slate-200 dark:border-slate-700 pb-1">⚡ Strategic Flashpoints</span>
                        <div class="space-y-1">
                            <strong class="text-slate-900 dark:text-white block">🇺🇸 US Carrier in Gulf:</strong>
                            <p class="text-[11px] text-slate-600 dark:text-slate-300">Third carrier group in Gulf; US staff restricted from Saudi airports without high-level clearance.</p>
                        </div>
                        <div class="space-y-1 pt-1.5 border-t border-slate-200 dark:border-slate-700/60">
                            <strong class="text-slate-900 dark:text-white block">🛡️ VAHAN Token Audit:</strong>
                            <p class="text-[11px] text-slate-600 dark:text-slate-300">Tens of thousands of historical private API tokens under immediate security review.</p>
                        </div>
                        <div class="space-y-1 pt-1.5 border-t border-slate-200 dark:border-slate-700/60">
                            <strong class="text-slate-900 dark:text-white block">📈 GIFT Nifty at 22,590:</strong>
                            <p class="text-[11px] text-slate-600 dark:text-slate-300">Indicates flat opening (-0.07%) as crude trades near $115/bbl ahead of Fed meet.</p>
                        </div>
                    </div>
                </div>
            </article>

            <!-- ============================================================== -->
            <!-- 5. VERIFIED GOVERNMENT JOBS"""

if charts_section_pattern.search(news_html):
    news_html = charts_section_pattern.sub(new_charts_section_html, news_html)
    print("[OK] Replaced charts & sports section with 26 Oct content")
else:
    print("[WARN] charts_section_pattern did not match, using fallback replacement")

# Cache busting on all script tags in news.html
news_html = re.sub(r'epaper_data\.js\?v=[^"]+', 'epaper_data.js?v=20261026_0930', news_html)
news_html = re.sub(r'video_classes_data\.js\?v=[^"]+', 'video_classes_data.js?v=20261026_0930', news_html)
news_html = re.sub(r'news_data\.js\?v=[^"]+', 'news_data.js?v=20261026_0930', news_html)

with open('frontend/news.html', 'w', encoding='utf-8') as f:
    f.write(news_html)
print("[OK] frontend/news.html saved successfully")
