<div align="center">

# 🇮🇳 RozgarOne (Bharat Job Portal)
### Automated Government Recruitment Scraper, Open Exam Dataset & Public Portal

[![Live Website](https://img.shields.io/badge/Live%20Portal-rozgarone.online-2563EB?style=for-the-badge&logo=google-chrome&logoColor=white)](https://rozgarone.online)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Status: Production](https://img.shields.io/badge/Status-Production%20%7C%20Open%20Source-success?style=for-the-badge)](#)

**🌐 Live Official Portal:** [https://rozgarone.online](https://rozgarone.online)

---

</div>

## 📌 Project Overview

**RozgarOne** (Bharat Job) is a comprehensive, production-grade automated recruitment intelligence platform and open dataset specifically engineered for Indian competitive examinations and public sector employment notifications.

The project automatically monitors, aggregates, extracts, standardizes, and presents recruitment updates from **50+ Central and State Government departments, Commissions, Public Sector Undertakings (PSUs), and Defense Boards**.

Unlike traditional static job listing blogs, RozgarOne operates on a **zero-manual-maintenance automated pipeline**: it parses official tables, extracts direct official notification PDFs and application links, normalizes eligibility criteria and application fees, publishes real-time Telegram notifications, and dynamically builds high-performance static PWA web pages optimized for Google Search indexing and candidate accessibility.

---

## 📊 Live Verified Dataset Stats

| Metric | Real Count / Details |
| :--- | :--- |
| **Active Exam & Job Posts Indexed** | **4,629+** Structured JSON Records |
| **Official PDF & Verification Links** | **10,000+** direct application, admit card, syllabus & result URLs |
| **Discovered by Search Engines** | **4,785+ URLs** queued & submitted via automated XML sitemaps |
| **Recruitment Categories** | 18+ Segments (UPSC, SSC, Defence, Railways, Police, State PSCs, Banking, etc.) |
| **Candidate Utilities Built-in** | Photo & Sign Resizer, Age Calculator, Typing Speed Test, Daily E-Paper |
| **Live Portal** | [https://rozgarone.online](https://rozgarone.online) |

---

## 🎯 Key Categories Covered

- **UPSC:** Civil Services (IAS/IPS/IFS), NDA, CDS, CAPF (AC), CMS, IES/ISS, Engineering Services (ESE), Combined Geo-Scientist.
- **SSC:** CGL, CHSL, GD Constable, MTS, CPO Sub-Inspector, Stenographer (C & D), Selection Posts, JE, JHT.
- **Defence & Paramilitary:**
  - **Indian Army:** 10+2 TES, NCC Special Entry, TGC, Agniveer Army, SSC Technical & Non-Tech.
  - **Indian Navy:** Agniveer SSR/MR, INET, INCET, 10+2 B.Tech Cadet Entry, SSC Executive & Technical.
  - **Indian Air Force:** AFCAT (01 & 02), Agniveer Vayu, Medical Assistant, Group Y.
  - **Paramilitary & Coast Guard:** Indian Coast Guard (Navik GD/DB, Yantrik), BSF, CISF, CRPF, ITBP, SSB.
- **Railways (RRB & RRC):** NTPC (Graduate & 10+2), Assistant Loco Pilot (ALP), Technicians Grade I & III, Group D (Trackman/Pointsman), Junior Engineer (JE).
- **Banking & Insurance:** IBPS PO/Clerk/SO/RRB, SBI PO/Clerk, RBI Assistant & Grade B, LIC AAO/ADO, NABARD, SEBI.
- **Police & State Forces:** UP Police, MP Police, Bihar Police / CSBC, Delhi Police, Rajasthan Police, Maharashtra Police.
- **State Public Service Commissions (PSCs):** BPSC, UPPSC, MPPSC, RPSC, KPSC, WBPSC, OPSC, APPSC, TSPSC, TNPSC, GPSC, HPSC, JKPSC.
- **Education & Teaching:** CTET, KVS, NVS, State TETs, DSSSB, Assistant Professor / UGC NET.
- **Apprenticeship & 10th/ITI Entry:** Railway Apprentice, DRDO, ISRO, IOCL, ONGC, SAIL, BEL, HAL, Ordnance Factories.
- **Outsourcing & Contractual:** Samvida, Rojgar Sangam, CSC, District e-Governance portals.

---

## ⚡ Core Features & Innovations

### 1. 🤖 Automated Web Scraping & Normalization Engine
- Multi-threaded concurrent crawler (`concurrent.futures`) pulling from 50+ official government recruitment boards.
- Smart HTML table parsing for:
  - Exact Important Dates (Apply Start, Last Date, Fee Deadline, Exam Date, Admit Card Date, Result Date).
  - Category-wise Application Fees (Gen / OBC / EWS / SC / ST / PwD / Female).
  - Age Criteria with accurate cutoff dates and government relaxation rules.
  - Vacancy Matrix (Post name, total seats, required educational qualifications).
  - Direct deep links to Official Notification PDFs, Apply Online Portals, Admit Cards, and Answer Keys.

### 2. 📱 High-Performance Responsive Web Portal
- **Zero Heavy Frameworks:** Pure Vanilla HTML5, CSS3, and ES6+ JavaScript.
- **Instantaneous Load Times:** Sub-second page loads with pre-rendered static HTML structures.
- **Theme Engine:** Clean Dark and Light mode switcher with persistent localStorage state.
- **Smart Search & Filter:** Instant client-side search across titles, categories, eligibility, and state filters.
- **PWA Ready:** Installable as an app on Android, iOS, and Desktop with offline caching support.

### 3. 🛠 In-Browser Candidate Utilities
- **Photo & Signature Resizer:** Client-side canvas image processor that resizes candidate photos and signatures to exact government exam requirements (e.g., 20KB–50KB, 200x230 px) with zero server upload for privacy.
- **Age Calculator:** Precise age calculation on the exam cutoff date down to years, months, and days.
- **Typing Speed Test:** Interactive Hindi & English typing speed evaluator for SSC CGL / CHSL / High Court Clerk candidates.

### 4. 📰 RozgarOne Daily & Real-time Feeds
- **Daily E-Paper:** Automatically generated daily bulletin summarizing newly announced vacancies, closing dates, and exam updates.
- **Live Info Tickers:** Real-time updates for Daily Petrol/Diesel rates, 24K/22K Gold & Silver rates, Forex benchmarks, and City AQI & Weather.
- **Live News Streams:** Direct integration with public Sansad TV and DD News national broadcasts.

### 5. 🚀 SEO & Search Engine Indexing Pipeline
- **Comprehensive Sitemaps:** Automatic generator creating standard XML sitemaps covering all 4,700+ dynamic posts.
- **Structured Data:** Built-in Google `JobPosting` and `NewsArticle` Schema.org JSON-LD microdata for rich search snippets.
- **RSS 2.0 Feeds:** Real-time RSS feeds (`rss.xml`) for RSS readers and syndication.

### 6. 📢 Telegram Channel Auto-Broadcast
- Python broadcast automation (`telegram_poster.py`) and Cloudflare Workers script (`cloudflare_telegram_bot_worker.js`) to automatically post instant vacancy alerts with direct apply buttons to public Telegram subscriber channels.

---

## 📁 Repository Structure

```
bharat-job/
├── api/
│   └── server.py             # FastAPI REST microservice
├── data/                     # 4,600+ structured JSON records
│   ├── master_index.json     # Master searchable index
│   ├── upsc/                 # UPSC notifications & posts
│   ├── ssc/                  # SSC notifications & posts
│   ├── railways/             # RRB / RRC recruitment data
│   ├── defence/              # Army, Navy, Air Force, Coast Guard
│   ├── banking/              # IBPS, SBI, RBI, PSU Banks
│   ├── police/               # Central & State Police forces
│   ├── admit_cards/          # Hall tickets & exam intimation slips
│   ├── results/              # Official result PDFs & merit lists
│   └── answer_keys/          # Provisional & final answer keys
├── frontend/                 # Core user interface
│   ├── index.html            # Main portal page
│   ├── style.css             # Responsive design & dark mode theme
│   └── app.js                # Search, modal display, filter logic
├── scraper/                  # Python scraping & extraction modules
│   ├── engine.py             # Core crawler engine
│   ├── parser.py             # HTML table, fee, date & link extractor
│   └── config.py             # URL sources, category mappings & headers
├── scripts/                  # Auxiliary generators
│   ├── generate_all.py       # Full pipeline rebuild script
│   ├── generate_sitemap.py   # XML sitemap generator (4,700+ URLs)
│   ├── generate_rss.py       # RSS 2.0 feed generator
│   ├── auto_engine.py        # Periodic incremental sync daemon
│   └── telegram_poster.py    # Telegram alert broadcaster
├── public/                   # Production build distribution directory
├── firebase.json             # Firebase Hosting configuration
└── requirements.txt          # Python dependencies
```

---

## 🚀 Getting Started (Local Development)

### 1. Prerequisites
- **Python 3.10+**
- **Git**

### 2. Clone the Repository
```bash
git clone https://github.com/nikhildswll-sys/bharat-job.git
cd bharat-job
```

### 3. Setup Virtual Environment
```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Run the Scraper
```bash
# Scrape all primary categories
python scraper/run.py --category all --limit 20

# Scrape a specific category (e.g. UPSC, SSC, Railways)
python scraper/run.py --category upsc --limit 10

# Rebuild search index & stats
python scraper/run.py --build-index
```

### 5. Launch the REST API
```bash
uvicorn api.server:app --host 0.0.0.0 --port 8000 --reload
```
API Documentation will be available at `http://localhost:8000/docs`.

### 6. View the Frontend
You can open `frontend/index.html` directly in any web browser, or serve it locally:
```bash
python -m http.server 3000 --directory frontend
```
Visit `http://localhost:3000` to interact with the portal locally.

---

## ⚙️ Environment Variables (Optional)

For deploying Telegram channel bots or cloud cron jobs, create a `.env` file in the root directory:

```env
# Telegram Alerts (Optional)
TELEGRAM_BOT_TOKEN="your_telegram_bot_token"
TELEGRAM_CHANNEL_ID="@your_channel_username"

# Firebase Hosting (Optional)
FIREBASE_PROJECT_ID="rozgarone-98695"
```

*(Note: Sensitive production tokens, API keys, and personal credentials have been completely scrubbed from this public repository for privacy and security.)*

---

## 🌐 Live Website

The production version of this repository is hosted live at:  
👉 **[https://rozgarone.online](https://rozgarone.online)**

---

## 📄 License & Disclaimer

- **License:** Distributed under the **MIT License**. See `LICENSE` for details.
- **Public Service Disclaimer:** RozgarOne is an independent, non-governmental open-source project created for informational and educational purposes to assist competitive exam aspirants across India. All official recruitment notifications, logos, and marks belong to their respective Government ministries, commissions, and recruiting authorities. Always verify details on the official government commission websites provided in each job listing.
