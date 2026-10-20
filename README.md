# 🇮🇳 Bharat Job Data & Multi-Source Govt Recruitment Scraper

Comprehensive, automated recruitment scraping engine and structured open dataset for **UPSC, SSC, Defence (Army, Navy, Air Force), Railways, Police, Banking, Teaching, State PSCs, Results, Admit Cards, Answer Keys**, and 50+ government job portals across India.

---

## 📊 Live Dataset Overview

- **Total Job Posts Indexed:** 145+ detailed post breakdowns
- **Direct Official PDFs Extracted:** 854+ direct links (Notification PDFs, Apply Online, Result PDFs, Answer Key PDFs, Admit Cards, Exam Schedules, Portals)
- **Primary Exam Categories Covered:**
  - **UPSC:** Civil Services (IAS/IFS/IPS), NDA I & II, CDS I & II, CAPF AC, CMS, IES/ISS, Engineering Services (ESE), Combined Geo-Scientist, etc.
  - **SSC:** CGL, CHSL, GD Constable, MTS, CPO SI, Stenographer, Selection Posts, JE, JHT.
  - **Defence Forces:**
    - **Indian Navy:** Agniveer SSR, MR, INET, INCET, 10+2 B.Tech Cadet Entry, SSC Officers.
    - **Indian Air Force:** Agniveer Vayu, AFCAT (01 & 02), Medical Assistant, Group Y.
    - **Indian Army:** 10+2 TES, NCC Special Entry, Technical Graduate Course (TGC), SSC Non-Tech.
    - **Paramilitary / Coast Guard:** ICG Navik GD/DB/Yantrik, BSF, CISF, CRPF, ITBP, SSB.
  - **Railways (RRB / RRC):** NTPC Graduate & Undergraduate, ALP (Assistant Loco Pilot), Technician Grade I & III, Group D, Junior Engineer (JE), Section Controller.
  - **Police & Paramilitary:** UP Police Constable & SI, MP Police, Bihar Police, Delhi Police Executive, SSC GD.
  - **Results & Merit Lists:** All Central & State official result PDFs, cutoff marks, selection lists.
  - **Admit Cards & Hall Tickets:** Direct exam call letters and city intimation slips.
  - **Answer Keys & Question Papers:** Shift-wise provisional and final answer keys with objection links.
  - **State PSCs & 50+ Other Boards:** BPSC, UPPSC, MPPSC, RPSC, KPSC, WBPSC, OPSC, APPSC, TSPSC, TNPSC, Banking (IBPS, SBI, RBI), Teaching (CTET, KVS, NVS, State TET), etc.

---

## 🗂 Data Structure

Each job post is saved as an individual clean JSON file in `data/<category>/posts/<post_id>.json` and merged into consolidated category files (`data/<category>/<category>_all.json`) and a master index (`data/master_index.json`).

### Sample Post Schema:
```json
{
  "post_id": "upsc-combined-defence-services-cds-ii-exam-2024",
  "category": "upsc",
  "title": "UPSC CDS II Recruitment 2024 Final Result & Marks",
  "short_description": "Union Public Service Commission (UPSC) Combined Defence Services Examination (II) 2024...",
  "post_date": "2024-10-18",
  "status": "Result Released",
  "important_dates": {
    "Application Begin": "15/05/2024",
    "Last Date for Apply Online": "04/06/2024",
    "Exam Date": "01/09/2024",
    "Result Available": "18/10/2024"
  },
  "application_fees": {
    "General / OBC": "₹200/-",
    "SC / ST / Female": "₹0/- (Exempted)",
    "Payment Mode": "Debit Card / Credit Card / Net Banking / UPI"
  },
  "age_limit": {
    "Minimum Age": "20 Years",
    "Maximum Age": "24 Years",
    "Age Relaxation": "Extra as per UPSC CDS II Examination Rules"
  },
  "vacancy_details": {
    "total_posts": "459 Posts",
    "posts": [
      {
        "post_name": "Indian Military Academy (IMA)",
        "total_seats": "100",
        "eligibility": "Passed / Appearing Bachelor Degree in Any Stream"
      },
      {
        "post_name": "Air Force Academy (AFA)",
        "total_seats": "32",
        "eligibility": "Bachelor Degree in Any Stream with Physics and Math at 10+2 Level or B.E. / B.Tech"
      }
    ]
  },
  "links": {
    "official_notification": "https://upsc.gov.in/sites/default/files/Notif-CDS-II-2024-engl-150524.pdf",
    "apply_online": "https://upsconline.nic.in/upsc/OTRP/",
    "result_pdf": "https://upsc.gov.in/sites/default/files/FinRes-CDSE-II-2024-engl-181024.pdf",
    "answer_key_pdf": null,
    "admit_card": null,
    "official_website": "https://upsc.gov.in"
  }
}
```

---

## 🚀 Scraper Architecture

The engine is built in Python using multi-threaded concurrent requests and BeautifulSoup HTML parsing:

```
bharat-job/
├── scraper/
│   ├── config.py         # Category URL mapping, selectors, User-Agents
│   ├── parser.py         # Table, fee, date, vacancy & PDF link parser
│   ├── engine.py         # BharatJobEngine: multi-threaded category crawler & indexer
│   └── run.py            # CLI entry point to trigger scrape by category
├── data/                 # Structured JSON data repository
│   ├── master_index.json # Master searchable index of all posts
│   ├── stats.json        # Live summary statistics
│   ├── upsc/             # UPSC posts and consolidated JSON
│   ├── ssc/              # SSC posts and consolidated JSON
│   ├── defence/          # Army, Navy, Airforce, Coast Guard
│   ├── railways/         # RRB NTPC, ALP, Group D, etc.
│   ├── police/           # State Police & Paramilitary
│   ├── results/          # Govt Results & Scorecards
│   ├── admit_cards/      # Hall tickets & exam dates
│   └── answer_keys/      # Answer keys & question papers
├── api/
│   └── server.py         # FastAPI REST service
└── frontend/
    ├── index.html        # Clean, modern, responsive portal UI
    ├── style.css         # Modern styling & badges
    └── app.js            # Live search, filters, modals, PDF downloads
```

---

## 🛠 How to Use & Run

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Run the Scraper (CLI)
```bash
# Scrape all categories
python scraper/run.py --category all --limit 20

# Scrape specific category
python scraper/run.py --category upsc --limit 30
python scraper/run.py --category ssc --limit 20
python scraper/run.py --category defence --limit 20
python scraper/run.py --category railways --limit 20

# Rebuild search index & statistics
python scraper/run.py --build-index
```

### 3. Start REST API Server
```bash
uvicorn api.server:app --host 0.0.0.0 --port 8000 --reload
```
#### API Endpoints:
- `GET /api/stats` : Overall jobs count, PDF count, category counts
- `GET /api/categories` : List of all 50+ configured categories
- `GET /api/jobs?category=upsc&status=Result%20Released` : Filter jobs
- `GET /api/jobs/{post_id}` : Get complete details with all PDF links
- `GET /api/search?q=CDS` : Full-text search across titles and categories
- `POST /api/scrape/trigger?category=ssc&limit=10` : Trigger on-demand scrape

### 4. Open Web Portal
Simply open `frontend/index.html` in your browser or serve with:
```bash
python -m http.server 3000 --directory frontend
```

---

## 📜 License
MIT License. Open-source data for Indian competitive exam aspirants and job seekers.
