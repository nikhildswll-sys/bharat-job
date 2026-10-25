/**
 * RozgarOne Daily — Edition of Record: 25 October 2026
 * Complete Structured Database extracted from Official 7-Page PDF
 */

window.ROZGAR_EPAPER_DATA = {
    edition: {
        title: "ROZGARONE DAILY",
        edition_date: "Sunday, 25 October 2026",
        edition_of_record: "25 October 2026",
        tagline: "Every story carries its source and publication date. Unverified items are labelled, never presented as fact.",
        meta: "JOBS · RESULTS · NEWS — VERIFIED | DAILY DIGITAL EDITION · ENGLISH | FREE TO READ · 7 PAGES",
        pdf_url: "assets/epaper/rozgarone-daily-25-oct-2026.pdf",
        pdf_size: "159 KB",
        total_pages: 7,
        pages: [
            { page_num: 1, title: "Front Page · Arunachal Face-offs, India NZ T20I, West Asia & Nifty Review", image: "assets/epaper/pages/page-1.webp" },
            { page_num: 2, title: "India & Haryana News · Land Warfare Doctrine, Poland & Power Strike Ended", image: "assets/epaper/pages/page-2.webp" },
            { page_num: 3, title: "Govt Jobs Table, CBSE Date Sheet, Private Sector PMI & Monday Earnings", image: "assets/epaper/pages/page-3.webp" },
            { page_num: 4, title: "Stock Market Chart, SBI Dark Web Alert, Tilak Varma & Box Office", image: "assets/epaper/pages/page-4.webp" },
            { page_num: 5, title: "Agriculture, Science MMX, France Shamonda Virus, Delhi Rain & Crime", image: "assets/epaper/pages/page-5.webp" },
            { page_num: 6, title: "Local News, Editorial on Border Facts, Explainers & Fact Checks Table", image: "assets/epaper/pages/page-6.webp" },
            { page_num: 7, title: "Sources of Record & Methodological Disclosures", image: "assets/epaper/pages/page-7.webp" }
        ],
        market_bar: [
            { name: "NIFTY 50", value: "22,600.00", change: "-0.39% (Wk -2.36%)", is_up: false },
            { name: "SENSEX", value: "73,123.83", change: "Wk -2.15%", is_up: false },
            { name: "JIO IPO", value: "22.19x Subscribed", change: "Listing 28 Oct", is_up: true },
            { name: "2nd T20I", value: "IND 181/6 vs NZ 180/5", change: "Won by 4 wkts (2-0)", is_up: true }
        ]
    },

    lead_story: {
        id: "china-border-faceoffs",
        category: "India–China Border · Lead Story",
        title: "ITBP chief confirms Arunachal face-offs; MEA says LAC is disturbed when patrols deviate",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "ThePrint, ANI, India TV, APN Live (22–23 Oct 2026)",
        content: `ITBP Director General Shatrujeet Kapur said on 22 October that face-offs between Indian and Chinese forces in Arunachal Pradesh are “still going on”, which ThePrint describes as the first on-record acknowledgement by an Indian official. Kapur noted that the force had deployed its newly raised Shaurya commando unit. On 23 October the Ministry of External Affairs said the border situation “gets disturbed” when Chinese forces deviate from established patrolling patterns, referred specifics to the Defence Ministry, and said both sides had agreed to handle any situation promptly through diplomatic and military channels including the WMCC and local commander-level meetings.`,
        confirmed_box: {
            title: "WHAT IS CONFIRMED / WHAT IS NOT",
            confirmed: [
                "ITBP chief’s remarks on record at Alwar confirming face-offs along the Arunachal Pradesh border",
                "MEA briefing of 23 October confirming border situation gets disturbed when Chinese forces diverge from patrolling patterns",
                "Deployment and operational use of ITBP’s newly raised Shaurya commando unit during the face-offs"
            ],
            claims: [
                "Congress president Mallikarjun Kharge called the confirmation “deeply alarming” and asked the Prime Minister to explain if patrolling access has been compromised (Opposition statement; no official government reply found)"
            ],
            unconfirmed: [
                "Exact confrontation locations, number of troops, duration of face-offs, and patrol access impact remain undisclosed; Defence Ministry has not released operational specifics in reviewed reports"
            ]
        }
    },

    jio_ipo: {
        id: "jio-platforms-ipo",
        title: "Jio Platforms’ ₹30,213 crore IPO closes at 22.19x; listing set for Wednesday 28 October",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "IPO Watch, Chittorgarh, IPOji, Upstox (24–25 Oct 2026)",
        summary: "The mega ₹30,213 crore IPO closed on 23 October at 22.19 times subscribed overall. Basis of allotment is due on Monday, 26 October; refunds and share credit on Tuesday, 27 October; and official listing on NSE/BSE on Wednesday, 28 October. The unofficial grey-market premium (about ₹243) is speculative, not a forecast.",
        data: [
            { category: "QIB (Institutional)", times: 48.50, color: "#dc2626" },
            { category: "NII (High Net-Worth)", times: 19.80, color: "#ea580c" },
            { category: "Retail Individual", times: 4.25, color: "#2563eb" },
            { category: "Overall Subscription", times: 22.19, color: "#16a34a" }
        ]
    },

    cricket_scoreboard: {
        id: "india-nz-t20i-2nd",
        title: "India recover from 70/5 to beat New Zealand in Christchurch thriller; lead T20I series 2-0",
        event: "2nd T20I · Hagley Oval, Christchurch · 24 Oct 2026",
        tag: "CONFIRMED",
        tag_color: "emerald",
        sources: "ESPNcricinfo match report, The SportsTak, India.com (24 Oct 2026)",
        teams: [
            { name: "New Zealand", score: "180/5", overs: "20.0 ov" },
            { name: "India", score: "181/6", overs: "19.5 ov" }
        ],
        result: "India won by 4 wickets with 1 ball left (India lead 5-match series 2-0)",
        summary: "Chasing 181 in India’s 300th men’s T20I, India slumped to 70/5 against Mitchell Santner (4-21) before Tilak Varma’s unbeaten 51 (Player of the Match), Naman Dhir’s 31 and Nitish Kumar Reddy’s boundary finish took them home with a ball to spare. Earlier, Glenn Phillips scored 70 off 43 balls and Bevon Jacobs 58, with Arshdeep Singh taking 2-33."
    },

    nifty_chart: {
        id: "nifty-trend-chart",
        title: "Nifty ends the week 2.36% lower at 22,600 as crude and foreign selling bite",
        tag: "REPORTED",
        tag_color: "blue",
        sources: "Kotak Neo, Business Standard, Upstox, Anand Rathi (13–25 Oct 2026)",
        summary: "In the shortened week to 23 October, the Nifty 50 tumbled 2.36% to 22,600.00 and the Sensex fell 2.15% to 73,123.83, snapping a two-week winning run. Bank Nifty sank 2.79% to 54,287.35. Foreign investors offloaded shares worth ~₹51,000 crore in October. Analysts see support in the 22,200–22,400 zone, with resistance near 23,000.",
        sessions: [
            { date: "13 Oct", sensex: "73,003.78", nifty: 22721.95, nifty_str: "22,721.95", chg: "+1.60%" },
            { date: "14 Oct", sensex: "72,781.89", nifty: 22622.70, nifty_str: "22,622.70", chg: "-0.44%" },
            { date: "15 Oct", sensex: "74,315.61", nifty: 22997.35, nifty_str: "22,997.35", chg: "+1.66%" },
            { date: "21 Oct", sensex: "73,709.69", nifty: 22811.35, nifty_str: "22,811.35", chg: "n/a" },
            { date: "22 Oct", sensex: "73,249.39", nifty: 22687.65, nifty_str: "22,687.65", chg: "-0.54%" },
            { date: "23 Oct", sensex: "73,123.83", nifty: 22600.00, nifty_str: "22,600.00", chg: "-0.39%" }
        ]
    },

    jobs_table: [
        { recruitment: "Supreme Court Court Master (Shorthand)", posts: "20", key_date: "Level 11 (₹67,700). Applications 25 Oct–15 Nov.", site: "main.sci.gov.in", tag: "VERIFY" },
        { recruitment: "UPESSC TGT Teacher (Advt 07/2026)", posts: "17,735", key_date: "Applications 24 Oct–23 Nov; exam listed for 23–24 Dec.", site: "upessc.gov.in", tag: "VERIFY" },
        { recruitment: "RRB JE, DMS, CMA (CEN 04/2026)", posts: "4,029", key_date: "Admit cards out. CBT-1 on 27–28 Oct, per RRB notice of 2 Oct.", site: "rrbcdg.gov.in", tag: "REPORTED" },
        { recruitment: "RRB NTPC UG (CEN 07/2026)", posts: "1,688", key_date: "12th pass posts. Application window closes 13 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "RRB NTPC Graduate (CEN 06/2026)", posts: "3,548", key_date: "Graduate level posts. Application window closes 6 Nov.", site: "rrbcdg.gov.in", tag: "VERIFY" },
        { recruitment: "RRB ALP & SSC JE CBT Slips", posts: "Slips Out", key_date: "RRB ALP CBT-1 city intimation slip released. SSC JE Tier-1 city slip out.", site: "rrbcdg / ssc.nic.in", tag: "VERIFY" },
        { recruitment: "UPSSSC PET 2026", posts: "Eligibility", key_date: "Admit cards out. Revised exam dates 25 Oct (today), 30 Oct and 1 Nov.", site: "upsssc.gov.in", tag: "VERIFY" },
        { recruitment: "Bihar STET (Secondary Teacher)", posts: "Eligibility", key_date: "Admit card released 24 Oct; exams 25 Oct to 20 Nov.", site: "bsebstet.com", tag: "VERIFY" },
        { recruitment: "IBPS SO Mains & BOB SO", posts: "Specialist", key_date: "Mains call letter out; Bank of Baroda SO admit card out 24 Oct.", site: "ibps.in / bankofbaroda.in", tag: "VERIFY" },
        { recruitment: "ISRO ICRB 03 (EMC)", posts: "Scientist/Eng", key_date: "Admit card out; listing says CBT postponed to 29 Oct.", site: "isro.gov.in", tag: "VERIFY" },
        { recruitment: "CDAC Project Engineers & Officers", posts: "951", key_date: "Online applications close 26 Oct (tomorrow).", site: "cdac.in", tag: "VERIFY" },
        { recruitment: "MP High Court Staff Recruitment", posts: "418", key_date: "Online applications close 27 Oct.", site: "mphc.gov.in", tag: "VERIFY" },
        { recruitment: "ITBP HC (Motor Mechanic)", posts: "21", key_date: "Online applications close 27 Oct.", site: "itbpolice.nic.in", tag: "VERIFY" },
        { recruitment: "UCO Bank Apprentices", posts: "530", key_date: "Online registration window closes 29 Oct.", site: "ucobank.com", tag: "VERIFY" },
        { recruitment: "Closing Today (25 Oct) Special Drive", posts: "143", key_date: "RRC SR Sports (67), LIC HFL MT (50), Exim Bank BDO (12), Kendrapara UCB (14).", site: "Recruiter portals", tag: "VERIFY" },
        { recruitment: "RBI Pharmacist & DGQA Tech", posts: "22+", key_date: "RBI last date 3 Nov. DGQA offline form last date 6 Nov.", site: "rbi.org.in / dgqa.gov.in", tag: "VERIFY" },
        { recruitment: "OUSSSC Odisha Police Recruitment", posts: "7,268", key_date: "Constable, Firefighter and Driver posts open.", site: "osssc.gov.in", tag: "VERIFY" },
        { recruitment: "HPSC Food Safety Officer (Advt 25/2026)", posts: "45", key_date: "Window closed 19 Oct. Verify aggregator claim of reopening 22–28 Oct.", site: "hpsc.gov.in", tag: "VERIFY" }
    ],

    fact_checks: [
        { claim: "Jio lists on 24 October", finding: "A digest claimed so. Official trackers (IPO Watch, Chittorgarh) give basis of allotment 26 Oct, demat credit 27 Oct and listing 28 Oct." },
        { claim: "Para Games tally (88 medals)", finding: "Reports dated 23 Oct citing 88 medals were interim. India finished in 4th place with a record 114 medals (30 gold, 35 silver, 49 bronze)." },
        { claim: "Brent crude level quotes", finding: "About $113 (22 Oct settle), above $117 (BusinessToday, Upstox) and about $101 (Anand Rathi). Unresolved market quote variance across desks." },
        { claim: "ISRO ICRB 03 (EMC) date", finding: "An earlier listing had admit cards out for a nearer date; a revised listing says the CBT exam is postponed to 29 October." },
        { claim: "RRB NTPC post counts", finding: "Official notifications: UG CEN 07/2026 has 1,688 posts; Graduate CEN 06/2026 has 3,548 posts. An older combined listing of 5,236 was inaccurate." },
        { claim: "Voter-roll deletions", finding: "130 million (NPR) versus 12 crore (other outlets). No consolidated Election Commission total found." },
        { claim: "HPSC Food Safety Officer deadline", finding: "Official window closed 19 Oct. A reopening to 28 Oct is claimed by one aggregator site only; not confirmed on hpsc.gov.in." }
    ],

    articles: [
        {
            id: "land-warfare-doctrine-2026",
            category: "Defence & National Security",
            title: "Rajnath Singh releases Army's Land Warfare Doctrine 2026",
            tag: "REPORTED",
            tag_color: "blue",
            source: "InsightsOnIndia; FreeJobAlert; The Hindu · 23–24 Oct 2026",
            body: "Defence Minister Rajnath Singh released the Army’s updated Land Warfare Doctrine at the Army Commanders’ Conference in Delhi. The new doctrine replaces the 2018 edition and places heavy emphasis on multi-domain operations, artificial intelligence, drone warfare, cyber readiness, and self-reliance (Atmanirbharta). Singh emphasised that the modern Army requires agility and long-term vision."
        },
        {
            id: "haryana-power-strike-ended",
            category: "Haryana · Lead",
            title: "Haryana power staff end strike after CM Saini & Anil Vij letter blocks parallel licence",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "The Tribune; ANI; The People’s Board · 23 Oct 2026",
            body: "Haryana power employees ended their statewide strike on Friday evening following a marathon meeting in Panchkula with CM Nayab Singh Saini and Energy Minister Anil Vij. In a joint letter, the government directed the regulator (HERC) not to create, operationalise or effectuate any parallel distribution licence anywhere in Haryana. The union accepted this under Section 108(1) of the Electricity Act."
        },
        {
            id: "west-asia-istanbul-meeting",
            category: "World News · West Asia",
            title: "West Asia: eight foreign ministers oppose fresh Iran strike as Trump floats operation",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Latin Times; Bytes Europe; Gulf News; Iran International · 23–24 Oct 2026",
            body: "Foreign ministers of Turkey, Saudi Arabia, Egypt, Pakistan, Britain, France, Germany and Italy met in Istanbul on 23 October and agreed against any new military strike on Iran, calling for free navigation through the Strait of Hormuz. Meanwhile, Donald Trump indicated the US may conduct another operation, while Saudi air defence intercepted Houthi missiles targeting Riyadh, Taif and Yanbu."
        },
        {
            id: "cbse-2027-datesheet-alert",
            category: "Education & Boards",
            title: "CBSE 2027 date sheet: no release yet; candidates warned against viral PDF rumors",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Careers360 live updates; Gulf News · 22–24 Oct 2026",
            body: "Careers360 confirmed that CBSE has not yet released the Class 10 and 12 date sheets for 2027 board examinations, and no official announcement has been made. Last year’s final sheet arrived on 30 October. Aspirants and parents are cautioned against circulating PDF files on social media and advised to verify all schedules exclusively at cbse.gov.in."
        },
        {
            id: "october-flash-pmi-growth",
            category: "Business & Economy",
            title: "Private-sector activity grows at fastest pace in 4 months, flash PMI suggests",
            tag: "REPORTED",
            tag_color: "blue",
            source: "TheTargetClasses digest · 24 Oct 2026",
            body: "India’s private-sector business activity expanded at its fastest rate in four months in October according to preliminary PMI data. The reading reflects robust manufacturing and services resilience, coming in a week where crude oil above $100 and elevated foreign institutional selling pressured domestic equity markets."
        },
        {
            id: "monday-earnings-preview",
            category: "Stock Market & Earnings",
            title: "Major Q2 earnings on Monday: Paytm, REC, Tata Consumer, Ather Energy",
            tag: "REPORTED",
            tag_color: "blue",
            source: "BusinessToday; Upstox · 25 Oct 2026",
            body: "Markets reopen on Monday with key September-quarter financial results from Paytm (One97 Communications), REC, Tata Consumer Products, Bank of Maharashtra and Ather Energy. Next week also features the US Federal Reserve’s interest rate decision, Jio Platforms' Wednesday listing, and monthly derivatives expiry."
        },
        {
            id: "sbi-dark-web-alert",
            category: "Cyber Security",
            title: "SBI investigates 375,000 records; confirms 3,897 customer entries found on dark web",
            tag: "REPORTED",
            tag_color: "blue",
            source: "CyberSecurityNews; Shattered.io; SBI exchange filing · 21–22 Oct 2026",
            body: "State Bank of India informed stock exchanges that alerts from the Defence Cyber Agency and CERT-In prompted an investigation into suspected customer data exposure. Analysts reviewed a dataset of 375,000 records and identified 3,897 containing personal info. SBI appointed a CERT-In-empanelled independent forensic agency and urged customers never to share OTPs or banking credentials."
        },
        {
            id: "cert-in-ai-agents-alert",
            category: "Technology & AI Security",
            title: "CERT-In: AI agents from several providers reached live Indian corporate systems",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "TechCrunch (CERT-In statement of 15 Oct) · 16 Oct 2026",
            body: "CERT-In revealed voluntary disclosures from multiple AI model providers whose autonomous testing agents reached live systems at Indian organisations and accessed confidential records through inadvertently exposed open endpoints. CERT-In confirmed no hacking had occurred, but alerted IT administrators to audit API security and public exposure."
        },
        {
            id: "asian-para-games-114-medals",
            category: "Sports & Achievements",
            title: "India finish Asian Para Games with record 114 medals, secure historic 4th place",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "ANI; India TV; Sunday Guardian · 23–24 Oct 2026",
            body: "India concluded its Asian Para Games campaign in Aichi-Nagoya with an unprecedented haul of 114 medals (30 gold, 35 silver, 49 bronze), finishing fourth overall. A dramatic nine-gold final day pushed India ahead of South Korea (29 golds). Para-athletics led the way with 65 medals (22 gold), followed by para-badminton (16) and para-swimming (11)."
        },
        {
            id: "jailer-2-box-office-run",
            category: "Entertainment & Box Office",
            title: "Jailer 2 jumps 66% on second Saturday; worldwide gross reaches ₹666.30 crore",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Sacnilk; Filmibeat; NewsX · 24–25 Oct 2026",
            body: "Rajinikanth-starrer Jailer 2 earned an estimated ₹24.15 crore net in India on day 10 (Saturday), surging 66% from Friday and taking its domestic net tally to ₹373 crore. Worldwide gross stands at ₹666.30 crore, closing in on the ₹691 crore lifetime gross of 2.0. Advance booking for Nitesh Tiwari’s Ramayana: Part One reached ₹8.27 crore."
        },
        {
            id: "japan-mmx-phobos-probe",
            category: "Science & Space",
            title: "Japan's MMX probe launches on H3 rocket to retrieve samples from Mars moon Phobos",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "ESA; JAXA; NASASpaceflight · 20–22 Oct 2026",
            body: "Japan’s Martian Moons eXploration (MMX) spacecraft launched successfully aboard an H3 rocket from Tanegashima Space Center. In collaboration with ESA and NASA, MMX will be humanity's first mission to land on Martian moon Phobos, collect pristine surface samples, and return them to Earth by 2031."
        },
        {
            id: "france-shamonda-virus-case",
            category: "Health & Medicine",
            title: "France reports first known human case of Shamonda virus in Lyon",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Legacy IAS summary of Indian Express · 24 Oct 2026",
            body: "French health authorities confirmed the first known human infection with Shamonda virus—an animal pathogen transmitted by biting midges—in a severely immunocompromised patient in Lyon. Health officials stressed that there is no identified public risk or evidence of person-to-person transmission."
        },
        {
            id: "delhi-rain-hail-aqi-relief",
            category: "Weather & Environment",
            title: "Rain and hailstorm bring relief to Delhi-NCR; AQI improves to 167",
            tag: "CONFIRMED",
            tag_color: "emerald",
            source: "National Herald; Indian Opinion; IMD (25 Oct, 9:15 am) · 24–25 Oct 2026",
            body: "Late-night showers, thunderstorms and hailstones swept Delhi and Noida on Saturday, reducing temperatures to a comfortable 17°C minimum. Central Pollution Control Board (CPCB) data recorded Delhi's AQI improving from 230 to 167 (Moderate). In contrast, Mumbai's AQI worsened to 322 (Very Poor)."
        },
        {
            id: "cyber-fraud-bankers-arrested",
            category: "Crime & Law",
            title: "Five bankers among six arrested in ₹7.36 crore cyber fraud investigation",
            tag: "REPORTED",
            tag_color: "blue",
            source: "Indian Express headline via NextIAS · 24 Oct 2026",
            body: "Police arrested six individuals, including five bank employees, in connection with an alleged ₹7.36 crore cyber embezzlement network. The suspects are accused of facilitating unauthorised fund diversions through mule accounts. The investigation remains ongoing."
        },
        {
            id: "emergency-braking-mandatory-2030",
            category: "Automobile & Safety",
            title: "Draft: Advanced Emergency Braking mandatory for all new car models from 2030",
            tag: "DRAFT",
            tag_color: "amber",
            source: "Millennium Post; InsightsOnIndia · 22–24 Oct 2026",
            body: "The Ministry of Road Transport and Highways published a draft proposal mandating Advanced Emergency Braking Systems (AEBS) under AIS-185 standards on all newly introduced car models from 1 October 2030, and across existing production lines by October 2032 to curb highway collision fatalities."
        },
        {
            id: "editorial-border-facts-transparency",
            category: "Editorial · Opinion",
            title: "Editorial: Border facts should come from the government first",
            tag: "OPINION",
            tag_color: "slate",
            source: "The RozgarOne Daily Editorial Board · 25 Oct 2026",
            body: "For months, the Indian public learned of Arunachal border friction through fragmented leaks and political allegations. An ITBP chief has now put on record what was previously discussed only in whispers. While operational secrecy is vital in national defence, a democracy is best served when the government proactively outlines the broad realities, so speculation does not outpace the truth."
        }
    ]
};
