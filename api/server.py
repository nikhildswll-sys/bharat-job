"""
Bharat Job Portal - REST API Server
Provides high-speed endpoints for jobs, categories, search, filters, and detailed vacancy views.
"""

import os
import json
from typing import Optional, List
from fastapi import FastAPI, HTTPException, Query, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, FileResponse

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = FastAPI(
    title="Bharat Job Portal API",
    description="Comprehensive Government Recruitment & Exam API covering UPSC, SSC, Defence, Railways, Police and 50+ Categories.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def load_json(filepath: str, default=None):
    if not os.path.exists(filepath):
        return default
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "Bharat Job Portal API"}

@app.get("/api/stats")
def get_stats():
    stats_path = os.path.join(DATA_DIR, "stats.json")
    stats = load_json(stats_path)
    if not stats:
        # Fallback dynamic count
        master_path = os.path.join(DATA_DIR, "master_index.json")
        posts = load_json(master_path, [])
        return {
            "total_jobs": len(posts),
            "total_categories": 50,
            "status": "active"
        }
    return stats

@app.get("/api/categories")
def get_categories():
    cat_path = os.path.join(DATA_DIR, "categories.json")
    cats = load_json(cat_path, {})
    # Augment with job counts
    stats = load_json(os.path.join(DATA_DIR, "stats.json"), {})
    cat_counts = stats.get("categories", {})
    
    result = []
    for k, v in cats.items():
        v_copy = v.copy()
        v_copy["job_count"] = cat_counts.get(k, 0)
        result.append(v_copy)
    return result

@app.get("/api/jobs")
def get_jobs(
    category: Optional[str] = Query(None, description="Category filter (e.g. upsc, ssc, defence, railways, police)"),
    status: Optional[str] = Query(None, description="Status filter (e.g. Result Released, Admit Card Out, Application Open)"),
    search: Optional[str] = Query(None, description="Search keyword in title, organization, or slug"),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100)
):
    master_path = os.path.join(DATA_DIR, "master_index.json")
    all_jobs = load_json(master_path, [])

    filtered = all_jobs

    if category:
        cat_lower = category.lower().strip()
        filtered = [j for j in filtered if j.get("category_id", "").lower() == cat_lower or cat_lower in j.get("organization", "").lower()]

    if status:
        st_lower = status.lower().strip()
        filtered = [j for j in filtered if st_lower in j.get("status", "").lower()]

    if search:
        s_lower = search.lower().strip()
        filtered = [
            j for j in filtered
            if s_lower in j.get("title", "").lower()
            or s_lower in j.get("organization", "").lower()
            or s_lower in j.get("slug", "").lower()
            or s_lower in j.get("short_info", "").lower()
        ]

    total = len(filtered)
    start = (page - 1) * limit
    end = start + limit
    paginated = filtered[start:end]

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": (total + limit - 1) // limit if total > 0 else 1,
        "jobs": paginated
    }

@app.get("/api/jobs/{post_id}")
def get_job_detail(post_id: str):
    # 1. Search in master index
    master_path = os.path.join(DATA_DIR, "master_index.json")
    all_jobs = load_json(master_path, [])
    for j in all_jobs:
        if j.get("id") == post_id or j.get("slug") == post_id:
            return j

    # 2. Search files directly in subfolders
    for root, dirs, files in os.walk(DATA_DIR):
        for f in files:
            if f == f"{post_id}.json":
                p_path = os.path.join(root, f)
                data = load_json(p_path)
                if data:
                    return data

    raise HTTPException(status_code=404, detail="Job post not found")

@app.get("/api/search")
def search_jobs(q: str = Query(..., min_length=2)):
    master_path = os.path.join(DATA_DIR, "master_index.json")
    all_jobs = load_json(master_path, [])
    q_lower = q.lower().strip()

    matches = []
    for j in all_jobs:
        if (q_lower in j.get("title", "").lower() or
            q_lower in j.get("organization", "").lower() or
            q_lower in j.get("slug", "").lower()):
            matches.append(j)

    return {
        "query": q,
        "count": len(matches),
        "results": matches[:50]
    }

@app.post("/api/scrape/trigger")
def trigger_scrape(category: str, background_tasks: BackgroundTasks, limit: int = 25):
    from scraper.engine import BharatJobEngine
    def do_scrape():
        engine = BharatJobEngine(max_workers=5)
        engine.scrape_category(category, limit=limit)
        engine.build_master_index()

    background_tasks.add_task(do_scrape)
    return {"status": "started", "category": category, "limit": limit, "message": "Scraper running in background"}

# Serve frontend if static files exist
if os.path.exists(FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
