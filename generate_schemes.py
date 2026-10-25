"""
RozgarOne Dedicated Government Schemes Static Page Generator
Generates high-quality, comprehensive individual HTML pages for all schemes in data/schemes.json.
Output: frontend/schemes/[slug].html
"""

import os
import re
import json
import time

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
SCHEMES_OUT_DIR = os.path.join(FRONTEND_DIR, "schemes")
SCHEMES_JSON_FILE = os.path.join(DATA_DIR, "schemes.json")
DEEP_DATA_FILE = os.path.join(DATA_DIR, "schemes_deep_data.json")

os.makedirs(SCHEMES_OUT_DIR, exist_ok=True)

def render_scheme_html(scheme, deep_data, all_schemes):
    slug = scheme.get("id") or scheme.get("slug")
    deep = deep_data.get(slug, {})

    title = deep.get("full_title") or scheme.get("title") or "Government Scheme"
    hindi_title = deep.get("hindi_title") or scheme.get("hindi_title") or title
    tagline = deep.get("tagline") or scheme.get("summary") or ""
    ministry = deep.get("ministry") or scheme.get("ministry") or "Government of India"
    launch_year = deep.get("launch_year") or "Active Scheme 2026-2027"
    budget = deep.get("budget_allocation") or "Central / State Government Scheme"
    stipend = deep.get("stipend") or scheme.get("stipend") or "Government Financial Assistance"
    badge = deep.get("badge") or scheme.get("badge") or "Official Scheme"
    overview = deep.get("overview") or scheme.get("summary") or ""

    apply_url = deep.get("apply_url") or scheme.get("apply_url") or "#"
    status_url = deep.get("status_url") or scheme.get("status_url") or apply_url
    guidelines_pdf = deep.get("guidelines_pdf") or scheme.get("guidelines_pdf") or apply_url
    ministry_url = deep.get("ministry_url") or "https://www.myscheme.gov.in/"

    key_benefits = deep.get("key_benefits") or [
        f"Official direct government benefit: {stipend}",
        "Direct Benefit Transfer (DBT) directly into Aadhaar-seeded bank account.",
        "Transparent online monitoring and step-by-step application status verification."
    ]

    eligibility = deep.get("eligibility_criteria") or [
        scheme.get("eligibility") or "Candidates can check eligibility criteria on the official portal.",
        "Must be a resident citizen of India.",
        "Must possess valid Aadhaar card and active bank account."
    ]

    documents = deep.get("documents_required") or [
        "Aadhaar Card (Mobile & Bank linked)",
        "Bank Passbook / Cancelled Cheque (DBT-enabled)",
        "Educational Marksheets / Certificates (if applicable)",
        "Income / Caste / Domicile Certificate (where required)",
        "Passport Size Photograph & Active Mobile Number"
    ]

    steps = deep.get("step_by_step_apply") or [
        {
            "step": "Step 1: Open Official Portal",
            "detail": f"Official application portal ({apply_url}) par jayein aur New Registration link par click karein."
        },
        {
            "step": "Step 2: Enter Details & Verify Aadhaar",
            "detail": "Apni vyaktigat jankari, patrachar pata aur qualification details enter karke Aadhaar OTP se verify karein."
        },
        {
            "step": "Step 3: Document Upload & Final Submit",
            "detail": "Zaroori documents upload karein, application preview check karein aur final submit karke slip download karein."
        }
    ]

    status_steps = deep.get("status_check_steps") or [
        f"Official portal ({status_url}) par 'Check Status / Beneficiary' link par click karein.",
        "Apna Registration Number ya Aadhaar number dalein aur current progress status dekhein."
    ]

    faqs = deep.get("faqs") or [
        {
            "q": f"Kya {title} ke liye koi aavedan shulk (fee) lagta hai?",
            "a": "Nahi! Bharat sarkar ki mukhya kalyankari yojnaon ke official portal par aavedan karna 100% nishulk hota hai."
        },
        {
            "q": "Paisa kis bank account mein aayega?",
            "a": "Rashi seedhe aapke us bank khate mein aati hai jo aapke Aadhaar number se NPCI mapping dwara linked ho."
        }
    ]

    helpline = deep.get("helpline") or {
        "phone": "1800-111-555 (National Government Portal)",
        "email": "support@myscheme.gov.in",
        "hours": "Monday to Saturday, 9:00 AM to 6:00 PM"
    }

    # Related Schemes
    related_schemes = [s for s in all_schemes if (s.get("id") or s.get("slug")) != slug][:6]

    # Benefits HTML
    benefits_html = "".join([
        f'<li class="flex items-start gap-3 p-3.5 rounded-xl bg-white dark:bg-slate-900 border border-neutral-200/80 dark:border-slate-800 shadow-2xs">'
        f'<span class="text-emerald-500 font-bold text-lg leading-none shrink-0">✓</span>'
        f'<span class="text-xs sm:text-sm font-medium text-neutral-800 dark:text-slate-200">{b}</span>'
        f'</li>' for b in key_benefits
    ])

    # Eligibility HTML
    eligibility_html = "".join([
        f'<li class="flex items-start gap-3 p-3.5 rounded-xl bg-white dark:bg-slate-900 border border-neutral-200/80 dark:border-slate-800 shadow-2xs">'
        f'<span class="text-blue-600 font-bold text-base leading-none shrink-0">●</span>'
        f'<span class="text-xs sm:text-sm font-medium text-neutral-800 dark:text-slate-200">{e}</span>'
        f'</li>' for e in eligibility
    ])

    # Documents HTML
    docs_html = "".join([
        f'<li class="flex items-center gap-3 p-3 rounded-xl bg-neutral-50 dark:bg-slate-800/60 border border-neutral-200/60 dark:border-slate-700/60 text-xs sm:text-sm font-semibold text-neutral-800 dark:text-slate-200">'
        f'<span class="text-base shrink-0">📄</span><span>{d}</span></li>' for d in documents
    ])

    # Steps HTML
    steps_html = "".join([
        f'<div class="flex items-start gap-4 p-4 rounded-2xl bg-white dark:bg-slate-900 border border-neutral-200/80 dark:border-slate-800 shadow-2xs">'
        f'<div class="w-8 h-8 rounded-xl bg-blue-600 text-white font-black text-sm flex items-center justify-center shrink-0">{i+1}</div>'
        f'<div><h4 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white mb-1">{st["step"]}</h4>'
        f'<p class="text-xs text-neutral-600 dark:text-slate-300 leading-relaxed">{st["detail"]}</p></div>'
        f'</div>' for i, st in enumerate(steps)
    ])

    # Status Steps HTML
    status_steps_html = "".join([
        f'<li class="flex items-start gap-3 text-xs sm:text-sm font-medium text-neutral-700 dark:text-slate-300">'
        f'<span class="w-5 h-5 rounded-full bg-blue-100 text-blue-700 dark:bg-blue-950 dark:text-blue-300 text-xs font-bold flex items-center justify-center shrink-0">{i+1}</span>'
        f'<span>{ss}</span></li>' for i, ss in enumerate(status_steps)
    ])

    # FAQs HTML
    faqs_html = "".join([
        f'<div class="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-neutral-200/80 dark:border-slate-800 shadow-2xs">'
        f'<h4 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white mb-2 flex items-center gap-2">'
        f'<span class="text-blue-600">❓</span><span>{f["q"]}</span></h4>'
        f'<p class="text-xs text-neutral-600 dark:text-slate-300 leading-relaxed pl-6">{f["a"]}</p>'
        f'</div>' for f in faqs
    ])

    # Related Schemes HTML
    related_html = "".join([
        f'<a href="/schemes/{r.get("id") or r.get("slug")}.html" class="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-neutral-200/80 dark:border-slate-800 hover:border-blue-500 shadow-2xs hover:shadow-md transition-all group flex flex-col justify-between">'
        f'<div>'
        f'<span class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-blue-50 text-blue-700 dark:bg-blue-950 dark:text-blue-300 mb-2 inline-block">{r.get("badge", "Govt Scheme")}</span>'
        f'<h4 class="text-xs sm:text-sm font-bold text-neutral-900 dark:text-white group-hover:text-blue-600 transition-colors line-clamp-2 mb-1.5">{r.get("title")}</h4>'
        f'<p class="text-[11px] text-neutral-500 dark:text-slate-400 line-clamp-2 mb-3">{r.get("summary", "")}</p>'
        f'</div>'
        f'<span class="text-xs font-bold text-blue-600 dark:text-blue-400 flex items-center gap-1 group-hover:translate-x-1 transition-transform">Details Dekhein &rarr;</span>'
        f'</a>' for r in related_schemes
    ])

    # Text for Voice TTS
    speech_text = f"{title}. {tagline}. Is yojana mein labharthi ko milta hai {stipend}. Patrata aur official online aavedan ki poori jankari niche page par uplabdh hai."
    speech_text_escaped = speech_text.replace('"', '&quot;').replace("'", "\\'")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — Full Eligibility, Apply Online & Status | RozgarOne</title>
    
    <meta name="description" content="{title} ({hindi_title}): Check complete eligibility criteria, financial benefits of {stipend}, required documents checklist, how to apply step-by-step, and official direct portal login.">
    <meta name="keywords" content="{title}, {hindi_title}, sarkari yojana, online apply, eligibility criteria, required documents, ekyc status, official website, rozgarone">
    <link rel="canonical" href="https://rozgarone.online/schemes/{slug}.html">

    <!-- Open Graph & Social Preview -->
    <meta property="og:type" content="article">
    <meta property="og:url" content="https://rozgarone.online/schemes/{slug}.html">
    <meta property="og:site_name" content="RozgarOne">
    <meta property="og:title" content="{title} — Official Eligibility & Apply Online">
    <meta property="og:description" content="{tagline} | Financial Benefit: {stipend}. Apply now on the official government portal.">
    <meta property="og:image" content="https://rozgarone.online/assets/og-image.jpg">
    <meta name="twitter:card" content="summary_large_image">

    <meta name="theme-color" content="#2563eb">
    <link rel="shortcut icon" href="/favicon.ico" type="image/x-icon">
    <link rel="icon" href="/favicon.ico" type="image/x-icon">
    <link rel="apple-touch-icon" href="/apple-touch-icon.png">

    <!-- Schema.org GovernmentService & Breadcrumbs -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "GovernmentService",
          "name": "{title}",
          "alternateName": "{hindi_title}",
          "description": "{tagline}",
          "provider": {{
            "@type": "GovernmentOrganization",
            "name": "{ministry}"
          }},
          "url": "https://rozgarone.online/schemes/{slug}.html"
        }},
        {{
          "@type": "BreadcrumbList",
          "itemListElement": [
            {{
              "@type": "ListItem",
              "position": 1,
              "name": "Home",
              "item": "https://rozgarone.online/"
            }},
            {{
              "@type": "ListItem",
              "position": 2,
              "name": "Sarkari Yojana",
              "item": "https://rozgarone.online/schemes.html"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{title}",
              "item": "https://rozgarone.online/schemes/{slug}.html"
            }}
          ]
        }}
      ]
    }}
    </script>

    <!-- Dark Mode Anti-Flicker & Theme Init -->
    <script>
        (function() {{
            var t = localStorage.getItem('rozgar_theme');
            if (t === 'dark') {{
                document.documentElement.classList.add('dark');
            }} else {{
                document.documentElement.classList.remove('dark');
            }}
        }})();
    </script>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{ darkMode: 'class' }};
    </script>
    <link rel="stylesheet" href="/assets/dark-mode.css">
    <script src="/assets/theme.js" defer></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
    <style>
        body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
</head>
<body class="bg-[#f8fafc] text-neutral-900 transition-colors duration-200 min-h-screen flex flex-col dark:bg-slate-950 dark:text-slate-100 selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Bar -->
    <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-neutral-200 dark:bg-slate-900/95 dark:border-slate-800 transition-colors">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="/" class="flex items-center gap-2 group">
                    <img src="/assets/favicon-48x48.png" alt="RozgarOne Logo" class="h-8 w-8 rounded-xl object-contain transition-transform group-hover:scale-105">
                    <span class="font-extrabold text-xl tracking-tight text-neutral-900 dark:text-white leading-none">Rozgar<span class="text-blue-600 dark:text-blue-400">One</span></span>
                </a>
                <span class="hidden sm:inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-100 text-amber-800 dark:bg-amber-950/60 dark:text-amber-300 border border-amber-300 dark:border-amber-800">
                    🏛️ Sarkari Yojana
                </span>
            </div>

            <!-- Nav Links -->
            <nav class="hidden lg:flex items-center gap-6 text-xs font-semibold">
                <a href="/" class="text-neutral-600 hover:text-blue-600 dark:text-slate-300 dark:hover:text-blue-400 transition-colors">Home</a>
                <a href="/schemes.html" class="text-blue-600 dark:text-blue-400 font-bold">All Schemes (सभी योजनाएं)</a>
                <a href="/prep.html" class="text-indigo-600 dark:text-indigo-400 font-bold">Prep Zone</a>
                <a href="/tools.html" class="text-neutral-600 hover:text-blue-600 dark:text-slate-300 dark:hover:text-blue-400 transition-colors">Tools</a>
            </nav>

            <div class="flex items-center gap-2 sm:gap-3">
                <button id="themeToggleBtn" aria-label="Toggle Dark Mode" class="p-2 rounded-xl text-neutral-500 hover:text-neutral-900 bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800 dark:text-slate-300 dark:hover:text-white transition-colors">
                    <svg class="w-4 h-4 sm:w-5 sm:h-5 dark:hidden" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
                    <svg class="w-4 h-4 sm:w-5 sm:h-5 hidden dark:block" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 9h-1m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
                </button>
                <a href="/schemes.html" class="px-3 py-1.5 sm:px-4 sm:py-2 rounded-xl text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 transition-all shadow-xs flex items-center gap-1">
                    <span>&larr;</span> <span>All Schemes</span>
                </a>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="max-w-6xl mx-auto px-3 sm:px-6 py-6 sm:py-8 flex-1 w-full">
        
        <!-- Breadcrumbs -->
        <nav class="flex items-center gap-2 text-xs font-semibold text-neutral-500 dark:text-slate-400 mb-4 overflow-x-auto no-scrollbar">
            <a href="/" class="hover:text-blue-600 transition-colors shrink-0">Home</a>
            <span>&rsaquo;</span>
            <a href="/schemes.html" class="hover:text-blue-600 transition-colors shrink-0">Sarkari Yojana</a>
            <span>&rsaquo;</span>
            <span class="text-neutral-900 dark:text-white truncate">{title}</span>
        </nav>

        <!-- Hero Header Box -->
        <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-br from-blue-50/80 via-white to-neutral-50 dark:from-slate-900 dark:via-slate-900/90 dark:to-slate-950 border border-neutral-200 dark:border-slate-800 shadow-sm mb-8 relative overflow-hidden">
            <div class="flex flex-wrap items-center gap-2 mb-3">
                <span class="px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider bg-blue-600 text-white shadow-2xs">
                    {badge}
                </span>
                <span class="px-3 py-1 rounded-full text-xs font-bold bg-amber-100 text-amber-900 dark:bg-amber-950/80 dark:text-amber-300 border border-amber-300 dark:border-amber-800">
                    🏛️ {ministry}
                </span>
                <span class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-100 text-emerald-900 dark:bg-emerald-950/80 dark:text-emerald-300 border border-emerald-300 dark:border-emerald-800">
                    ⚡ {launch_year}
                </span>
            </div>

            <h1 class="text-2xl sm:text-3xl md:text-4xl font-black text-neutral-900 dark:text-white tracking-tight mb-2 leading-tight">
                {title}
            </h1>
            <p class="text-base sm:text-lg font-bold text-blue-600 dark:text-blue-400 mb-3">
                {hindi_title}
            </p>
            <p class="text-xs sm:text-sm text-neutral-600 dark:text-slate-300 max-w-3xl leading-relaxed mb-6">
                {tagline}
            </p>

            <!-- Monetary Benefit Highlight Card -->
            <div class="p-4 sm:p-5 rounded-2xl bg-emerald-50 dark:bg-emerald-950/40 border-2 border-emerald-300/80 dark:border-emerald-800/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-6 shadow-xs">
                <div class="flex items-center gap-3">
                    <span class="text-3xl sm:text-4xl shrink-0">💰</span>
                    <div>
                        <span class="text-[11px] font-black uppercase tracking-wider text-emerald-800 dark:text-emerald-300 block">Sarkari Sahayata Rashi / Financial Benefit</span>
                        <span class="text-base sm:text-xl font-black text-emerald-950 dark:text-emerald-100">{stipend}</span>
                    </div>
                </div>
                
                <!-- Voice Speaker Button -->
                <button onclick="playSchemeVoice()" id="schemeVoiceBtn" class="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold bg-white dark:bg-slate-900 text-neutral-800 dark:text-slate-100 border border-emerald-300 dark:border-emerald-800 hover:bg-emerald-100 dark:hover:bg-slate-800 transition-all shadow-2xs shrink-0 cursor-pointer">
                    <span id="schemeVoiceIcon">🔊</span>
                    <span id="schemeVoiceText">Aawaz Sunein (Listen)</span>
                </button>
            </div>

            <!-- Primary 4-Action Hub Buttons -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-2xl text-xs sm:text-sm font-black text-white bg-blue-600 hover:bg-blue-700 shadow-md hover:shadow-lg transition-all text-center">
                    <span>🚀 Official Apply Portal</span>
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                </a>
                <a href="{status_url}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-2xl text-xs sm:text-sm font-black text-neutral-800 dark:text-white bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 border border-neutral-300 dark:border-slate-700 shadow-xs transition-all text-center">
                    <span>🔍 Check Status / e-KYC</span>
                </a>
                <a href="{guidelines_pdf}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-2xl text-xs sm:text-sm font-bold text-neutral-700 dark:text-slate-200 bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800/80 dark:hover:bg-slate-700 transition-all text-center">
                    <span>📄 Guidelines / Notification</span>
                </a>
                <a href="{ministry_url}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-2xl text-xs sm:text-sm font-bold text-neutral-700 dark:text-slate-200 bg-neutral-100 hover:bg-neutral-200 dark:bg-slate-800/80 dark:hover:bg-slate-700 transition-all text-center">
                    <span>🏛️ Ministry Website</span>
                </a>
            </div>
        </div>

        <!-- Main Body Grid: Left Content (8 Cols) + Right Sticky Card (4 Cols) -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
            
            <!-- LEFT CONTENT COLUMN (8 Cols) -->
            <div class="lg:col-span-8 flex flex-col gap-8">
                
                <!-- 1. Overview Section -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-3 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-blue-600"></span>
                        <span>Yojana Ka Uddeshya &amp; Overview (परिचय)</span>
                    </h2>
                    <p class="text-xs sm:text-sm text-neutral-700 dark:text-slate-300 leading-relaxed">
                        {overview}
                    </p>
                </section>

                <!-- 2. Key Benefits Section -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-emerald-500"></span>
                        <span>Labh &amp; Financial Benefits (योजना के फायदे)</span>
                    </h2>
                    <ul class="flex flex-col gap-2.5">
                        {benefits_html}
                    </ul>
                </section>

                <!-- 3. Eligibility Criteria Section -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-blue-600"></span>
                        <span>Patrata &amp; Eligibility Criteria (पात्रता शर्तें)</span>
                    </h2>
                    <ul class="flex flex-col gap-2.5">
                        {eligibility_html}
                    </ul>
                </section>

                <!-- 4. Required Documents Checklist -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-amber-500"></span>
                        <span>Zaroori Dastavez (Required Documents Checklist)</span>
                    </h2>
                    <ul class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        {docs_html}
                    </ul>
                </section>

                <!-- 5. Step-by-Step "How to Apply" -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-indigo-600"></span>
                        <span>Online Avedan Kaise Karein (Step-by-Step Apply Guide)</span>
                    </h2>
                    <div class="flex flex-col gap-3">
                        {steps_html}
                    </div>
                </section>

                <!-- 6. Step-by-Step Status & eKYC -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-purple-600"></span>
                        <span>Application Status &amp; e-KYC Kaise Check Karein</span>
                    </h2>
                    <ul class="flex flex-col gap-2.5 p-4 rounded-2xl bg-neutral-50 dark:bg-slate-800/60 border border-neutral-200/70 dark:border-slate-700/60">
                        {status_steps_html}
                    </ul>
                </section>

                <!-- 7. FAQs Section -->
                <section class="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h2 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-4 flex items-center gap-2">
                        <span class="w-2.5 h-5 rounded bg-blue-600"></span>
                        <span>Frequently Asked Questions (महत्वपूर्ण सवाल-जवाब)</span>
                    </h2>
                    <div class="flex flex-col gap-3">
                        {faqs_html}
                    </div>
                </section>

                <!-- Bottom Sticky Call to Action Card -->
                <div class="p-6 rounded-3xl bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <div>
                        <h3 class="text-base sm:text-lg font-black mb-1">Taiyar Hain Avedan Karne Ke Liye?</h3>
                        <p class="text-xs text-blue-100">Seedhe official government portal par 1-click me aavedan karein.</p>
                    </div>
                    <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
                       class="px-6 py-3 rounded-xl text-xs sm:text-sm font-black bg-white text-blue-700 hover:bg-neutral-100 shadow-md transition-all text-center shrink-0">
                        Apply Online Now &rarr;
                    </a>
                </div>

            </div>

            <!-- RIGHT STICKY SIDEBAR (4 Cols) -->
            <div class="lg:col-span-4 flex flex-col gap-6 sticky top-20">
                
                <!-- Quick Info Box -->
                <div class="p-5 sm:p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h3 class="text-xs font-black uppercase tracking-wider text-neutral-400 dark:text-slate-500 mb-4">
                        ⚡ Quick Fact Sheet
                    </h3>
                    <div class="divide-y divide-neutral-100 dark:divide-slate-800 text-xs">
                        <div class="py-2.5 flex items-center justify-between">
                            <span class="text-neutral-500 dark:text-slate-400">Scheme Category</span>
                            <span class="font-bold text-neutral-900 dark:text-white capitalize">{scheme.get("category", "Central")}</span>
                        </div>
                        <div class="py-2.5 flex items-center justify-between">
                            <span class="text-neutral-500 dark:text-slate-400">Application Mode</span>
                            <span class="font-bold text-emerald-600 dark:text-emerald-400">100% Online Portal</span>
                        </div>
                        <div class="py-2.5 flex items-center justify-between">
                            <span class="text-neutral-500 dark:text-slate-400">Application Fee</span>
                            <span class="font-bold text-blue-600 dark:text-blue-400">₹0 (Free / Nishulk)</span>
                        </div>
                        <div class="py-2.5 flex items-center justify-between">
                            <span class="text-neutral-500 dark:text-slate-400">Payment Mode</span>
                            <span class="font-bold text-neutral-900 dark:text-white">DBT to Bank Account</span>
                        </div>
                        <div class="py-2.5 flex items-center justify-between">
                            <span class="text-neutral-500 dark:text-slate-400">Active Session</span>
                            <span class="font-bold text-neutral-900 dark:text-white">2026-2027</span>
                        </div>
                    </div>

                    <div class="mt-5 pt-4 border-t border-neutral-100 dark:border-slate-800 flex flex-col gap-2">
                        <a href="{apply_url}" target="_blank" rel="noopener noreferrer" 
                           class="w-full py-2.5 px-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs flex items-center justify-center gap-1.5 transition-all text-center shadow-xs">
                            <span>Open Official Apply Portal</span>
                            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                        </a>
                        <a href="{status_url}" target="_blank" rel="noopener noreferrer" 
                           class="w-full py-2.5 px-3 rounded-xl bg-neutral-100 dark:bg-slate-800 hover:bg-neutral-200 dark:hover:bg-slate-700 text-neutral-800 dark:text-slate-100 font-bold text-xs flex items-center justify-center gap-1.5 transition-colors text-center">
                            <span>Check Status / e-KYC</span>
                        </a>
                    </div>
                </div>

                <!-- Helpline / Contact Card -->
                <div class="p-5 sm:p-6 rounded-3xl bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 shadow-xs">
                    <h3 class="text-xs font-black uppercase tracking-wider text-neutral-400 dark:text-slate-500 mb-3 flex items-center gap-1.5">
                        <span>📞</span> Official Helpdesk
                    </h3>
                    <div class="text-xs flex flex-col gap-2">
                        <div class="p-3 rounded-xl bg-neutral-50 dark:bg-slate-800/60 border border-neutral-200/60 dark:border-slate-700/60">
                            <span class="text-neutral-500 dark:text-slate-400 block text-[11px]">Toll-Free Phone:</span>
                            <strong class="font-bold text-neutral-900 dark:text-white">{helpline.get("phone", "1800-111-555")}</strong>
                        </div>
                        <div class="p-3 rounded-xl bg-neutral-50 dark:bg-slate-800/60 border border-neutral-200/60 dark:border-slate-700/60">
                            <span class="text-neutral-500 dark:text-slate-400 block text-[11px]">Support Email:</span>
                            <strong class="font-bold text-blue-600 dark:text-blue-400 break-all">{helpline.get("email", "support@myscheme.gov.in")}</strong>
                        </div>
                    </div>
                </div>

            </div>

        </div>

        <!-- Related Popular Schemes Section -->
        <section class="mt-12 pt-8 border-t border-neutral-200 dark:border-slate-800">
            <h3 class="text-base sm:text-lg font-black text-neutral-900 dark:text-white mb-6 flex items-center gap-2">
                <span class="w-2.5 h-5 rounded bg-blue-600"></span>
                <span>Other Popular Government Schemes (अन्य महत्वपूर्ण योजनाएं)</span>
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {related_html}
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="mt-12 bg-white dark:bg-slate-900 border-t border-neutral-200 dark:border-slate-800 py-8 transition-colors">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-neutral-500 dark:text-slate-400">
            <div class="flex items-center gap-2">
                <img src="/assets/favicon-48x48.png" alt="RozgarOne" class="w-6 h-6 rounded-lg">
                <span class="font-bold text-neutral-900 dark:text-white">RozgarOne</span> &copy; 2026. All Rights Reserved.
            </div>
            <div class="flex items-center gap-4 font-semibold">
                <a href="/schemes.html" class="hover:text-blue-600 transition-colors">Sarkari Yojana</a>
                <a href="/prep.html" class="hover:text-blue-600 transition-colors">Prep Zone</a>
                <a href="/admit-card.html" class="hover:text-blue-600 transition-colors">Admit Card</a>
                <a href="/results.html" class="hover:text-blue-600 transition-colors">Results</a>
            </div>
        </div>
    </footer>

    <!-- Audio Speech Engine Script -->
    <script>
        var currentAudio = null;
        var isPlaying = false;

        function playSchemeVoice() {{
            var btn = document.getElementById('schemeVoiceBtn');
            var icon = document.getElementById('schemeVoiceIcon');
            var text = document.getElementById('schemeVoiceText');

            if (isPlaying && currentAudio) {{
                currentAudio.pause();
                currentAudio = null;
                isPlaying = false;
                if (window.speechSynthesis) window.speechSynthesis.cancel();
                icon.textContent = '🔊';
                text.textContent = 'Aawaz Sunein (Listen)';
                return;
            }}

            var speechText = "{speech_text_escaped}";
            var encoded = encodeURIComponent(speechText.slice(0, 200));
            var audioUrl = 'https://translate.google.com/translate_tts?ie=UTF-8&tl=hi&client=tw-ob&q=' + encoded;

            icon.textContent = '⏹️';
            text.textContent = 'Rokein (Stop)';
            isPlaying = true;

            try {{
                currentAudio = new Audio(audioUrl);
                currentAudio.onended = function() {{
                    isPlaying = false;
                    icon.textContent = '🔊';
                    text.textContent = 'Aawaz Sunein (Listen)';
                }};
                currentAudio.onerror = function() {{
                    fallbackSpeech(speechText);
                }};
                currentAudio.play().catch(function() {{
                    fallbackSpeech(speechText);
                }});
            }} catch(e) {{
                fallbackSpeech(speechText);
            }}
        }}

        function fallbackSpeech(text) {{
            if ('speechSynthesis' in window) {{
                var u = new SpeechSynthesisUtterance(text);
                u.lang = 'hi-IN';
                u.rate = 0.95;
                u.onend = function() {{
                    isPlaying = false;
                    document.getElementById('schemeVoiceIcon').textContent = '🔊';
                    document.getElementById('schemeVoiceText').textContent = 'Aawaz Sunein (Listen)';
                }};
                window.speechSynthesis.speak(u);
            }}
        }}
    </script>

    <!-- AI Chatbot Widget -->
    <script src="/assets/ai-chat.js?v=12" defer></script>
</body>
</html>"""
    return html

def generate_all_scheme_pages():
    print("=" * 70)
    print(">>> GENERATING DEDICATED SARKARI YOJANA PAGES")
    print("=" * 70)

    # 1. Load data
    if not os.path.exists(SCHEMES_JSON_FILE):
        print(f"[-] {SCHEMES_JSON_FILE} not found.")
        return 0

    with open(SCHEMES_JSON_FILE, "r", encoding="utf-8") as f:
        all_schemes = json.load(f)

    deep_data = {}
    if os.path.exists(DEEP_DATA_FILE):
        with open(DEEP_DATA_FILE, "r", encoding="utf-8") as f:
            deep_data = json.load(f)

    count = 0
    generated_urls = []

    for scheme in all_schemes:
        slug = scheme.get("id") or scheme.get("slug")
        if not slug:
            continue

        html = render_scheme_html(scheme, deep_data, all_schemes)
        out_path = os.path.join(SCHEMES_OUT_DIR, f"{slug}.html")

        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)

        generated_urls.append(f"https://rozgarone.online/schemes/{slug}.html")
        count += 1

    print(f"[SUCCESS] Generated {count} dedicated scheme HTML pages in {SCHEMES_OUT_DIR}!")

    # 2. Also update sitemap.xml with all individual scheme pages
    sitemap_path = os.path.join(FRONTEND_DIR, "sitemap.xml")
    if os.path.exists(sitemap_path):
        try:
            with open(sitemap_path, "r", encoding="utf-8") as f:
                sitemap_content = f.read()

            new_entries = []
            for u in generated_urls:
                if u not in sitemap_content:
                    new_entries.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>{time.strftime('%Y-%m-%d', time.gmtime())}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
  </url>""")

            if new_entries:
                insert_chunk = "\n" + "\n".join(new_entries)
                sitemap_content = sitemap_content.replace("</urlset>", insert_chunk + "\n</urlset>")
                with open(sitemap_path, "w", encoding="utf-8") as f:
                    f.write(sitemap_content)
                print(f"[OK] Added {len(new_entries)} scheme pages to frontend/sitemap.xml!")
        except Exception as e:
            print("[-] Sitemap update error:", e)

    return count

if __name__ == "__main__":
    generate_all_scheme_pages()
