"""
Generates frontend/index.html matching user's reference image exactly
"""

import os
import json

FRONTEND_DIR = "frontend"

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Find Your Government Job — Bharat Job Portal</title>
    
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }
        .hero-banner {
            background-image: linear-gradient(to right, rgba(255, 255, 255, 0.95) 45%, rgba(255, 255, 255, 0.4) 75%, rgba(255, 255, 255, 0.1) 100%), url('assets/hero-banner.jpg');
            background-size: cover;
            background-position: right center;
        }
        @media (max-width: 768px) {
            .hero-banner {
                background-image: linear-gradient(to bottom, rgba(255, 255, 255, 0.96) 60%, rgba(255, 255, 255, 0.8) 100%), url('assets/hero-banner.jpg');
            }
        }
    </style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Bar (Matching Screenshot) -->
    <header class="bg-white border-b border-neutral-200 sticky top-0 z-50">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            
            <!-- Left Logo & Navigation Links -->
            <div class="flex items-center gap-3 sm:gap-4">
                <!-- Classical Building Logo Icon -->
                <a href="index.html" class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-lg shadow-sm hover:bg-blue-700 transition-colors">
                    <svg class="w-6 h-6" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M12 3L2 9v2h20V9L12 3zm0 3.84L16.27 9H7.73L12 6.84zM4 13h3v6H4v-6zm6 0h4v6h-4v-6zm7 0h3v6h-3v-6zM2 20v2h20v-2H2z"/>
                    </svg>
                </a>

                <!-- Navigation Tabs -->
                <nav class="flex items-center gap-1 sm:gap-2 text-xs sm:text-sm font-semibold">
                    <a href="index.html" class="bg-blue-600 text-white rounded-lg px-3.5 py-2 flex items-center gap-1.5 shadow-sm">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
                        </svg>
                        <span>Jobs</span>
                    </a>
                    <a href="#newspaperSection" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors flex items-center gap-1.5">
                        <svg class="w-4 h-4 text-neutral-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 20H5a2 2 0 01-2-2V6a2 2 0 012-2h10a2 2 0 012 2v1m2 13a2 2 0 01-2-2V7m2 13a2 2 0 002-2V9a2 2 0 00-2-2h-2m-4-3H9M7 16h6M7 8h6v4H7V8z"/>
                        </svg>
                        <span>Newspaper</span>
                    </a>
                    <a href="javascript:void(0)" onclick="filterByTab('admit_cards')" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors hidden md:inline-block">
                        Admit Card
                    </a>
                    <a href="javascript:void(0)" onclick="filterByTab('results')" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors hidden md:inline-block">
                        Results
                    </a>
                    <a href="trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors hidden lg:inline-block">
                        Trending
                    </a>
                    <a href="closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-lg hover:bg-neutral-100 transition-colors hidden lg:inline-block">
                        Closing Soon
                    </a>
                </nav>
            </div>

            <!-- Right Controls (Search, Bell with red dot, User Avatar) -->
            <div class="flex items-center gap-3">
                <button onclick="document.getElementById('mainSearchInput').focus()" class="w-9 h-9 rounded-full hover:bg-neutral-100 flex items-center justify-center text-neutral-600 transition-colors" title="Search">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
                    </svg>
                </button>

                <!-- Notification Bell with Red Dot -->
                <button onclick="alert('Notification: 194 Application Forms are closing this week! Check Closing Soon.')" class="relative w-9 h-9 rounded-full hover:bg-neutral-100 flex items-center justify-center text-neutral-600 transition-colors" title="Notifications">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"/>
                    </svg>
                    <span class="absolute top-1.5 right-1.5 w-2.5 h-2.5 bg-rose-500 rounded-full border-2 border-white"></span>
                </button>

                <!-- User Profile Avatar Circle -->
                <div class="w-9 h-9 rounded-full bg-neutral-200 text-neutral-600 flex items-center justify-center font-bold text-sm cursor-pointer hover:ring-2 hover:ring-blue-600 transition-all">
                    <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                        <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C9.238 2 7 4.238 7 7c0 2.761 2.238 5 5 5s5-2.239 5-5c0-2.762-2.238-5-5-5zm-7 17c0-2.761 3.134-5 7-5s7 2.239 7 5v1H5v-1z"/>
                    </svg>
                </div>
            </div>
        </div>
    </header>

    <!-- Main Container Grid (Left Main + Right Newspaper) -->
    <main class="max-w-[1400px] mx-auto px-4 sm:px-6 py-6 w-full">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
            
            <!-- LEFT COLUMN (Span 8 out of 12) -->
            <div class="lg:col-span-8 flex flex-col gap-6">
                
                <!-- 1. HERO BANNER CARD -->
                <div class="hero-banner border border-neutral-200 rounded-3xl p-6 sm:p-10 shadow-sm relative overflow-hidden">
                    <div class="max-w-xl">
                        <h1 class="text-3xl sm:text-4xl lg:text-[42px] font-black text-slate-900 tracking-tight leading-[1.15] mb-2">
                            Find Your <br/>Government Job
                        </h1>
                        <p class="text-slate-600 text-xs sm:text-sm font-medium mb-6">
                            Latest Government Jobs, Admit Cards, Results, News and Updates &ndash; All in One Place
                        </p>

                        <!-- Large Floating Search Bar -->
                        <div class="bg-white rounded-2xl p-1.5 shadow-md border border-neutral-200/80 flex items-center gap-2 mb-6 max-w-lg">
                            <div class="pl-3 text-neutral-400">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
                                </svg>
                            </div>
                            <input type="text" id="mainSearchInput" 
                                   placeholder="Search for jobs, exams, organizations..." 
                                   class="w-full text-xs sm:text-sm text-neutral-900 placeholder-neutral-400 focus:outline-none bg-transparent">
                            <button onclick="triggerSearch()" class="bg-blue-600 hover:bg-blue-700 text-white font-bold px-6 py-2.5 rounded-xl text-xs sm:text-sm transition-colors shadow-sm shrink-0">
                                Search
                            </button>
                        </div>

                        <!-- Quick Horizontal Category Pills Bar -->
                        <div class="flex items-center gap-2 overflow-x-auto pb-1 no-scrollbar text-xs font-bold text-neutral-700">
                            <button onclick="filterByTab('upsc')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🏛️</span> UPSC
                            </button>
                            <button onclick="filterByTab('ssc')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">📝</span> SSC
                            </button>
                            <button onclick="filterByTab('banking')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🏦</span> Bank
                            </button>
                            <button onclick="filterByTab('railways')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🚆</span> Railways
                            </button>
                            <button onclick="filterByTab('state_psc')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🏛️</span> State Govt
                            </button>
                            <button onclick="filterByTab('teaching')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🎓</span> Teaching
                            </button>
                            <button onclick="filterByTab('defence')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors">
                                <span class="text-sm">🛡️</span> Defence
                            </button>
                            <button onclick="filterByTab('all')" class="bg-white hover:bg-neutral-50 px-3 py-1.5 rounded-xl border border-neutral-200/90 shadow-sm flex items-center gap-1.5 whitespace-nowrap transition-colors text-blue-600">
                                <span>🔲</span> All Jobs
                            </button>
                        </div>
                    </div>
                </div>

                <!-- 2. TOP 4 METRIC SUMMARY CARDS (GRID-COLS-4) -->
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-3.5">
                    
                    <!-- Card 1: Latest Jobs (Blue) -->
                    <div onclick="filterByTab('latest_jobs')" class="bg-white border border-neutral-200/90 hover:border-blue-400 rounded-2xl p-4 flex items-center justify-between cursor-pointer transition-all hover:shadow-sm group">
                        <div class="flex items-center gap-3">
                            <div class="w-10 h-10 rounded-xl bg-blue-500 text-white flex items-center justify-center font-bold shadow-sm">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
                                </svg>
                            </div>
                            <div>
                                <span class="text-[11px] font-semibold text-neutral-500 block">Latest Jobs</span>
                                <span class="text-xl font-extrabold text-neutral-900 leading-tight block">2,205</span>
                                <span class="text-[10px] text-neutral-400 hidden sm:block">New job notifications</span>
                            </div>
                        </div>
                        <div class="w-7 h-7 rounded-full bg-neutral-50 group-hover:bg-blue-50 text-neutral-400 group-hover:text-blue-600 flex items-center justify-center transition-colors">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                        </div>
                    </div>

                    <!-- Card 2: Admit Cards (Green) -->
                    <div onclick="filterByTab('admit_cards')" class="bg-white border border-neutral-200/90 hover:border-emerald-400 rounded-2xl p-4 flex items-center justify-between cursor-pointer transition-all hover:shadow-sm group">
                        <div class="flex items-center gap-3">
                            <div class="w-10 h-10 rounded-xl bg-emerald-500 text-white flex items-center justify-center font-bold shadow-sm">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2"/>
                                </svg>
                            </div>
                            <div>
                                <span class="text-[11px] font-semibold text-neutral-500 block">Admit Cards</span>
                                <span class="text-xl font-extrabold text-neutral-900 leading-tight block">118</span>
                                <span class="text-[10px] text-neutral-400 hidden sm:block">Now available</span>
                            </div>
                        </div>
                        <div class="w-7 h-7 rounded-full bg-neutral-50 group-hover:bg-emerald-50 text-neutral-400 group-hover:text-emerald-600 flex items-center justify-center transition-colors">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                        </div>
                    </div>

                    <!-- Card 3: Results (Purple) -->
                    <div onclick="filterByTab('results')" class="bg-white border border-neutral-200/90 hover:border-purple-400 rounded-2xl p-4 flex items-center justify-between cursor-pointer transition-all hover:shadow-sm group">
                        <div class="flex items-center gap-3">
                            <div class="w-10 h-10 rounded-xl bg-purple-600 text-white flex items-center justify-center font-bold shadow-sm">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/>
                                </svg>
                            </div>
                            <div>
                                <span class="text-[11px] font-semibold text-neutral-500 block">Results</span>
                                <span class="text-xl font-extrabold text-neutral-900 leading-tight block">71</span>
                                <span class="text-[10px] text-neutral-400 hidden sm:block">Recently declared</span>
                            </div>
                        </div>
                        <div class="w-7 h-7 rounded-full bg-neutral-50 group-hover:bg-purple-50 text-neutral-400 group-hover:text-purple-600 flex items-center justify-center transition-colors">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                        </div>
                    </div>

                    <!-- Card 4: Closing Soon (Red) -->
                    <div onclick="window.location.href='closing-soon.html'" class="bg-white border border-neutral-200/90 hover:border-rose-400 rounded-2xl p-4 flex items-center justify-between cursor-pointer transition-all hover:shadow-sm group">
                        <div class="flex items-center gap-3">
                            <div class="w-10 h-10 rounded-xl bg-rose-500 text-white flex items-center justify-center font-bold shadow-sm">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                </svg>
                            </div>
                            <div>
                                <span class="text-[11px] font-semibold text-neutral-500 block">Closing Soon</span>
                                <span class="text-xl font-extrabold text-neutral-900 leading-tight block">194</span>
                                <span class="text-[10px] text-neutral-400 hidden sm:block">Applications ending soon</span>
                            </div>
                        </div>
                        <div class="w-7 h-7 rounded-full bg-neutral-50 group-hover:bg-rose-50 text-neutral-400 group-hover:text-rose-600 flex items-center justify-center transition-colors">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                        </div>
                    </div>

                </div>

                <!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->
                <div class="bg-white border border-neutral-200/90 rounded-2xl p-5 sm:p-6 shadow-sm">
                    <div class="flex items-center justify-between pb-4 mb-4 border-b border-neutral-100">
                        <div class="flex items-center gap-2.5">
                            <div class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
                                </svg>
                            </div>
                            <h2 class="text-base sm:text-lg font-bold text-neutral-900 tracking-tight">Latest Government Jobs</h2>
                        </div>
                        <a href="javascript:void(0)" onclick="filterByTab('latest_jobs')" class="text-xs font-bold text-blue-600 hover:text-blue-800 transition-colors flex items-center gap-1">
                            <span>View All</span>
                            <span>&rarr;</span>
                        </a>
                    </div>

                    <!-- Job Items List -->
                    <div id="latestJobsContainer" class="flex flex-col divide-y divide-neutral-100">
                        <!-- Populated by JavaScript -->
                    </div>

                    <!-- Bottom Popular Tags Row (1 SSC CGL, 2 IBPS PO, 3 RRB NTPC, 4 UPSC) -->
                    <div class="pt-4 mt-2 border-t border-neutral-100 flex items-center gap-2.5 overflow-x-auto no-scrollbar text-xs font-bold">
                        <a href="posts/ssc-cgl-2026.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-neutral-50 hover:bg-neutral-100 text-neutral-700 transition-colors border border-neutral-200/80 shrink-0">
                            <span class="w-4 h-4 rounded-full bg-rose-500 text-white flex items-center justify-center text-[10px]">1</span>
                            <span>SSC CGL</span>
                        </a>
                        <a href="posts/sbi-po-june26.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-neutral-50 hover:bg-neutral-100 text-neutral-700 transition-colors border border-neutral-200/80 shrink-0">
                            <span class="w-4 h-4 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">2</span>
                            <span>IBPS PO</span>
                        </a>
                        <a href="posts/rrb-ntpc-graduate-cen-06-2026.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-neutral-50 hover:bg-neutral-100 text-neutral-700 transition-colors border border-neutral-200/80 shrink-0">
                            <span class="w-4 h-4 rounded-full bg-amber-500 text-white flex items-center justify-center text-[10px]">3</span>
                            <span>RRB NTPC</span>
                        </a>
                        <a href="posts/upsc-cds-ii-exam-2026.html" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-neutral-50 hover:bg-neutral-100 text-neutral-700 transition-colors border border-neutral-200/80 shrink-0">
                            <span class="w-4 h-4 rounded-full bg-purple-600 text-white flex items-center justify-center text-[10px]">4</span>
                            <span>UPSC</span>
                        </a>
                    </div>
                </div>

                <!-- 4. TWO SIDE-BY-SIDE CARDS: ADMIT CARDS & RESULTS -->
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
                    
                    <!-- Admit Cards Card -->
                    <div class="bg-white border border-neutral-200/90 rounded-2xl p-5 shadow-sm flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between pb-3.5 mb-3 border-b border-neutral-100">
                                <div class="flex items-center gap-2">
                                    <div class="w-6 h-6 rounded-md bg-emerald-50 text-emerald-600 flex items-center justify-center">
                                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2"/></svg>
                                    </div>
                                    <h3 class="text-sm font-bold text-neutral-900">Admit Cards</h3>
                                </div>
                                <a href="javascript:void(0)" onclick="filterByTab('admit_cards')" class="text-xs font-bold text-blue-600 hover:text-blue-800 transition-colors flex items-center gap-0.5">
                                    View All &rarr;
                                </a>
                            </div>

                            <div id="admitCardsContainer" class="flex flex-col divide-y divide-neutral-100">
                                <!-- Populated by JavaScript -->
                            </div>
                        </div>
                    </div>

                    <!-- Results Card -->
                    <div class="bg-white border border-neutral-200/90 rounded-2xl p-5 shadow-sm flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between pb-3.5 mb-3 border-b border-neutral-100">
                                <div class="flex items-center gap-2">
                                    <div class="w-6 h-6 rounded-md bg-purple-50 text-purple-600 flex items-center justify-center">
                                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
                                    </div>
                                    <h3 class="text-sm font-bold text-neutral-900">Results</h3>
                                </div>
                                <a href="javascript:void(0)" onclick="filterByTab('results')" class="text-xs font-bold text-blue-600 hover:text-blue-800 transition-colors flex items-center gap-0.5">
                                    View All &rarr;
                                </a>
                            </div>

                            <div id="resultsContainer" class="flex flex-col divide-y divide-neutral-100">
                                <!-- Populated by JavaScript -->
                            </div>
                        </div>
                    </div>

                </div>

                <!-- 5. BOTTOM ROW: TRENDING NOW & CLOSING SOON -->
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
                    
                    <!-- Trending Now Card -->
                    <div class="bg-white border border-neutral-200/90 rounded-2xl p-5 shadow-sm">
                        <div class="flex items-center justify-between pb-3.5 mb-3.5 border-b border-neutral-100">
                            <div class="flex items-center gap-2">
                                <span class="text-sm">🔥</span>
                                <h3 class="text-sm font-bold text-neutral-900">Trending Now</h3>
                            </div>
                            <a href="trending.html" class="text-xs font-bold text-blue-600 hover:text-blue-800 transition-colors">
                                View All &rarr;
                            </a>
                        </div>
                        <div class="grid grid-cols-2 gap-2 text-xs font-bold">
                            <a href="posts/bpsc-72-pre-exam-2026.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">5</span>
                                <span class="truncate">State PSC</span>
                            </a>
                            <a href="posts/bseb-stet-august26.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">6</span>
                                <span class="truncate">CTET / STET</span>
                            </a>
                            <a href="posts/up-police-constable-jan26.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">7</span>
                                <span class="truncate">Police Jobs</span>
                            </a>
                            <a href="posts/afcat-01-2026.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">8</span>
                                <span class="truncate">Defence Jobs</span>
                            </a>
                            <a href="posts/upessc-up-primary-teacher-05-2026.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">9</span>
                                <span class="truncate">Teaching Jobs</span>
                            </a>
                            <a href="posts/nta-niftee-admission.html" class="p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-2">
                                <span class="w-5 h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[10px]">10</span>
                                <span class="truncate">Admissions</span>
                            </a>
                        </div>
                    </div>

                    <!-- Closing Soon Card -->
                    <div class="bg-white border border-neutral-200/90 rounded-2xl p-5 shadow-sm">
                        <div class="flex items-center justify-between pb-3.5 mb-3.5 border-b border-neutral-100">
                            <div class="flex items-center gap-2">
                                <span class="text-sm">⏰</span>
                                <h3 class="text-sm font-bold text-neutral-900">Closing Soon</h3>
                            </div>
                            <a href="closing-soon.html" class="text-xs font-bold text-rose-600 hover:text-rose-800 transition-colors">
                                View All &rarr;
                            </a>
                        </div>
                        <div class="flex flex-col divide-y divide-neutral-100 text-xs">
                            <a href="posts/up-police-constable-jan26.html" class="py-2.5 flex items-center justify-between hover:bg-neutral-50 px-1 rounded transition-colors group">
                                <div class="flex items-center gap-2">
                                    <svg class="w-4 h-4 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                                    <span class="font-bold text-neutral-900 group-hover:text-blue-600 truncate max-w-[150px]">UP Police Constable</span>
                                </div>
                                <span class="text-[10px] text-neutral-400">Last Date: 20 Oct</span>
                                <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-rose-50 text-rose-700 border border-rose-200">2 Days Left</span>
                            </a>
                            <a href="posts/navy-btech-jan2027.html" class="py-2.5 flex items-center justify-between hover:bg-neutral-50 px-1 rounded transition-colors group">
                                <div class="flex items-center gap-2">
                                    <svg class="w-4 h-4 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                                    <span class="font-bold text-neutral-900 group-hover:text-blue-600 truncate max-w-[150px]">Navy Agniveer 2026</span>
                                </div>
                                <span class="text-[10px] text-neutral-400">Last Date: 22 Oct</span>
                                <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-rose-50 text-rose-700 border border-rose-200">4 Days Left</span>
                            </a>
                            <a href="posts/delhi-hc-jja-restorer-feb26.html" class="py-2.5 flex items-center justify-between hover:bg-neutral-50 px-1 rounded transition-colors group">
                                <div class="flex items-center gap-2">
                                    <svg class="w-4 h-4 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                                    <span class="font-bold text-neutral-900 group-hover:text-blue-600 truncate max-w-[150px]">Delhi HC Various Post</span>
                                </div>
                                <span class="text-[10px] text-neutral-400">Last Date: 25 Oct</span>
                                <span class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-amber-50 text-amber-700 border border-amber-200">7 Days Left</span>
                            </a>
                        </div>
                    </div>

                </div>

            </div>

            <!-- RIGHT COLUMN: NEWSPAPER SECTION (Span 4 out of 12) -->
            <div id="newspaperSection" class="lg:col-span-4 bg-white border border-neutral-200/90 rounded-2xl p-5 sm:p-6 shadow-sm sticky top-20">
                <div class="flex items-center justify-between pb-3.5 mb-3.5 border-b border-neutral-100">
                    <div class="flex items-center gap-2">
                        <div class="w-7 h-7 rounded-lg bg-neutral-100 text-neutral-700 flex items-center justify-center">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 20H5a2 2 0 01-2-2V6a2 2 0 012-2h10a2 2 0 012 2v1m2 13a2 2 0 01-2-2V7m2 13a2 2 0 002-2V9a2 2 0 00-2-2h-2m-4-3H9M7 16h6M7 8h6v4H7V8z"/>
                            </svg>
                        </div>
                        <h2 class="text-base font-extrabold text-neutral-900 tracking-tight">Newspaper</h2>
                    </div>
                    <a href="javascript:void(0)" onclick="alert('Viewing All Daily Employment & Cabinet News')" class="text-xs font-bold text-blue-600 hover:text-blue-800 transition-colors">
                        View All &rarr;
                    </a>
                </div>

                <!-- Category Filter Tags Row -->
                <div class="flex items-center gap-1.5 overflow-x-auto pb-3 mb-4 no-scrollbar text-xs font-semibold">
                    <button class="bg-blue-600 text-white rounded-lg px-3 py-1 text-xs shrink-0 shadow-sm">Top News</button>
                    <button class="bg-neutral-100 text-neutral-600 hover:bg-neutral-200 rounded-lg px-2.5 py-1 text-xs shrink-0 transition-colors">Editorial</button>
                    <button class="bg-neutral-100 text-neutral-600 hover:bg-neutral-200 rounded-lg px-2.5 py-1 text-xs shrink-0 transition-colors">Economy</button>
                    <button class="bg-neutral-100 text-neutral-600 hover:bg-neutral-200 rounded-lg px-2.5 py-1 text-xs shrink-0 transition-colors">Government</button>
                </div>

                <!-- News Articles List (Exact Match to Screenshot) -->
                <div class="flex flex-col divide-y divide-neutral-100">
                    
                    <!-- News Item 1 -->
                    <a href="posts/rrb-ntpc-graduate-cen-06-2026.html" class="py-3 flex items-start gap-3 hover:bg-neutral-50/80 p-1 rounded-xl transition-all group">
                        <img src="assets/news-1.jpg" alt="Cabinet" class="w-20 h-14 rounded-lg object-cover shrink-0 border border-neutral-100">
                        <div class="flex-1">
                            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                                Cabinet approves new jobs infrastructure scheme
                            </h4>
                            <span class="text-[10px] text-neutral-400 mt-1 block font-medium">2 hours ago</span>
                        </div>
                    </a>

                    <!-- News Item 2 -->
                    <a href="posts/ssc-cgl-2026.html" class="py-3 flex items-start gap-3 hover:bg-neutral-50/80 p-1 rounded-xl transition-all group">
                        <img src="assets/news-2.jpg" alt="Parliament" class="w-20 h-14 rounded-lg object-cover shrink-0 border border-neutral-100">
                        <div class="flex-1">
                            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                                Government announces new recruitment drive for youth
                            </h4>
                            <span class="text-[10px] text-neutral-400 mt-1 block font-medium">4 hours ago</span>
                        </div>
                    </a>

                    <!-- News Item 3 -->
                    <a href="posts/upsc-cds-ii-exam-2026.html" class="py-3 flex items-start gap-3 hover:bg-neutral-50/80 p-1 rounded-xl transition-all group">
                        <img src="assets/news-3.jpg" alt="Youth" class="w-20 h-14 rounded-lg object-cover shrink-0 border border-neutral-100">
                        <div class="flex-1">
                            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                                Unemployment rate shows decline in latest survey
                            </h4>
                            <span class="text-[10px] text-neutral-400 mt-1 block font-medium">6 hours ago</span>
                        </div>
                    </a>

                    <!-- News Item 4 -->
                    <a href="posts/up-police-constable-jan26.html" class="py-3 flex items-start gap-3 hover:bg-neutral-50/80 p-1 rounded-xl transition-all group">
                        <img src="assets/news-4.jpg" alt="Flag" class="w-20 h-14 rounded-lg object-cover shrink-0 border border-neutral-100">
                        <div class="flex-1">
                            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                                Important decisions from today's cabinet meeting
                            </h4>
                            <span class="text-[10px] text-neutral-400 mt-1 block font-medium">8 hours ago</span>
                        </div>
                    </a>

                    <!-- News Item 5 -->
                    <a href="posts/sbi-po-june26.html" class="py-3 flex items-start gap-3 hover:bg-neutral-50/80 p-1 rounded-xl transition-all group">
                        <img src="assets/news-5.jpg" alt="Editorial" class="w-20 h-14 rounded-lg object-cover shrink-0 border border-neutral-100">
                        <div class="flex-1">
                            <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug">
                                Daily Editorial: India's growth and employment opportunities
                            </h4>
                            <span class="text-[10px] text-neutral-400 mt-1 block font-medium">10 hours ago</span>
                        </div>
                    </a>

                </div>
            </div>

        </div>
    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-white py-8 mt-auto">
        <div class="max-w-[1400px] mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500">
            <div>
                <strong class="font-bold text-neutral-800">Bharat Job Portal</strong> &mdash; Modern, verified open-access Indian government recruitment &amp; newspaper updates.
            </div>
            <div class="flex items-center gap-4">
                <a href="index.html" class="hover:text-blue-600 font-medium">Home</a>
                <a href="trending.html" class="hover:text-blue-600 font-medium">Trending</a>
                <a href="closing-soon.html" class="hover:text-blue-600 font-medium">Closing Soon</a>
                <a href="https://github.com/nikhildswll-sys/bharat-job" target="_blank" class="hover:text-blue-600 font-medium">GitHub Repository</a>
            </div>
        </div>
    </footer>

    <!-- App Scripts -->
    <script src="data.js"></script>
    <script src="app.js"></script>
</body>
</html>
"""

with open(os.path.join(FRONTEND_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_content)

print("[OK] frontend/index.html generated with matching design!")
