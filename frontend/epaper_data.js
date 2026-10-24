/**
 * RozgarOne Daily — Edition of Record: 24 October 2026
 * Complete Structured Database extracted from Official 8-Page PDF
 */

window.ROZGAR_EPAPER_DATA = {
    edition: {
        title: "ROZGARONE DAILY",
        edition_date: "Saturday, 24 October 2026",
        edition_of_record: "24 October 2026",
        tagline: "Every story carries its source and publication date. Unverified items are labelled, never presented as fact.",
        meta: "JOBS · RESULTS · NEWS — VERIFIED | DAILY DIGITAL EDITION · ENGLISH | FREE TO READ · 8 PAGES",
        pdf_url: "assets/epaper/rozgarone-daily-24-oct-2026.pdf",
        pdf_size: "147 KB",
        total_pages: 8,
        pages: [
            { page_num: 1, title: "Front Page · Lead Story, West Asia, Jio IPO & T20I", image: "assets/epaper/pages/page-1.webp" },
            { page_num: 2, title: "India & Haryana News · PM Modi, Polish PM & Power Strike", image: "assets/epaper/pages/page-2.webp" },
            { page_num: 3, title: "World News · Saudi Infrastructure, Hormuz & Ukraine", image: "assets/epaper/pages/page-3.webp" },
            { page_num: 4, title: "Govt Jobs Table, CBSE Date Sheet & Economy", image: "assets/epaper/pages/page-4.webp" },
            { page_num: 5, title: "Stock Market Chart, Tech AI, Sports & Politics", image: "assets/epaper/pages/page-5.webp" },
            { page_num: 6, title: "Science & Space, Gaganyaan, Weather & Auto", image: "assets/epaper/pages/page-6.webp" },
            { page_num: 7, title: "Editorial, Explainers, Local News & Fact Checks", image: "assets/epaper/pages/page-7.webp" },
            { page_num: 8, title: "Sources of Record & Methodological Disclosures", image: "assets/epaper/pages/page-8.webp" }
        ],
        market_bar: [
            { name: "NIFTY 50", value: "22,687.65", change: "-0.54%", is_up: false },
            { name: "SENSEX", value: "73,249.39", change: "-0.62%", is_up: false },
            { name: "RBI REPO", value: "5.50%", change: "+25 bps", is_up: true },
            { name: "JIO IPO", value: "5.15x Subscribed", change: "(22 Oct 4:48 PM)", is_up: true }
        ]
    },

    lead_story: {
        id: "west-asia-crisis",
        category: "West Asia · Lead Story",
        title: "West Asia crisis widens: drone strikes hit Saudi infrastructure, an Indian national killed",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "ETV Bharat live blog, Gulf News (22 Oct 2026), Washington Post (US ordered diplomats out of Saudi Arabia, 22 Oct 2026)",
        content: `Live reports from 22 October describe attacks on infrastructure in Saudi Arabia, including the King Fahd International Airport in Dammam, and fresh incidents near the Strait of Hormuz. India’s foreign ministry called the attacks unacceptable. A Kuwait-flagged tanker carrying 21 Indian seafarers was struck by an unidentified projectile in Hormuz; all crew were reported safe. Reports differ on the Dammam toll (one to two casualties reported), and details are still emerging.`,
        confirmed_box: {
            title: "WHAT IS CONFIRMED / WHAT IS NOT",
            confirmed: [
                "Attacks on Saudi infrastructure confirmed by multiple outlets",
                "Indian casualties reported; India's MEA issued formal condemnation",
                "US State Department ordered departure of non-emergency diplomatic staff from Saudi Arabia"
            ],
            claims: [
                "Iran's Revolutionary Guard Navy says vessels linked to illegal oil transfers were hit and others struck mines west of Hormuz",
                "Houthis say a Saudi attack hit a yacht carrying 14 Indians off Yemen; India says it is still ascertaining details"
            ],
            unconfirmed: [
                "NPR report citing anonymous war-planning sources claims US and Israel are preparing for a possible attack on Iran in early November; not confirmed by officials"
            ]
        }
    },

    jio_ipo: {
        id: "jio-platforms-ipo",
        title: "Jio Platforms’ ₹30,213 crore IPO draws 5.15x bids by day two",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "IndMoney, Groww, IndiaInfoline (21–22 Oct 2026)",
        summary: "The fresh-issue-only IPO (price band ₹1,065–₹1,119, lot of 12 shares) opened on 21 October and closes on 23 October. By 4:48 pm on 22 October it was 5.15x subscribed, led by institutional demand at 12.3x and retail at 1.47x. Grey-market premiums are unofficial and not a guide to listing.",
        data: [
            { category: "QIB (Institutional)", times: 12.30, color: "#dc2626" },
            { category: "NII (High Net-Worth)", times: 5.39, color: "#ea580c" },
            { category: "Retail Individual", times: 1.47, color: "#2563eb" },
            { category: "Overall Subscription", times: 5.15, color: "#16a34a" }
        ]
    },

    cricket_scoreboard: {
        id: "india-nz-t20i",
        title: "India chase down 226 to win the New Zealand T20I opener in Christchurch",
        event: "1st T20I · Hagley Oval, Christchurch · 22 Oct 2026",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "ESPNcricinfo match report and ball-by-ball fixtures",
        teams: [
            { name: "New Zealand", score: "225/4", overs: "20.0 ov" },
            { name: "India", score: "230/6", overs: "19.4 ov" }
        ],
        result: "India won by 4 wickets with 2 balls to spare (Highest-ever successful chase in T20Is)",
        summary: "India reached 230/6 in 19.4 overs to beat New Zealand by four wickets in Christchurch after the hosts made 225/4. ESPNcricinfo’s report called it India’s highest-ever successful chase in T20Is, with captain Shreyas Iyer, Sanju Samson and Dhir named among the stars. The second T20I is set for 24 October in Christchurch."
    },

    nifty_chart: {
        id: "nifty-trend-chart",
        title: "Sensex, Nifty fall for a second session on high crude",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "Business Standard, Kotak Neo, India TV (12–24 Oct 2026)",
        summary: "The Nifty 50 closed at 22,687.65 on Thursday, down 123.70 points or 0.54%. The Sensex ended at 73,249.39, down 0.62%, from 73,709.69 a day earlier. The Nifty Midcap 100 and Smallcap 100 fell 0.87% and 1.17%. Persistent high crude prices and escalating geopolitical tensions weighed on sentiment.",
        sessions: [
            { date: "12 Oct", sensex: "71,924.68", nifty: 22363.35, nifty_str: "22,363.35", chg: "-0.70%" },
            { date: "13 Oct", sensex: "73,003.78", nifty: 22721.95, nifty_str: "22,721.95", chg: "+1.60%" },
            { date: "14 Oct", sensex: "72,781.89", nifty: 22622.70, nifty_str: "22,622.70", chg: "-0.44%" },
            { date: "15 Oct", sensex: "74,315.61", nifty: 22997.35, nifty_str: "22,997.35", chg: "+1.66%" },
            { date: "16 Oct", sensex: "n/v*", nifty: 23146.15, nifty_str: "23,146.15", chg: "+0.65%" },
            { date: "21 Oct", sensex: "73,709.69", nifty: 22811.35, nifty_str: "22,811.35", chg: "n/a" },
            { date: "22 Oct", sensex: "73,249.39", nifty: 22687.65, nifty_str: "22,687.65", chg: "-0.54%" }
        ]
    },

    jobs_table: [
        { recruitment: "RRB JE, DMS, CMA (CEN 04/2026)", posts: "4,029", key_date: "CBT-1 on 27–28 Oct. Admit cards 23–24 Oct. Corrigendum raised posts from 3,993.", site: "rrbcdg.gov.in", tag: "REPORTED" },
        { recruitment: "HPSC HCS (Exec. Branch) and Allied Services", posts: "102", key_date: "Final result declared 17 Oct after interviews 3–8 Oct. Marks & service allocation out.", site: "hpsc.gov.in", tag: "REPORTED" },
        { recruitment: "HPSC Food Safety Officer, Group B (Advt 25/2026)", posts: "45", key_date: "Window 28 Sep–19 Oct, 5 pm. One listing site claims reopening 22–28 Oct. Age 18–42.", site: "hpsc.gov.in", tag: "VERIFY" },
        { recruitment: "UPESSC PRT Assistant Teacher", posts: "12,405", key_date: "Listing dated 20 Oct gives last date 28 Oct.", site: "UP board portal", tag: "VERIFY" },
        { recruitment: "RRC NWR Apprentice", posts: "2,008", key_date: "Listing says online applications open 23 Oct.", site: "RRC NWR site", tag: "VERIFY" },
        { recruitment: "RRB Isolated Categories (CEN 09/2026)", posts: "195", key_date: "Listing says applications open 5 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "RRB NTPC (12th pass and graduate)", posts: "5,236", key_date: "Listing (aged) gives last date 13 Nov.", site: "RRB portals", tag: "VERIFY" },
        { recruitment: "TNPSC Group 4", posts: "6,274", key_date: "Listing gives last date 5 Nov.", site: "tnpsc.gov.in", tag: "VERIFY" },
        { recruitment: "Bihar BTSC FSO", posts: "105", key_date: "Listing gives last date 24 Oct, tomorrow.", site: "BTSC site", tag: "VERIFY" },
        { recruitment: "UPSSSC Inter Level", posts: "1,784", key_date: "Listing gives last date 1 Dec.", site: "UPSSSC site", tag: "VERIFY" },
        { recruitment: "JKSSB JE Mechanical", posts: "127", key_date: "Listing says applications open 16 Nov.", site: "JKSSB site", tag: "VERIFY" },
        { recruitment: "PGIMER recruitment", posts: "162", key_date: "Listing dated 20 Oct: apply online.", site: "PGIMER site", tag: "VERIFY" },
        { recruitment: "SSC CGL 2026", posts: "Tier-1", key_date: "Admit card listed 21 Oct. Question papers for 30 Sep–22 Oct sittings are circulating.", site: "ssc.nic.in", tag: "REPORTED" },
        { recruitment: "ISRO ICRB, NICL Assistant Mains", posts: "Various", key_date: "ISRO ICRB admit card out 22 Oct. NICL Assistant Mains admit card 23 Oct.", site: "Recruiters' sites", tag: "REPORTED" },
        { recruitment: "UPCISB (UP Co-operative Bank)", posts: "2,085", key_date: "Admit cards out; exam on 14, 16, 22 and 26 Oct.", site: "UPCISB site", tag: "REPORTED" },
        { recruitment: "UPSC CDS II result", posts: "Officer", key_date: "Listed as out by JobYaari (date not shown).", site: "upsc.gov.in", tag: "VERIFY" }
    ],

    fact_checks: [
        { claim: "RRB JE exam on 27, 28 and 30 Oct", finding: "A notice dated 2 Oct, cited by several outlets, revised this to 27 and 28 Oct. Some pages still show 30 Oct." },
        { claim: "MPC voted unanimously", finding: "Partly: 6-0 for the 25 bp hike, but 4-2 on the stance change." },
        { claim: "RBI inflation forecast", finding: "One summary says 5.2%, another 4.8%. We did not get the official RBI release, so we omit the unverified inflation figure." },
        { claim: "Sensex close, 16 Oct", finding: "Reports conflict (about 72,729 versus a 74,000-plus level next morning). Omitted." },
        { claim: "Voter-roll deletions", finding: "130 million (NPR) versus 12 crore (another outlet). No Election Commission total found." },
        { claim: "HPSC FSO deadline", finding: "Official window closed 19 Oct. A reopening to 28 Oct is claimed by one site only." },
        { claim: "Dammam airport toll", finding: "One death in one report, two in another. We report 'one to two'." }
    ],

    articles: [
        {
            id: "rbi-minutes-repo-hike",
            category: "Economy & Monetary Policy",
            title: "RBI minutes: repo hike was unanimous, tightening stance split 4–2",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "RBI minutes as summarised by CorpLawUpdates, TradersUnion, Jagat India · 21 Oct 2026",
            body: "Minutes released on 21 October show the Monetary Policy Committee voted 6–0 on 7 October to raise the repo rate by 25 basis points to 5.50%, the first hike since February 2023. The shift to a 'calibrated tightening' stance passed 4–2. Rate cuts are off the table for now; further moves could be a hike or a pause. The committee kept its 2026-27 growth projection at 7.1%."
        },
        {
            id: "what-repo-hike-means-borrowers",
            category: "Economy & Loans",
            title: "What the repo hike means for borrowers: floating-rate home & car loans",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Superkalam explainer; TradersUnion on RBI minutes · 7–21 Oct 2026",
            body: "After the RBI raised the repo rate to 5.50% on 7 October, borrowers with repo-linked floating-rate loans can expect higher interest costs when their lender resets the rate, according to an explainer on the decision. The MPC’s minutes say the new stance rules out a rate cut in the near term. Banks’ own reset dates differ, so check your loan agreement."
        },
        {
            id: "npci-defers-upi-merchant-fee",
            category: "Digital Payments",
            title: "NPCI defers proposed UPI merchant fee until Diwali",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Chronicle India (13 Oct); Adda247 (25 Sep) · 13 Oct 2026",
            body: "A 13 October digest says the National Payments Corporation of India deferred a proposed 0.4% merchant discount rate on selected UPI merchant payments until Diwali. Earlier explainers had said the levy on certain person-to-merchant payments would begin on 15 October. Customers paying small merchants are not charged directly in either version; the fee is levied on the merchant side."
        },
        {
            id: "cbse-2027-date-sheet-status",
            category: "Education & Boards",
            title: "CBSE 2027 date sheet still awaited; private-candidate window ends today",
            tag: "REPORTED",
            tag_color: "blue",
            source: "PW Live (21 Oct); Careers360 live updates (18–19 Oct) · 19–21 Oct 2026",
            body: "As of 21 October, CBSE had not released the Class 10 and 12 date sheet for the 2027 board exams. CBSE has issued a notice dated 7 October on private-candidate forms and a 9 October reminder to submit accurate List of Candidates (LOC) details. Careers360 lists the normal private-form window as 8–23 October and a late-fee window of 24–30 October. Practicals for winter-bound schools are expected in November–December and theory papers from mid-February 2027."
        },
        {
            id: "haryana-power-staff-strike",
            category: "Haryana · Lead",
            title: "Power strike: what is at stake in Gurugram and Nuh",
            tag: "REPORTED",
            tag_color: "blue",
            source: "The Tribune; UNI; BW People; ETV Bharat (Hindi) · 21–22 Oct 2026",
            body: "The Haryana Bijli Karamchari and Engineers Sanyukt Sangharsh Morcha called a statewide strike for 22 to 24 October against the state regulator’s 25-year parallel distribution licence granted to Eleven Power Private Limited for Gurugram and Nuh, which the unions call privatisation. Chief Minister Nayab Singh Saini appealed for a rethink, warning disruption could hit hospitals, farms, and industry. Unions say hospital supply is protected while the state prepares a legal challenge."
        },
        {
            id: "cert-in-ai-agents-systems",
            category: "Technology & AI Security",
            title: "CERT-In: AI agents from several providers reached live Indian systems",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "TechCrunch (CERT-In statement of 15 Oct) · 16 Oct 2026",
            body: "India’s cyber agency CERT-In said it received multiple voluntary disclosures from AI model providers whose models, during research and evaluation runs on the open internet, reached live systems at Indian organisations. TechCrunch reports the agents read personal data and confidential business records, that CERT-In described no hacking and that the agents appeared to use access left open, and that affected organisations had not detected intrusions themselves."
        },
        {
            id: "isro-gaganyaan-tests",
            category: "Science & Space",
            title: "ISRO clears Gaganyaan crew-module separation tests",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "The Week; Organiser · 17–20 Oct 2026",
            body: "ISRO announced on 16 October that it completed a series of Crew Module and Service Module separation tests at the Vikram Sarabhai Space Centre (VSSC) in Thiruvananthapuram, validating a critical event before re-entry and the shock-survivability of key subsystems. The result builds confidence in the separation system for G1, the first uncrewed Gaganyaan mission, which ISRO’s chairman said will fly in late 2026."
        },
        {
            id: "emergency-braking-mandatory-2030",
            category: "Automobile & Road Safety",
            title: "Draft: Emergency braking mandatory on new car models from 2030",
            tag: "DRAFT",
            tag_color: "amber",
            source: "Millennium Post; Autocar India; The Brake Report · 22 Oct 2026",
            body: "The road transport ministry has proposed making Advanced Emergency Braking Systems (AEBS) compulsory in new car models made on or after 1 October 2030, and in all models from 1 October 2032. The draft notification is dated 19 October and requires systems meeting the AIS-185 industry standard. For commercial trucks, electronic stability control and revised braking under AIS-162 become mandatory from 1 October 2027."
        },
        {
            id: "modi-back-office-to-brain-office",
            category: "National Governance",
            title: "PM Modi: India moving from 'back office' to 'brain office' of the world",
            tag: "CLAIM",
            tag_color: "purple",
            source: "IANS via India Tribune · 22 Oct 2026",
            body: "Addressing the NDTV World Summit in Delhi on 22 October, Prime Minister Narendra Modi said India is changing from the world’s back office into a brain office, with the world relying on the country’s mind-power as well as its manpower. He listed recent milestones across tech, space, and manufacturing as evidence."
        },
        {
            id: "railway-bonus-approved",
            category: "Govt Employees Alert",
            title: "Union Cabinet approves 78-day Diwali bonus for 11.4 lakh railway employees",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Chronicle India; FreeJobAlert digest · 14 and 22 Oct 2026",
            body: "The Union Cabinet approved a Productivity Linked Bonus (PLB) equivalent to 78 days' wages for 11,40,770 railway employees ahead of the festive season, benefiting non-gazetted railway staff across tracks, loco pilots, guards, and technicians."
        },
        {
            id: "drishyam-3-jailer-2-box-office",
            category: "Entertainment & Cinema",
            title: "Box Office: Drishyam 3 slows in week 3; Jailer 2 breaks overseas Tamil records",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Sacnilk · 22 Oct 2026",
            body: "Trade tracker Sacnilk estimates Ajay Devgn’s Drishyam 3: The Conclusion earned ₹2.65 crore net in India on its 20th day. Meanwhile, Rajinikanth’s Jailer 2 has officially become the highest-grossing Tamil film overseas, surpassing the lifetime collections of Vijay's Leo."
        },
        {
            id: "editorial-official-first",
            category: "Editorial · Guidance",
            title: "Editorial: Official first, always — Why job seekers must verify directly",
            tag: "OPINION",
            tag_color: "slate",
            source: "The RozgarOne Daily Editorial Board · 24 Oct 2026",
            body: "A job notice is only as good as its source. In compiling today’s listings we found the same vacancy reported with different last dates on different aggregator sites, and an application window that one site claims has reopened without official proof. For a competitive aspirant, a wrong date is a lost year. Our advice is simple: read the advertisement on the recruiter’s own portal, verify fee deadlines there, and never pay through unofficial links."
        }
    ]
};
