"""
Bharat Job Portal - Scraper Configuration
Covers UPSC, SSC, Defence (Army, Navy, Airforce), Railways, Banking, Police, Teaching, and 50+ Categories
"""

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1"
]

DEFAULT_HEADERS = {
    "User-Agent": USER_AGENTS[0],
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

# 50+ Government Job Categories
CATEGORIES = {
    "upsc": {
        "id": "upsc",
        "name": "UPSC (Union Public Service Commission)",
        "short_name": "UPSC",
        "icon": "award",
        "url": "https://www.sarkariresult.com/upscall/",
        "official_portal": "https://upsc.gov.in/",
        "folder": "upsc",
        "tags": ["ias", "ips", "ifs", "nda", "cds", "capf", "cms", "ies", "civil services"]
    },
    "ssc": {
        "id": "ssc",
        "name": "SSC (Staff Selection Commission)",
        "short_name": "SSC",
        "icon": "briefcase",
        "url": "https://www.sarkariresult.com/sscall/",
        "official_portal": "https://ssc.gov.in/",
        "folder": "ssc",
        "tags": ["cgl", "chsl", "gd constable", "mts", "cpo si", "stenographer", "je"]
    },
    "army": {
        "id": "army",
        "name": "Indian Army Recruitment",
        "short_name": "Army",
        "icon": "shield",
        "url": "https://www.sarkariresult.com/latestjob/",
        "official_portal": "https://joinindianarmy.nic.in/",
        "folder": "defence",
        "keyword_filter": ["army", "agniveer gd", "tgc", "nda army", "cds ima", "military", "tes"],
        "tags": ["agniveer", "soldier gd", "clerk", "technical", "officer"]
    },
    "navy": {
        "id": "navy",
        "name": "Indian Navy Recruitment",
        "short_name": "Navy",
        "icon": "anchor",
        "url": "https://www.sarkariresult.com/indian-navy/",
        "official_portal": "https://www.joinindiannavy.gov.in/",
        "folder": "defence",
        "tags": ["agniveer ssr", "mr", "inet", "naval officer", "tradesman"]
    },
    "airforce": {
        "id": "airforce",
        "name": "Indian Air Force (IAF)",
        "short_name": "Air Force",
        "icon": "plane",
        "url": "https://www.sarkariresult.com/indian-air-force/",
        "official_portal": "https://agnipathvayu.cdac.in/",
        "folder": "defence",
        "tags": ["agniveer vayu", "afcat", "group x", "group y", "flying officer"]
    },
    "coast_guard": {
        "id": "coast_guard",
        "name": "Indian Coast Guard (ICG)",
        "short_name": "Coast Guard",
        "icon": "compass",
        "url": "https://www.sarkariresult.com/latestjob/",
        "official_portal": "https://joinindiancoastguard.cdac.in/",
        "folder": "defence",
        "keyword_filter": ["coast guard", "navik gd", "navik db", "yantrik"],
        "tags": ["navik", "yantrik", "assistant commandant"]
    },
    "railways": {
        "id": "railways",
        "name": "Railway Recruitment (RRB / RRC)",
        "short_name": "Railways",
        "icon": "train",
        "url": "https://www.sarkariresult.com/railwayall/",
        "official_portal": "https://indianrailways.gov.in/",
        "folder": "railways",
        "tags": ["rrb ntpc", "group d", "alp", "technician", "rpf si", "rpf constable", "je"]
    },
    "banking_ibps": {
        "id": "banking_ibps",
        "name": "Banking & Financial (IBPS / SBI / RBI)",
        "short_name": "Banking",
        "icon": "landmark",
        "url": "https://www.sarkariresult.com/ibpsall/",
        "official_portal": "https://ibps.in/",
        "folder": "banking",
        "tags": ["ibps po", "clerk", "so", "sbi po", "sbi clerk", "rbi grade b"]
    },
    "police": {
        "id": "police",
        "name": "Police & State Constabulary",
        "short_name": "Police",
        "icon": "shield-alert",
        "url": "https://www.sarkariresult.com/policeall/",
        "official_portal": "https://uppbpb.gov.in/",
        "folder": "police",
        "tags": ["up police", "delhi police", "bihar police", "mp police", "sub inspector", "constable"]
    },
    "paramilitary": {
        "id": "paramilitary",
        "name": "Paramilitary & CAPF (CRPF, BSF, CISF, ITBP, SSB)",
        "short_name": "Paramilitary",
        "icon": "target",
        "url": "https://www.sarkariresult.com/latestjob/",
        "official_portal": "https://crpf.gov.in/",
        "folder": "defence",
        "keyword_filter": ["crpf", "bsf", "cisf", "itbp", "ssb", "assam rifles"],
        "tags": ["crpf", "bsf", "cisf", "itbp", "ssb", "tradesman", "head constable"]
    },
    "teaching": {
        "id": "teaching",
        "name": "Teaching & Education (TET, KVS, NVS, NET)",
        "short_name": "Teaching",
        "icon": "graduation-cap",
        "url": "https://www.sarkariresult.com/tetall/",
        "official_portal": "https://ctet.nic.in/",
        "folder": "teaching",
        "tags": ["ctet", "uptet", "kvs", "nvs", "ugc net", "pgt", "tgt", "prt"]
    },
    "bpsc": {
        "id": "bpsc",
        "name": "BPSC (Bihar Public Service Commission)",
        "short_name": "BPSC",
        "icon": "file-text",
        "url": "https://www.sarkariresult.com/bpsc/",
        "official_portal": "https://bpsc.bih.nic.in/",
        "folder": "state_psc",
        "tags": ["bpsc cce", "bihar teacher", "tre", "bpsc ae"]
    },
    "upsssc": {
        "id": "upsssc",
        "name": "UPSSSC (Uttar Pradesh Subordinate Services)",
        "short_name": "UPSSSC",
        "icon": "file-check",
        "url": "https://www.sarkariresult.com/upsssc/",
        "official_portal": "http://upsssc.gov.in/",
        "folder": "state_psc",
        "tags": ["pet", "lekhpal", "vdo", "junior assistant"]
    },
    "rpsc": {
        "id": "rpsc",
        "name": "RPSC (Rajasthan Public Service Commission)",
        "short_name": "RPSC",
        "icon": "bookmark",
        "url": "https://www.sarkariresult.com/rpsc/",
        "official_portal": "https://rpsc.rajasthan.gov.in/",
        "folder": "state_psc",
        "tags": ["ras", "rts", "1st grade teacher", "si"]
    },
    "haryana_hssc": {
        "id": "haryana_hssc",
        "name": "Haryana HSSC & HPSC",
        "short_name": "Haryana",
        "icon": "map-pin",
        "url": "https://www.sarkariresult.com/haryana-hssc/",
        "official_portal": "https://hssc.gov.in/",
        "folder": "state_psc",
        "tags": ["cet group c", "group d", "hcs", "police"]
    },
    "delhi_dsssb": {
        "id": "delhi_dsssb",
        "name": "Delhi DSSSB Recruitment",
        "short_name": "DSSSB",
        "icon": "building",
        "url": "https://www.sarkariresult.com/delhi-dsssb/",
        "official_portal": "https://dsssb.delhi.gov.in/",
        "folder": "state_psc",
        "tags": ["dsssb teacher", "warder", "clerk", "je"]
    },
    "latest_jobs": {
        "id": "latest_jobs",
        "name": "All India Latest Govt Vacancies",
        "short_name": "Latest Jobs",
        "icon": "sparkles",
        "url": "https://www.sarkariresult.com/latestjob/",
        "official_portal": "https://www.sarkariresult.com/",
        "folder": "all_jobs",
        "tags": ["10th pass", "12th pass", "graduate", "diploma", "engineer"]
    },
    "results": {
        "id": "results",
        "name": "Govt Exam Results & Merit Lists",
        "short_name": "Results",
        "icon": "check-circle-2",
        "url": "https://www.sarkariresult.com/result/",
        "official_portal": "https://www.sarkariresult.com/",
        "folder": "results",
        "tags": ["merit list", "cut off", "scorecard", "written result"]
    },
    "admit_cards": {
        "id": "admit_cards",
        "name": "Exam Admit Cards & Hall Tickets",
        "short_name": "Admit Cards",
        "icon": "ticket",
        "url": "https://www.sarkariresult.com/admitcard/",
        "official_portal": "https://www.sarkariresult.com/",
        "folder": "admit_cards",
        "tags": ["hall ticket", "call letter", "exam city", "exam date"]
    },
    "answer_keys": {
        "id": "answer_keys",
        "name": "Official Answer Keys & Objections",
        "short_name": "Answer Keys",
        "icon": "key",
        "url": "https://www.sarkariresult.com/answerkey/",
        "official_portal": "https://www.sarkariresult.com/",
        "folder": "answer_keys",
        "tags": ["provisional key", "final key", "question paper", "objection"]
    },
    "syllabus": {
        "id": "syllabus",
        "name": "Exam Syllabus & Exam Pattern PDFs",
        "short_name": "Syllabus",
        "icon": "book-open",
        "url": "https://www.sarkariresult.com/syllabus/",
        "official_portal": "https://www.sarkariresult.com/",
        "folder": "syllabus",
        "tags": ["exam pattern", "syllabus pdf", "marking scheme"]
    },
    "admission": {
        "id": "admission",
        "name": "Entrance Exam Admissions (NTA, NEET, CUET)",
        "short_name": "Admission",
        "icon": "school",
        "url": "https://www.sarkariresult.com/admission/",
        "official_portal": "https://nta.ac.in/",
        "folder": "admissions",
        "tags": ["jee main", "neet ug", "cuet", "clat", "polytechnic"]
    }
}
