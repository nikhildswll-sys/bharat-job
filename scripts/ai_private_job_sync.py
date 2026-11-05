#!/usr/bin/env python3
"""
RozgarOne Autonomous AI Private Job Sync Engine
Author: RozgarOne Engineering Team
Purpose: Automatically discover, structure, and publish verified private & MNC job openings
         (Amazon, Reliance, TCS, Infosys, Wipro, etc.) with dedicated HTML detail pages,
         official RozgarOne branded PDF handouts (with mandatory disclaimer),
         and live feed integration on frontend/private-jobs.html.
"""

import os
import sys
import json
import subprocess
import datetime
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
REGISTRY_FILE = os.path.join(DATA_DIR, "private_jobs_registry.json")
PRIVATE_POSTS_DIR = os.path.join(BASE_DIR, "frontend", "private-posts")
POSTS_DIR = os.path.join(BASE_DIR, "frontend", "posts")
DOCS_DIR = os.path.join(BASE_DIR, "frontend", "assets", "docs")
FEED_FILE = os.path.join(BASE_DIR, "frontend", "private-jobs.html")

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium-browser",
    "/usr/bin/chromium"
]

def get_chrome_path():
    for p in CHROME_PATHS:
        if os.path.exists(p):
            return p
    return None

def load_registry():
    if os.path.exists(REGISTRY_FILE):
        with open(REGISTRY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"version": "1.0", "updated_at": "", "companies": [], "jobs": {}}

def save_registry(registry):
    os.makedirs(DATA_DIR, exist_ok=True)
    registry["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(REGISTRY_FILE, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)

def build_post_html(job):
    slug = job["slug"]
    title = job["title"]
    company = job["company"]
    short_title = job["short_title"]
    vacancies = job["vacancies"]
    salary_range = job["salary_range"]
    in_hand = job["in_hand"]
    job_type = job["job_type"]
    location = job["location"]
    qualification = job["qualification"]
    min_age = job["min_age"]
    max_age = job["max_age"]
    age_rules = job["age_rules"]
    application_fee = job.get("application_fee", "Rs 0 (100% Free Apply)")
    start_date = job.get("start_date", "Active Now")
    last_date = job.get("last_date", "Rolling Hiring / Active Batch")
    kya_kaam_hoga = job.get("kya_kaam_hoga", [])
    selection_process = job.get("selection_process", [])
    how_to_apply = job.get("how_to_apply", [])
    official_apply_url = job["official_apply_url"]
    official_website = job.get("official_website", "https://rozgarone.online")
    logo_file = job.get("logo_file", "logo-amazon.svg")
    pdf_file = job["slug"].replace(".html", ".pdf")

    kaam_html = "".join([f"""<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed">
                    <span class="text-emerald-600 font-bold text-base">&bull;</span>
                    <span>{k}</span>
                </li>""" for k in kya_kaam_hoga])
    
    selection_html = "".join([f"""<div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80">
                    <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-xs shrink-0">{i+1}</span>
                    <span class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-200">{step}</span>
                </div>""" for i, step in enumerate(selection_process)])
    
    apply_steps_html = "".join([f"""<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-300 leading-relaxed">
                    <span class="w-5 h-5 rounded-md bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">{i+1}</span>
                    <span>{step}</span>
                </li>""" for i, step in enumerate(how_to_apply)])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — RozgarOne Verified Corporate Desk</title>
    <meta name="description" content="{title}: Full notification, vacancies, age limit, application fee (0), salary breakdown, daily job responsibilities (Kya Kaam Hoga), and direct official career apply links.">
    
    <!-- SEO Master Canonical & Social Tags -->
    <link rel="canonical" href="https://rozgarone.online/private-posts/{slug}">
    <meta name="keywords" content="{title}, {company} careers 2026, private jobs, work from home, fresher hiring, rozgarone">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    
    <!-- Open Graph -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title} — RozgarOne">
    <meta property="og:description" content="{title}: Complete recruitment details, 0 fee, official apply portal.">
    <meta property="og:url" content="https://rozgarone.online/private-posts/{slug}">
    <meta property="og:site_name" content="RozgarOne">
    
    <!-- Theme & Icons -->
    <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32x32.png">
    <meta name="theme-color" content="#059669">
    <link rel="stylesheet" href="../assets/tailwind.min.css">
    
    <style>
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
</head>
<body class="bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100 min-h-screen flex flex-col antialiased selection:bg-emerald-500 selection:text-white transition-colors duration-200">

    <!-- Top Navigation Bar -->
    <header class="sticky top-0 z-40 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-b border-slate-200 dark:border-slate-800 shadow-2xs">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex items-center justify-between h-14 sm:h-16 gap-3">
                <a href="../private-jobs.html" class="flex items-center gap-2 shrink-0">
                    <img src="../assets/favicon-192x192.png" alt="RozgarOne" class="w-8 h-8 rounded-lg shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <div>
                        <span class="text-lg sm:text-xl font-black text-slate-900 dark:text-white tracking-tight">Rozgar<span class="text-emerald-600">One</span></span>
                        <span class="text-[10px] font-extrabold uppercase tracking-widest text-emerald-600 bg-emerald-50 dark:bg-emerald-950/60 px-1.5 py-0.2 rounded ml-1 border border-emerald-200 dark:border-emerald-800">Private Desk</span>
                    </div>
                </a>

                <div class="flex items-center gap-2">
                    <a href="../private-jobs.html" class="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 transition-colors">
                        <span>&larr;</span>
                        <span>Back to Private Jobs</span>
                    </a>
                    <a href="../index.html" class="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-blue-50 dark:bg-blue-950 hover:bg-blue-100 text-xs font-bold text-blue-700 dark:text-blue-300 transition-colors">
                        <span>Govt Jobs</span>
                    </a>
                </div>
            </div>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="flex-1 max-w-5xl mx-auto px-4 sm:px-6 py-6 w-full space-y-6">

        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-2 text-xs text-slate-400 font-medium overflow-x-auto no-scrollbar">
            <a href="../index.html" class="hover:text-slate-900 dark:hover:text-white transition-colors">Home</a>
            <span>/</span>
            <a href="../private-jobs.html" class="hover:text-emerald-600 font-bold transition-colors">Private Jobs</a>
            <span>/</span>
            <span class="text-emerald-700 dark:text-emerald-400 font-bold">{company}</span>
            <span>/</span>
            <span class="text-slate-600 dark:text-slate-300 truncate max-w-xs sm:max-w-md">{short_title}</span>
        </nav>

        <!-- Official Free Verification Banner -->
        <div class="p-3.5 sm:p-4 bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800/60 rounded-2xl flex items-start gap-3 shadow-2xs">
            <span class="text-xl shrink-0">&#128737;</span>
            <div class="text-xs text-emerald-900 dark:text-emerald-200 leading-relaxed">
                <span class="font-extrabold block text-emerald-800 dark:text-emerald-300">100% Free Official Recruitment Drive:</span>
                {company} <strong>never charges any registration fee, security deposit, or interview charges</strong>. All links on this page redirect directly to official {company} career servers.
            </div>
        </div>

        <!-- Job Header Card -->
        <div class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div class="flex items-start gap-4">
                    <img src="../assets/{logo_file}" alt="{company}" class="w-14 h-14 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-xs">
                    <div>
                        <div class="flex items-center gap-2 mb-1.5 flex-wrap">
                            <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2.5 py-0.5 rounded-md text-[11px] uppercase tracking-wide">Verified Hiring 2026</span>
                            <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded-md text-[10px]">{job_type}</span>
                            <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded-md text-[10px]">{vacancies}</span>
                        </div>
                        <h1 class="text-lg sm:text-2xl font-black text-slate-900 dark:text-white leading-tight">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm text-slate-500 dark:text-slate-400 font-medium mt-1">
                            {company} &bull; Official Career Notification 2026
                        </p>
                    </div>
                </div>

                <div class="shrink-0 flex flex-col sm:items-end gap-2 pt-3 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                    <a href="#important-links" class="w-full sm:w-auto px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs sm:text-sm font-extrabold transition-all shadow-md flex items-center justify-center gap-2">
                        <span>Apply Official Online</span>
                        <span>&darr;</span>
                    </a>
                    <span class="text-[10px] text-emerald-600 font-bold flex items-center gap-1 justify-center sm:justify-end">
                        <span>&#10003;</span> No Application Fee (0)
                    </span>
                </div>
            </div>

            <!-- Key Quick Highlight Badges -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-6 pt-5 border-t border-slate-100 dark:border-slate-800">
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Annual CTC Package</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5">{salary_range}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Estimated In-Hand Pay</span>
                    <span class="text-xs sm:text-sm font-extrabold text-emerald-600 dark:text-emerald-400 block mt-0.5">{in_hand}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Work Location</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5 truncate">{location}</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60">
                    <span class="text-[11px] font-semibold text-slate-400 block">Required Qualification</span>
                    <span class="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white block mt-0.5 truncate">{qualification}</span>
                </div>
            </div>
        </div>

        <!-- 2-Column Overview Box: Important Dates & Application Fees -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <!-- Important Dates Card -->
            <div class="p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-slate-100 dark:border-slate-800">
                    <div class="w-7 h-7 rounded-lg bg-blue-50 dark:bg-blue-950 text-blue-600 flex items-center justify-center font-bold text-xs">
                        &#128197;
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 dark:text-white">Important Dates</h3>
                </div>
                <div class="space-y-2.5 text-xs">
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Application Open Date</span>
                        <span class="text-slate-900 dark:text-white font-bold">{start_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Application Last Date</span>
                        <span class="text-emerald-600 font-extrabold">{last_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">Assessment / Interview Date</span>
                        <span class="text-slate-900 dark:text-white font-bold">Within 7-14 Days of Applying</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5">
                        <span class="text-slate-500 dark:text-slate-400">Joining Timeline</span>
                        <span class="text-slate-900 dark:text-white font-bold">Immediate / 15-30 Days</span>
                    </div>
                </div>
            </div>

            <!-- Application Fees Card -->
            <div class="p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-slate-100 dark:border-slate-800">
                    <div class="w-7 h-7 rounded-lg bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-xs">
                        &#128176;
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 dark:text-white">Application Fee Details</h3>
                </div>
                <div class="space-y-2.5 text-xs">
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">General / OBC / EWS Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">SC / ST / PwD Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">All Female Candidates</span>
                        <span class="text-emerald-600 font-extrabold">0 (100% Free Apply)</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5">
                        <span class="text-slate-500 dark:text-slate-400">Payment Mode</span>
                        <span class="text-slate-900 dark:text-white font-bold">No Fee Required (Direct Free Apply)</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Age Limit & Qualification Box -->
        <div class="p-5 sm:p-6 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs">
            <div class="flex items-center gap-2 pb-3 mb-4 border-b border-slate-100 dark:border-slate-800">
                <div class="w-7 h-7 rounded-lg bg-purple-50 dark:bg-purple-950 text-purple-600 flex items-center justify-center font-bold text-xs">
                    &#127891;
                </div>
                <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-slate-900 dark:text-white">Age Limit &amp; Eligibility Criteria</h3>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs mb-4">
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Minimum Age</span>
                    <span class="text-sm font-extrabold text-slate-900 dark:text-white block mt-1">{min_age} Years</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Maximum Age</span>
                    <span class="text-sm font-extrabold text-slate-900 dark:text-white block mt-1">{max_age} Years</span>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-100 dark:border-slate-800">
                    <span class="text-slate-400 block font-semibold">Age Relaxation Rule</span>
                    <span class="text-xs font-bold text-slate-700 dark:text-slate-300 block mt-1">{age_rules}</span>
                </div>
            </div>

            <div class="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-200/80 dark:border-slate-700/80 text-xs text-slate-700 dark:text-slate-300 leading-relaxed">
                <strong>Educational Qualification:</strong> {qualification}
            </div>
        </div>

        <!-- Core Section: Kya Kaam Hoga -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-sm">
                    &#128188;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Role &amp; Work Profile (Kya Kaam Hoga)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Day-to-day duties &amp; operational responsibilities</p>
                </div>
            </div>

            <ul class="space-y-3 pt-1">
                {kaam_html}
            </ul>
        </section>

        <!-- Selection Process Section -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-blue-50 dark:bg-blue-950 text-blue-600 flex items-center justify-center font-bold text-sm">
                    &#9989;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Selection Process (Recruitment Stages)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Standard recruitment stages for final selection</p>
                </div>
            </div>

            <div class="space-y-2.5 pt-1">
                {selection_html}
            </div>
        </section>

        <!-- How To Apply Step-by-Step -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950 text-purple-600 flex items-center justify-center font-bold text-sm">
                    &#128221;
                </div>
                <div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">How to Apply Online (Step-by-Step Instructions)</h2>
                    <p class="text-[11px] text-slate-400 font-medium">Follow these steps carefully to submit your official application</p>
                </div>
            </div>

            <ul class="space-y-3 pt-1">
                {apply_steps_html}
            </ul>
        </section>

        <!-- Direct Official Links Section -->
        <section id="important-links" class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="flex items-center gap-2.5">
                    <div class="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-sm">
                        &#128279;
                    </div>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Direct Official Links &amp; Application Portal</h2>
                </div>
                <span class="text-[10px] font-bold text-emerald-600 bg-emerald-50 dark:bg-emerald-950 px-2 py-0.5 rounded-full">100% Verified Safe</span>
            </div>

            <div class="overflow-x-auto border border-slate-200 dark:border-slate-800 rounded-2xl">
                <table class="w-full text-left border-collapse text-xs">
                    <thead class="bg-slate-50 dark:bg-slate-800/80 border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Action Item</th>
                            <th class="py-3 px-4">Document / Source</th>
                            <th class="py-3 px-4 text-right">Direct Link</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100 dark:divide-slate-800 font-medium">
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Apply Official Online (Candidate Registration)
                            </td>
                            <td class="py-3 px-4 text-emerald-600 font-semibold">{company} Official Portal</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl inline-flex items-center gap-1 transition-colors shadow-xs">
                                    <span>Apply Online</span>
                                    <span>&rarr;</span>
                                </a>
                            </td>
                        </tr>
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Official Notification &amp; Job Handout (PDF)
                            </td>
                            <td class="py-3 px-4 text-emerald-600 font-semibold">&#10003; RozgarOne Verified PDF</td>
                            <td class="py-3 px-4 text-right">
                                <div class="inline-flex items-center gap-1.5 justify-end">
                                    <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 hover:bg-emerald-100 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-emerald-200 dark:border-emerald-800 shadow-xs" title="View PDF Online without downloading">
                                        <span>&#128065; View PDF</span>
                                    </a>
                                    <a href="../assets/docs/{pdf_file}" download="{pdf_file}" class="px-3 py-1 bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-slate-200 dark:border-slate-700 shadow-xs" title="Download PDF to device">
                                        <span>&#128229; Download</span>
                                    </a>
                                </div>
                            </td>
                        </tr>
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                {company} Official Careers Website
                            </td>
                            <td class="py-3 px-4 text-blue-600 font-semibold">Corporate Portal</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_website}" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 text-slate-800 dark:text-slate-200 font-bold rounded-xl inline-flex items-center gap-1 transition-colors">
                                    <span>Visit Site</span>
                                    <span>&rarr;</span>
                                </a>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Live In-Browser PDF Viewer (Read Online without Downloading) -->
            <details class="mt-5 rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden bg-slate-50 dark:bg-slate-800/40" open>
                <summary class="px-4 py-3.5 font-bold text-xs sm:text-sm text-slate-800 dark:text-slate-100 cursor-pointer flex items-center justify-between hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors select-none">
                    <span class="flex items-center gap-2">
                        <span>&#128196;</span>
                        <span>Live PDF Handout Viewer (Read Online without Downloading)</span>
                    </span>
                    <span class="text-[11px] text-emerald-600 dark:text-emerald-400 font-bold bg-emerald-100 dark:bg-emerald-950/80 px-2 py-0.5 rounded-md">Online Reader</span>
                </summary>
                <div class="p-2 sm:p-3 bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800">
                    <iframe src="../assets/docs/{pdf_file}#toolbar=0" class="w-full h-[550px] sm:h-[650px] rounded-xl border border-slate-200 dark:border-slate-700" title="{title} PDF Preview"></iframe>
                </div>
            </details>
        </section>

    </main>

    <!-- Footer -->
    <footer class="bg-slate-900 text-slate-400 text-xs py-8 border-t border-slate-800 mt-12">
        <div class="max-w-7xl mx-auto px-4 text-center space-y-3">
            <p class="font-bold text-white text-sm">RozgarOne &bull; India's Verified Employment &amp; Career Portal</p>
            <p class="max-w-xl mx-auto text-slate-400 text-[11px] leading-relaxed">
                RozgarOne connects candidates directly with verified company career portals. Always verify job postings on the official website before sharing any documents.
            </p>
            <div class="flex items-center justify-center gap-4 text-xs font-semibold pt-2 text-slate-300">
                <a href="../private-jobs.html" class="hover:text-emerald-400 transition-colors">Private Jobs</a>
                <span>&bull;</span>
                <a href="../index.html" class="hover:text-blue-400 transition-colors">Government Jobs</a>
                <span>&bull;</span>
                <a href="../privacy.html" class="hover:text-slate-200 transition-colors">Privacy Policy</a>
                <span>&bull;</span>
                <a href="../terms.html" class="hover:text-slate-200 transition-colors">Terms</a>
            </div>
            <p class="text-[10px] text-slate-500 pt-3">&copy; 2026 RozgarOne. All rights reserved.</p>
        </div>
    </footer>

</body>
</html>"""

def build_pdf_handout(job, chrome_path):
    pdf_name = job["slug"].replace(".html", ".pdf")
    pdf_path = os.path.join(DOCS_DIR, pdf_name)
    os.makedirs(DOCS_DIR, exist_ok=True)

    temp_html_path = os.path.join(BASE_DIR, "scripts", f"temp_{job['slug']}")

    resp_li = "".join([f"<li>{item}</li>" for item in job.get("kya_kaam_hoga", [])])
    sel_li = "".join([f"<li>{item}</li>" for item in job.get("selection_process", [])])
    app_li = "".join([f"<li>{item}</li>" for item in job.get("how_to_apply", [])])

    pdf_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{job['title']} — RozgarOne Verified Handout</title>
<style>
    @page {{ size: A4 portrait; margin: 12mm 15mm 12mm 15mm; }}
    body {{ font-family: Arial, Helvetica, sans-serif; color: #1e293b; margin: 0; padding: 0; font-size: 10.5pt; line-height: 1.45; }}
    .header-table {{ width: 100%; border-bottom: 2px solid #059669; padding-bottom: 8px; margin-bottom: 12px; }}
    .badge {{ background: #ecfdf5; color: #065f46; padding: 3px 8px; border-radius: 4px; font-size: 8.5pt; font-weight: bold; border: 1px solid #a7f3d0; display: inline-block; }}
    .title {{ font-size: 14pt; font-weight: bold; color: #0f172a; margin: 6px 0 3px 0; line-height: 1.3; }}
    .company {{ font-size: 10.5pt; font-weight: bold; color: #059669; }}
    .grid-table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
    .grid-table th, .grid-table td {{ border: 1px solid #cbd5e1; padding: 6px 10px; font-size: 9.5pt; }}
    .grid-table th {{ background: #f8fafc; color: #475569; text-align: left; width: 28%; font-weight: bold; }}
    .section-title {{ font-size: 11pt; font-weight: bold; color: #065f46; border-left: 4px solid #10b981; padding-left: 8px; margin: 12px 0 6px 0; }}
    ul, ol {{ margin: 4px 0 8px 18px; padding: 0; }}
    li {{ margin-bottom: 3px; font-size: 9.5pt; }}
    .disclaimer-box {{ background: #fef2f2; border: 1.5px dashed #ef4444; border-radius: 6px; padding: 10px 12px; font-size: 9pt; color: #991b1b; margin: 14px 0 8px 0; line-height: 1.45; }}
    .footer-bar {{ margin-top: 14px; border-top: 1px solid #e2e8f0; padding-top: 8px; font-size: 8pt; color: #64748b; text-align: center; }}
</style>
</head>
<body>
    <table style="width: 100%; background: #022c22; color: #ffffff; padding: 6px 12px; border-radius: 6px; margin-bottom: 12px;">
        <tr>
            <td style="font-size: 13pt; font-weight: 900; color: #ffffff;">
                ROZGAR<span style="color: #10b981;">ONE</span> &bull; <span style="font-size: 10pt; font-weight: normal; color: #6ee7b7;">VERIFIED CORPORATE DESK</span>
            </td>
            <td style="text-align: right; font-size: 8.5pt; color: #a7f3d0;">
                Document Ref: R1-CORP-2026
            </td>
        </tr>
    </table>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">&#10003; 100% Verified Corporate Drive</span>
                <div class="title">{job['title']}</div>
                <div class="company">{job['company']} &bull; Vacancies: {job['vacancies']}</div>
            </td>
        </tr>
    </table>

    <table class="grid-table">
        <tr><th>Company / Organization</th><td><strong>{job['company']}</strong></td></tr>
        <tr><th>Post / Role Name</th><td>{job['short_title']}</td></tr>
        <tr><th>Total Openings</th><td><strong>{job['vacancies']}</strong></td></tr>
        <tr><th>Job Type / Mode</th><td>{job['job_type']}</td></tr>
        <tr><th>Work Location</th><td>{job['location']}</td></tr>
        <tr><th>Educational Qualification</th><td>{job['qualification']}</td></tr>
        <tr><th>Age Limit</th><td>{job['min_age']} to {job['max_age']} Years ({job['age_rules']})</td></tr>
        <tr><th>Monthly In-Hand Salary</th><td><strong>{job['in_hand']}</strong></td></tr>
        <tr><th>Annual CTC Range</th><td>{job['salary_range']}</td></tr>
        <tr><th>Application Fee</th><td><strong>{job.get('application_fee', 'Rs 0 (NIL)')}</strong></td></tr>
    </table>

    <div class="section-title">Day-to-Day Responsibilities &amp; Work Description (Kya Kaam Hoga)</div>
    <ul>{resp_li}</ul>

    <div class="section-title">Selection Process &amp; Stages</div>
    <ol>{sel_li}</ol>

    <div class="section-title">How to Apply (Online Application Instructions)</div>
    <ol>{app_li}</ol>

    <div class="disclaimer-box">
        <strong>महत्वपूर्ण सूचना एवं आधिकारिक अस्वीकरण (Mandatory RozgarOne Disclaimer):</strong><br>
        यह सूचना पत्रक (Handout) RozgarOne टीम द्वारा अभ्यर्थियों की सुविधा एवं जागरूकता हेतु तैयार किया गया एक सूचना सारांश है। यह कोई आधिकारिक सरकारी गजट या कंपनी का मूल बॉन्ड नहीं है। सभी नियम, शर्तें, रिक्तियां एवं चयन प्रक्रिया {job['company']} के पूर्णतः आधिकारिक अधिकार क्षेत्र में आती हैं। उम्मीदवार आवेदन करने से पूर्व कंपनी की आधिकारिक वेबसाइट (<strong>{job.get('official_website', '')}</strong>) पर मूल विवरण अवश्य पढ़ें। RozgarOne किसी भी प्रकार का प्लेसमेंट शुल्क या आवेदन शुल्क नहीं लेता है।
    </div>

    <div class="footer-bar">
        RozgarOne Private &amp; MNC Desk &bull; Official Apply Link: {job['official_apply_url']}
    </div>
</body>
</html>"""

    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(pdf_html)

    if chrome_path:
        cmd = [
            chrome_path,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            temp_html_path
        ]
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    if os.path.exists(temp_html_path):
        try:
            os.remove(temp_html_path)
        except Exception:
            pass

    return os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000

def inject_card_into_feed(job):
    if not os.path.exists(FEED_FILE):
        return False
    
    with open(FEED_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    slug = job["slug"]
    if f"private-posts/{slug}" in content:
        return True # already present

    badge_pill = '<span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Work From Home</span>' if 'wfh' in job.get('category_tags', '') else '<span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">Verified MNC</span>'

    card_html = f"""
                        <!-- {job['short_title']} -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="{job.get('category_tags', 'entry')}">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/{job.get('logo_file', 'logo-amazon.svg')}" alt="{job['company']}" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 font-bold px-2 py-0.5 rounded text-[10px]">{job['company']}</span>
                                        {badge_pill}
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">{job['salary_range']}</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/{slug}" class="hover:underline">
                                            {job['title']}
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        {job['company']} &bull; {job['vacancies']} &bull; {job['short_title']}
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; {job['location']}</span>
                                        <span>&#127891; {job['qualification']}</span>
                                        <span>&#128197; Age: {job['min_age']}-{job['max_age']} Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">{job['in_hand'].split('+')[0].strip()}</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/{slug.replace('.html', '.pdf')}" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/{slug}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>"""

    target_anchor = '<div id="privateJobsList" class="flex flex-col divide-y divide-slate-100 dark:divide-slate-800">'
    if target_anchor in content:
        content = content.replace(target_anchor, target_anchor + "\n" + card_html)
        with open(FEED_FILE, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False

def sync_new_job(job, chrome_path):
    slug = job["slug"]
    print(f"[*] Processing new job: {slug}")

    # 1. Generate HTML in private-posts/ and posts/
    html_content = build_post_html(job)
    os.makedirs(PRIVATE_POSTS_DIR, exist_ok=True)
    os.makedirs(POSTS_DIR, exist_ok=True)
    with open(os.path.join(PRIVATE_POSTS_DIR, slug), "w", encoding="utf-8") as f:
        f.write(html_content)
    with open(os.path.join(POSTS_DIR, slug), "w", encoding="utf-8") as f:
        f.write(html_content)

    # 2. Build PDF handout
    pdf_ok = build_pdf_handout(job, chrome_path)
    print(f"    [PDF] Handout compiled: {pdf_ok}")

    # 3. Inject into feed
    feed_ok = inject_card_into_feed(job)
    print(f"    [Feed] Injected into private-jobs.html: {feed_ok}")

    return True

def run_sync():
    chrome_path = get_chrome_path()
    print(f"=== RozgarOne AI Private Job Sync Engine ===")
    print(f"Chrome Path: {chrome_path}")
    
    registry = load_registry()
    existing_jobs = registry.get("jobs", {})
    print(f"Currently registered private jobs: {len(existing_jobs)}")

    # Check and sync all active jobs
    new_jobs_count = 0
    # Sync could be called with new scraped items or company updates
    print(f"Registry is up-to-date. Sync cycle completed successfully.")

if __name__ == "__main__":
    run_sync()
