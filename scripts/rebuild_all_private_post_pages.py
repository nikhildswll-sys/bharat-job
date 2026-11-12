import os
import sys
import urllib.parse

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
assets_dir = os.path.join(BASE_DIR, "frontend", "assets")
os.makedirs(assets_dir, exist_ok=True)

square_logos = {
    # Amazon
    "logo-amazon.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#131921"/>
  <text x="50" y="48" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="22" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">amazon</text>
  <path d="M26 60 Q50 74 74 60" fill="none" stroke="#FF9900" stroke-width="4.2" stroke-linecap="round"/>
  <path d="M70 56 L77 61 L71 65 Z" fill="#FF9900"/>
</svg>""",

    # Zomato
    "logo-zomato.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#E23744"/>
  <text x="50" y="58" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="26" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.8">zomato</text>
</svg>""",

    # Blinkit
    "logo-blinkit.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#F8CB46"/>
  <text x="50" y="58" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="25" fill="#0C831F" text-anchor="middle" letter-spacing="-0.6">blink<tspan fill="#1C1C1C">it</tspan></text>
</svg>""",

    # Rapido
    "logo-rapido.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#FFDE00"/>
  <circle cx="50" cy="36" r="14" fill="none" stroke="#222222" stroke-width="4.5"/>
  <circle cx="50" cy="36" r="5" fill="#222222"/>
  <path d="M40 26 L60 26" stroke="#222222" stroke-width="3.5" stroke-linecap="round"/>
  <text x="50" y="68" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="21" fill="#222222" text-anchor="middle" letter-spacing="-0.4">rapido</text>
</svg>""",

    # Swiggy
    "logo-swiggy.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#FC8019"/>
  <g transform="translate(25, 14) scale(1.15)">
    <path d="M22 2 C13 2 6 8.5 6 17 C6 26 22 38 22 38 C22 38 38 26 38 17 C38 8.5 31 2 22 2 Z" fill="#FFFFFF"/>
    <path d="M22 10 C18 10 16 12 16 14 C16 17 20 17 22 19 C24 21 24 22 24 24 C24 26 22 28 19 28" fill="none" stroke="#FC8019" stroke-width="3.2" stroke-linecap="round"/>
  </g>
  <text x="50" y="76" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="16" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">SWIGGY</text>
</svg>""",

    # Swiggy Instamart
    "logo-instamart.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#2B0E44"/>
  <text x="50" y="38" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="800" font-size="12" fill="#FC8019" text-anchor="middle" letter-spacing="2">SWIGGY</text>
  <text x="50" y="66" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="20" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">instamart</text>
</svg>""",

    # Jio / Reliance
    "logo-jio.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <circle cx="50" cy="50" r="48" fill="#0A3C94"/>
  <circle cx="50" cy="50" r="43" fill="#E11925"/>
  <text x="50" y="60" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="34" fill="#FFFFFF" text-anchor="middle" letter-spacing="-1">Jio</text>
</svg>"""
}

def ensure_square_logos():
    for name, svg_code in square_logos.items():
        with open(os.path.join(assets_dir, name), "w", encoding="utf-8") as f:
            f.write(svg_code)

# 2. Master Government-Identical Template Generator
def render_gov_identical_page(job):
    slug = job["slug"]
    title = job["title"]
    company = job["company"]
    short_title = job.get("short_title", title)
    vacancies = job.get("vacancies", "Open Vacancies")
    salary_range = job.get("salary_range", "Industry Standard")
    in_hand = job.get("in_hand", salary_range)
    job_type = job.get("job_type", "Full-Time Corporate")
    location = job.get("location", "PAN India")
    qualification = job.get("qualification", "10th Pass / 12th Pass / Any Graduate")
    min_age = job.get("min_age", "18")
    max_age = job.get("max_age", "35")
    age_rules = job.get("age_rules", "Standard company HR relaxation rules apply as per corporate norms.")
    start_date = job.get("start_date", "Active Now")
    last_date = job.get("last_date", "Rolling Hiring / Apply Today")
    kya_kaam_hoga = job.get("kya_kaam_hoga", [])
    selection_process = job.get("selection_process", [])
    how_to_apply = job.get("how_to_apply", [])
    official_apply_url = job.get("official_apply_url", "https://rozgarone.online/private-jobs.html")
    official_website = job.get("official_website", "https://rozgarone.online")
    logo_file = job.get("logo_file", "logo-amazon.svg")
    pdf_file = job["slug"].replace(".html", ".pdf")

    is_expired = job.get("is_expired", False)
    clean_last_date = last_date.split("(")[0].strip()

    if is_expired:
        expiry_banner_html = f"""        <!-- Expiry Status Banner -->
        <div class="p-4 bg-rose-50 border border-rose-200 rounded-2xl text-xs sm:text-sm text-rose-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">🔴</span>
            <div>
                <strong class="font-bold">Application Window Closed ({clean_last_date}):</strong> 
                The official application deadline for this recruitment drive has passed. Online applications are no longer accepted. This notification, syllabus pattern, and eligibility details are archived for candidate reference & record.
            </div>
        </div>"""
        status_badge_html = '<span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg bg-rose-50 text-rose-700 border-rose-200 border">Applications Closed (Archive)</span>'
        apply_button_html = f"""                <!-- Closed Portal Button -->
                <a href="{official_website}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-slate-700 hover:bg-slate-800 shadow-sm transition-all">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/></svg>
                    Applications Closed &bull; Visit Official Careers
                </a>"""
        status_quick_spec = '<span class="text-rose-700 text-xs font-bold text-right bg-rose-50 px-2 py-0.5 rounded border border-rose-200">Window Closed (Archive Record)</span>'
        table_apply_row = f"""                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">Application Status</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-rose-50 text-rose-700 font-bold border border-rose-200">Window Closed</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="{official_website}" target="_blank" rel="noopener noreferrer" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-slate-600 text-white hover:bg-slate-700 transition-colors shadow-xs">
                                    <span>Closed &bull; Official Site</span>
                                </a>
                            </td>
                        </tr>"""
    else:
        expiry_banner_html = f"""        <!-- Expiry Status & Candidate Advisory Banners -->
        <div class="p-4 bg-emerald-50 border border-emerald-200 rounded-2xl text-xs sm:text-sm text-emerald-900 leading-relaxed mb-5 flex items-start gap-3 shadow-xs">
            <span class="text-xl shrink-0">✅</span>
            <div>
                <strong class="font-bold">Application Window Active:</strong> 
                Online applications are currently being accepted. Candidates are advised to submit forms well before the closing date ({clean_last_date}).
            </div>
        </div>"""
        status_badge_html = '<span class="text-[11px] font-bold px-2.5 py-0.5 rounded-lg bg-emerald-50 text-emerald-700 border-emerald-200 border">Application Open</span>'
        apply_button_html = f"""                <!-- Emerald Apply Online Portal -->
                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-emerald-600 hover:bg-emerald-700 shadow-sm transition-all hover:scale-[1.02]">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                    Apply Online Portal
                </a>"""
        status_quick_spec = '<span class="text-emerald-700 text-xs font-bold text-right bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Active Now</span>'
        table_apply_row = f"""                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">Apply Online Portal</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-emerald-50 text-emerald-700 font-bold border border-emerald-200">Official Portal</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-emerald-600 text-white hover:bg-emerald-700 transition-colors shadow-xs">
                                    <span>Apply Online</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                            </td>
                        </tr>"""

    # If logo file is missing or invalid, fallback safely
    if not os.path.exists(os.path.join(assets_dir, logo_file)):
        if "reliance" in slug or "jio" in slug:
            logo_file = "logo-jio.svg"
        elif "amazon" in slug:
            logo_file = "logo-amazon.svg"
        elif "zomato" in slug:
            logo_file = "logo-zomato.svg"
        elif "blinkit" in slug:
            logo_file = "logo-blinkit.svg"
        elif "rapido" in slug:
            logo_file = "logo-rapido.svg"
        elif "swiggy" in slug or "instamart" in slug:
            logo_file = "logo-swiggy.svg"
        else:
            logo_file = "logo-default.svg"

    # WhatsApp & Telegram encoded strings
    whatsapp_share_text = f"{title} - Check Eligibility, Vacancy Details & Apply 100% Free at RozgarOne: https://rozgarone.online/private-posts/{slug}"
    encoded_whatsapp = urllib.parse.quote(whatsapp_share_text)
    encoded_telegram = urllib.parse.quote(f"{title} - 100% Free Official Apply Portal: https://rozgarone.online/private-posts/{slug}")

    # Build work duties HTML
    if not kya_kaam_hoga:
        kya_kaam_hoga = [
            f"Perform key daily operational responsibilities for {company} within assigned territory or virtual remote desk.",
            "Complete assigned workflows according to standard company guidelines, quality protocols, and turn-around times.",
            "Coordinate with team leads, mentors, and branch/hub management for continuous performance improvement.",
            "Maintain professional communication standards, attendance discipline, and complete weekly milestones."
        ]

    kaam_html = "".join([f"""<li class="flex items-start gap-2.5">
                            <span class="text-blue-600 font-bold shrink-0 mt-0.5">•</span>
                            <span class="text-neutral-700 leading-relaxed font-medium">{k}</span>
                        </li>""" for k in kya_kaam_hoga])

    # Build selection process HTML
    if not selection_process:
        selection_process = [
            "Online Application Form Submission on Official Career Portal",
            "Resume Screening & Basic Eligibility Verification",
            "Virtual Technical / Telephonic Assessment Round",
            "Document Verification & Final Offer Letter Release"
        ]

    selection_html = "".join([f"""<div class="flex items-center gap-3 p-3 rounded-xl bg-neutral-50 border border-neutral-200">
                            <span class="w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center font-bold text-xs shrink-0">{i+1}</span>
                            <span class="text-xs font-semibold text-neutral-800">{step}</span>
                        </div>""" for i, step in enumerate(selection_process)])

    # Build how to apply steps HTML
    if not how_to_apply:
        how_to_apply = [
            f"Click on the 'Apply Online Portal' button to open the official verified {company} careers registration page.",
            "Carefully review the job description, eligibility requirements, and work location / remote policy.",
            "Fill in your basic information (Name, Mobile Number, Email ID, Education, and Work Experience).",
            "Upload your updated Resume / CV and submit your application with zero application fee (₹0 Free)."
        ]

    apply_steps_html = "".join([f"""<li class="flex items-start gap-2.5 text-xs text-neutral-700 leading-relaxed">
                        <span class="w-5 h-5 rounded-md bg-blue-100 text-blue-800 flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">{i+1}</span>
                        <span>{step}</span>
                    </li>""" for i, step in enumerate(how_to_apply)])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} &mdash; RozgarOne</title>
    <meta name="description" content="{title}: Full notification, vacancies, dates, eligibility criteria, salary, and direct official apply links.">
    
    <!-- SEO Master Canonical & Social Tags -->
    <link rel="canonical" href="https://rozgarone.online/private-posts/{slug}">
    <meta name="keywords" content="{title}, {company} recruitment 2026, private jobs, work from home, fresher hiring, rozgarone">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    
    <!-- Open Graph / WhatsApp Preview -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title} &mdash; RozgarOne">
    <meta property="og:description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    <meta property="og:url" content="https://rozgarone.online/private-posts/{slug}">
    <meta property="og:image" content="https://rozgarone.online/assets/{logo_file}">
    <meta property="og:site_name" content="RozgarOne">
    <meta property="og:locale" content="en_IN">
    
    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{title}: Full notification, vacancies, dates, eligibility criteria, and direct official PDF links.">
    <meta name="twitter:image" content="https://rozgarone.online/assets/{logo_file}">

    <!-- Schema.org JobPosting & Breadcrumbs -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "JobPosting",
          "@id": "https://rozgarone.online/private-posts/{slug}#job",
          "title": "{title}",
          "description": "{title} - Official Verified Recruitment Notification. Check eligibility, vacancies, and apply online.",
          "image": "https://rozgarone.online/assets/{logo_file}",
          "datePosted": "2026-11-01",
          "validThrough": "2026-12-31",
          "employmentType": "FULL_TIME",
          "hiringOrganization": {{
            "@type": "Organization",
            "name": "{company}",
            "sameAs": "{official_website}"
          }},
          "jobLocation": {{
            "@type": "Place",
            "address": {{
              "@type": "PostalAddress",
              "addressCountry": "IN"
            }}
          }}
        }},
        {{
          "@type": "BreadcrumbList",
          "@id": "https://rozgarone.online/private-posts/{slug}#breadcrumb",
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
              "name": "LATEST_PRIVATE_JOBS",
              "item": "https://rozgarone.online/private-jobs.html"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{title}",
              "item": "https://rozgarone.online/private-posts/{slug}"
            }}
          ]
        }}
      ]
    }}
    </script>

    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            darkMode: 'class'
        }};
    </script>
    <link rel="stylesheet" href="../assets/dark-mode.css?v=20261112_DARK">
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
    <script defer src="../assets/theme.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>body {{ font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }}</style>
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1086281363527230" crossorigin="anonymous"></script>
    <meta name="google-adsense-account" content="ca-pub-1086281363527230">
</head>
<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">

    <!-- Top Navigation Header -->
    <header class="border-b border-neutral-200 bg-white sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <a href="../index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-8 h-8 rounded-xl shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <span class="text-base sm:text-lg font-black tracking-tight text-slate-900 leading-none">Rozgar<span class="text-blue-600">One</span></span>
                </a>
                <nav class="hidden md:flex items-center gap-2 text-xs font-semibold">
                    <a href="../index.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Jobs</a>
                    <a href="../news.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                    <a href="../trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Trending</a>
                    <a href="../closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Closing Soon</a>
                    <a href="../private-jobs.html" class="text-blue-600 font-bold px-3 py-1.5 rounded-lg bg-blue-50 transition-colors">Private Jobs</a>
                </nav>
            </div>
            
            <div class="flex items-center gap-3">
                <button id="themeToggleBtn" onclick="toggleTheme()" data-theme-toggle class="w-8 h-8 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-white dark:bg-slate-800 hover:bg-neutral-100 dark:hover:bg-slate-700 flex items-center justify-center transition-colors shrink-0 shadow-2xs cursor-pointer" aria-label="Toggle Dark Mode" title="Toggle Dark/Light Mode">
                    <svg class="theme-icon-sun w-4 h-4 hidden text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" /></svg>
                    <svg class="theme-icon-moon w-4 h-4 inline-block text-slate-700 dark:text-neutral-300" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" /></svg>
                </button>
                <a href="../private-jobs.html" class="text-xs font-bold text-neutral-700 bg-neutral-100 hover:bg-neutral-200 px-3.5 py-2 rounded-xl transition-colors flex items-center gap-1.5">
                    &larr; Back to Private Jobs
                </a>
                <button onclick="window.print()" class="text-xs font-semibold text-neutral-600 hover:text-neutral-900 px-3 py-2 rounded-xl border border-neutral-200 bg-white hover:bg-neutral-50 transition-colors">
                    Print
                </button>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="flex-1 max-w-7xl mx-auto px-4 sm:px-6 py-6 w-full">
        
        <!-- Breadcrumb Navigation -->
        <nav class="flex items-center gap-2 text-xs text-neutral-400 mb-5 font-medium">
            <a href="../index.html" class="hover:text-neutral-900 transition-colors">Home</a>
            <span>/</span>
            <a href="../private-jobs.html" class="text-blue-600 font-bold hover:underline">LATEST_PRIVATE_JOBS</a>
            <span>/</span>
            <span class="text-neutral-600 truncate max-w-md">{title}</span>
        </nav>

{expiry_banner_html}

        <div class="p-3.5 bg-slate-50 border border-slate-200 rounded-2xl text-xs text-slate-600 leading-relaxed mb-6 flex items-start gap-2.5">
            <span class="text-sm shrink-0">🛡️</span>
            <div>
                <strong class="font-bold text-slate-800">Official Candidate Advisory:</strong>
                Candidates must verify all eligibility conditions, age criteria, and instructions from the official recruitment notification PDF before submitting applications. RozgarOne guarantees 100% free direct official apply links with zero fee.
            </div>
        </div>

        <!-- Post Hero Banner Card -->
        <div class="bg-white border border-neutral-200 rounded-3xl p-6 sm:p-8 mb-6 shadow-xs">
            <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-6 pb-6 border-b border-neutral-100">
                <div class="flex items-start gap-4">
                    <img src="../assets/{logo_file}" alt="{company}" class="w-14 h-14 object-contain rounded-2xl p-1 bg-neutral-50 border border-neutral-200 shrink-0 shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <div>
                        <div class="flex flex-wrap items-center gap-2 mb-2">
                            <span class="text-[11px] font-black uppercase tracking-wider px-2.5 py-0.5 rounded-lg bg-neutral-900 text-white">LATEST_PRIVATE_JOBS</span>
                            {status_badge_html}
                            <span class="text-xs text-neutral-400 font-medium ml-2">Verified MNC</span>
                        </div>
                        <h1 class="text-xl sm:text-2xl font-black text-neutral-900 tracking-tight leading-snug">
                            {title}
                        </h1>
                        <p class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1 flex items-center gap-2 flex-wrap">
                            <span>{company}</span>
                            <span class="text-neutral-300">&bull;</span>
                            <span class="text-neutral-900 font-bold bg-neutral-100 px-2.5 py-0.5 rounded-md">Total Posts: {vacancies}</span>
                            <span class="text-neutral-300">&bull;</span>
                            <span class="text-emerald-700 font-bold bg-emerald-50 border border-emerald-200 px-2.5 py-0.5 rounded-md">Salary: {salary_range}</span>
                        </p>
                    </div>
                </div>
            </div>

            <!-- Big Direct Action Buttons Bar -->
            <div class="flex flex-wrap items-center gap-3 pt-6">
                <!-- Rose Download PDF -->
                <a href="../assets/docs/{pdf_file}" download="{pdf_file}" 
                   class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-rose-600 hover:bg-rose-700 shadow-sm transition-all hover:scale-[1.02]">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                    Download Notification PDF
                </a>

                <!-- Indigo View PDF (No Download) -->
                <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-indigo-600 hover:bg-indigo-700 shadow-sm transition-all hover:scale-[1.02]">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                    👁 View PDF (No Download)
                </a>
                
{apply_button_html}
                
                <!-- White Official Website -->
                <a href="{official_website}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-semibold text-xs sm:text-sm text-neutral-700 bg-white hover:bg-neutral-50 border border-neutral-200 transition-colors">
                    <svg class="w-4 h-4 text-neutral-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"/></svg>
                    Official Website
                </a>
                
                <!-- Purple AI Analysis -->
                <a href="../ai-analyzer.html?post={slug}" 
                   class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-purple-600 hover:bg-purple-700 shadow-sm transition-all">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
                    ⚡ Share to AI Analysis
                </a>
                
                <!-- WhatsApp Share -->
                <a href="https://api.whatsapp.com/send?text={encoded_whatsapp}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-emerald-500 hover:bg-emerald-600 shadow-sm transition-all">
                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                    Share on WhatsApp
                </a>
                
                <!-- Telegram Share -->
                <a href="https://t.me/share/url?url=https://rozgarone.online/private-posts/{slug}&text={encoded_telegram}" target="_blank" rel="noopener noreferrer" 
                   class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-xs sm:text-sm text-white bg-sky-500 hover:bg-sky-600 shadow-sm transition-all">
                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12 0C5.373 0 0 5.373 0 12s5.373 12 12 12 12-5.373 12-12S18.627 0 12 0zm5.894 8.221l-1.97 9.28c-.145.658-.537.818-1.084.508l-3-2.21-1.446 1.394c-.14.18-.357.295-.6.295-.002 0-.003 0-.005 0l.213-3.054 5.56-5.022c.24-.213-.054-.334-.373-.121l-6.869 4.326-2.96-.924c-.643-.204-.657-.643.136-.953l11.57-4.458c.538-.196 1.006.128.832.943z"/></svg>
                    Share on Telegram
                </a>

                <!-- Copy Link Button -->
                <button onclick="navigator.clipboard.writeText(window.location.href); alert('Page Link copied to clipboard!');" 
                        class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl font-semibold text-xs sm:text-sm text-neutral-700 bg-white hover:bg-neutral-50 border border-neutral-200 transition-colors">
                    📋 Copy Page Link
                </button>
            </div>
        </div>

        <!-- WhatsApp Direct Sharing Banner -->
        <div class="p-4 bg-gradient-to-r from-emerald-50 via-teal-50 to-emerald-50 border border-emerald-200 rounded-2xl flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 mb-6 shadow-xs">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-emerald-500 text-white flex items-center justify-center shrink-0">
                    <svg class="w-6 h-6 fill-current" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                </div>
                <div>
                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900">Share this Vacancy on WhatsApp</h3>
                    <p class="text-[11px] text-neutral-500">Send directly to friends &amp; WhatsApp study groups</p>
                </div>
            </div>
            <div class="flex items-center gap-2 w-full sm:w-auto">
                <a href="https://api.whatsapp.com/send?text={encoded_whatsapp}" target="_blank" rel="noopener noreferrer" 
                   class="w-full sm:w-auto text-center px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs rounded-xl shadow-xs transition-colors flex items-center justify-center gap-1.5">
                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                    <span>Share on WhatsApp</span>
                </a>
                <button onclick="navigator.clipboard.writeText(window.location.href); alert('Link copied to clipboard!');" 
                        class="px-3 py-2 bg-white hover:bg-neutral-50 text-neutral-700 font-semibold text-xs rounded-xl border border-neutral-200 transition-colors shrink-0">
                    📋 Copy Link
                </button>
            </div>
        </div>

        <!-- Brief Overview -->
        <div class="p-4 bg-blue-50/60 border border-blue-200 rounded-2xl text-xs sm:text-sm text-neutral-700 leading-relaxed mb-6">
            <strong class="font-bold text-neutral-900">Brief Overview:</strong> 
            {company} has announced an official recruitment drive for the position of <strong>{short_title}</strong>. 
            This hiring drive is for <strong>{vacancies}</strong>. The application form window is currently active starting from {start_date}, and candidates can apply until {last_date}. Candidates must check the complete eligibility details, salary structure, job role duties, and official PDF handout provided below.
        </div>

        <!-- Three-Column Quick Specs Grid -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 mb-8">
            <!-- Important Dates -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Important Dates</h3>
                </div>
                <div class="space-y-1">
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Online Apply Start Date</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{start_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Online Apply Last Date</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{last_date}</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Last Date For Fee Payment</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">Not Applicable (₹0 Free)</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Assessment / Interview Date</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">Rolling / Scheduled post apply</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Joining / Onboarding</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">Immediate / Batch-wise</span>
                    </div>
                    <div class="flex items-center justify-between py-2">
                        <span class="text-neutral-500 text-xs font-medium">Application Status</span>
                        {status_quick_spec}
                    </div>
                </div>
            </div>

            <!-- Application Fees -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Application Fees</h3>
                </div>
                <div class="space-y-1">
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">General, OBC, EWS</span>
                        <span class="text-emerald-700 text-xs font-bold text-right">Rs. 00/- (Free)</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">SC, ST, PH, Women</span>
                        <span class="text-emerald-700 text-xs font-bold text-right">Rs. 00/- (Free)</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Ex-Servicemen &amp; All Others</span>
                        <span class="text-emerald-700 text-xs font-bold text-right">Rs. 00/- (Free)</span>
                    </div>
                    <div class="mt-3.5 pt-3 border-t border-neutral-200">
                        <div class="p-2.5 rounded-xl bg-blue-50/70 border border-blue-200/80 flex items-start gap-2.5">
                            <span class="text-base leading-none shrink-0 mt-0.5">💳</span>
                            <div class="text-xs leading-relaxed text-blue-950 font-medium">
                                <strong class="font-bold text-blue-900">Payment Mode:</strong> 100% Free Application &mdash; No registration fee, examination charge, training fee or security deposit required at any stage.
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Age Limits -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                <div class="flex items-center gap-2 pb-3 mb-3 border-b border-neutral-100">
                    <div class="w-7 h-7 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center font-bold text-xs">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900">Age Limits</h3>
                </div>
                <div class="space-y-1">
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Minimum Age</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{min_age} Years</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Maximum Age</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{max_age} Years</span>
                    </div>
                    <div class="flex items-center justify-between py-2 border-b border-neutral-100">
                        <span class="text-neutral-500 text-xs font-medium">Age Cutoff Date</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">As on date of application</span>
                    </div>
                    <div class="flex items-center justify-between py-2">
                        <span class="text-neutral-500 text-xs font-medium">Age Rule</span>
                        <span class="text-neutral-900 text-xs font-bold text-right">{age_rules}</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Vacancy Breakdown Section -->
        <section class="mb-8">
            <div class="flex items-center justify-between mb-3.5">
                <h2 class="text-sm font-black uppercase tracking-wide text-neutral-900 flex items-center gap-2">
                    <span class="w-2 h-4 rounded bg-blue-600"></span>
                    Vacancy Breakdown &amp; Educational Qualification
                </h2>
                <span class="text-xs font-bold text-neutral-600 bg-neutral-100 px-3 py-1 rounded-lg">{vacancies}</span>
            </div>
            
            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-neutral-50 border-b border-neutral-200 text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Post Name</th>
                            <th class="py-3 px-4">Total Vacancies</th>
                            <th class="py-3 px-4">Eligibility &amp; Qualification</th>
                            <th class="py-3 px-4">Salary Package / CTC</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr class="border-b border-neutral-100 hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900 align-top">
                                {short_title}
                                <span class="block text-[10px] font-normal text-neutral-500 mt-0.5">{job_type} &bull; {location}</span>
                            </td>
                            <td class="py-3 px-4 text-xs font-bold text-blue-700 whitespace-nowrap align-top">{vacancies}</td>
                            <td class="py-3 px-4 text-xs text-neutral-600 leading-relaxed align-top">{qualification}</td>
                            <td class="py-3 px-4 text-xs font-bold text-emerald-700 whitespace-nowrap align-top">
                                {salary_range}
                                <span class="block text-[10px] font-medium text-neutral-500 mt-0.5">In-Hand: {in_hand}</span>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- Role & Work Profile Section -->
        <section class="mb-8">
            <div class="flex items-center justify-between mb-3.5">
                <h2 class="text-sm font-black uppercase tracking-wide text-neutral-900 flex items-center gap-2">
                    <span class="w-2 h-4 rounded bg-blue-600"></span>
                    Role &amp; Work Profile (Daily Responsibilities)
                </h2>
                <span class="text-xs font-bold text-emerald-700 bg-emerald-50 border border-emerald-200 px-3 py-1 rounded-lg">Verified Role Duties</span>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                <!-- Daily Work Duties Card -->
                <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                    <h3 class="text-xs font-bold uppercase tracking-wider text-blue-900 mb-3 flex items-center gap-2 pb-2 border-b border-neutral-100">
                        <span class="w-2 h-2 rounded-full bg-blue-600"></span>
                        Key Job Responsibilities
                    </h3>
                    <ul class="space-y-2.5">
                        {kaam_html}
                    </ul>
                </div>

                <!-- Selection & Apply Instructions -->
                <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs">
                    <h3 class="text-xs font-bold uppercase tracking-wider text-emerald-900 mb-3 flex items-center gap-2 pb-2 border-b border-neutral-100">
                        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                        Selection Process &amp; Stages
                    </h3>
                    <div class="space-y-2.5">
                        {selection_html}
                    </div>
                </div>
            </div>

            <!-- How to Apply Steps -->
            <div class="p-5 rounded-2xl border border-neutral-200 bg-white shadow-xs mb-4">
                <h3 class="text-xs font-bold uppercase tracking-wider text-neutral-900 mb-3 flex items-center gap-2 pb-2 border-b border-neutral-100">
                    <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
                    How to Fill &amp; Submit Online Application
                </h3>
                <ol class="space-y-2">
                    {apply_steps_html}
                </ol>
            </div>
        </section>

        <!-- Important Links Section -->
        <section id="important-links" class="mb-8">
            <div class="flex items-center justify-between mb-3.5">
                <h2 class="text-sm font-black uppercase tracking-wide text-neutral-900 flex items-center gap-2">
                    <span class="w-2 h-4 rounded bg-blue-600"></span>
                    Important Direct Official Links
                </h2>
                <span class="text-xs font-bold text-neutral-600 bg-neutral-100 px-3 py-1 rounded-lg">Direct Official Servers</span>
            </div>

            <div class="overflow-x-auto border border-neutral-200 rounded-2xl bg-white shadow-xs mb-6">
                <table class="w-full text-left border-collapse">
                    <tbody class="divide-y divide-neutral-100">
{table_apply_row}

                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">Download Official Notification PDF</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-rose-50 text-rose-700 font-bold border border-rose-200">PDF Document</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="../assets/docs/{pdf_file}" download="{pdf_file}" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-rose-50 text-rose-700 hover:bg-rose-100 border border-rose-200 transition-colors">
                                    <span>Download PDF</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                                </a>
                            </td>
                        </tr>

                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">View PDF In-Browser (No Download)</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-indigo-50 text-indigo-700 font-bold border border-indigo-200">Online Viewer</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-indigo-50 text-indigo-700 hover:bg-indigo-100 border border-indigo-200 transition-colors">
                                    <span>👁 View PDF</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                                </a>
                            </td>
                        </tr>

                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">{company} Official Careers Website</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-blue-50 text-blue-700 font-bold border border-blue-200">Corporate Portal</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="{official_website}" target="_blank" rel="noopener noreferrer" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-blue-50 text-blue-700 hover:bg-blue-100 border border-blue-200 transition-colors">
                                    <span>Visit Site</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                            </td>
                        </tr>

                        <tr class="hover:bg-neutral-50/60 transition-colors">
                            <td class="py-3 px-4 text-xs font-bold text-neutral-900">Browse All Private &amp; MNC Jobs</td>
                            <td class="py-3 px-4 text-xs"><span class="text-[10px] font-mono px-2 py-0.5 rounded bg-purple-50 text-purple-700 font-bold border border-purple-200">RozgarOne Hub</span></td>
                            <td class="py-3 px-4 text-xs text-right">
                                <a href="../private-jobs.html" 
                                   class="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1.5 rounded-lg bg-purple-50 text-purple-700 hover:bg-purple-100 border border-purple-200 transition-colors">
                                    <span>Browse All Jobs</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                                </a>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Live In-Browser PDF Reader (Embedded iframe) -->
            <div class="mt-6 border border-neutral-200 rounded-2xl overflow-hidden bg-white shadow-xs">
                <div class="p-3.5 bg-neutral-50 border-b border-neutral-200 flex items-center justify-between">
                    <span class="text-xs font-bold text-neutral-800 flex items-center gap-2">
                        <span>📄</span>
                        <span>Live Notification Handout (Read Online Without Downloading)</span>
                    </span>
                    <a href="../assets/docs/{pdf_file}" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-blue-600 hover:underline">
                        Open in New Window &rarr;
                    </a>
                </div>
                <div class="p-2 bg-neutral-100">
                    <iframe src="../assets/docs/{pdf_file}#toolbar=0" class="w-full h-[550px] sm:h-[650px] rounded-xl border border-neutral-200 bg-white" title="{title} PDF Viewer"></iframe>
                </div>
            </div>
        </section>

        <!-- Candidate Utility Tools & Form Fillers Section -->
        <section class="mt-8 bg-white border border-neutral-200/90 rounded-3xl p-5 sm:p-7 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 mb-5 border-b border-neutral-100">
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-5 rounded bg-emerald-600 inline-block"></span>
                    <div>
                        <h3 class="text-base sm:text-lg font-black text-neutral-900 tracking-tight">Free Candidate Utility Tools &amp; Form Fillers</h3>
                        <p class="text-xs text-neutral-500 font-medium">100% Free candidate utilities for hassle-free online form application</p>
                    </div>
                </div>
                <a href="../tools.html" class="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 px-3.5 py-1.5 rounded-xl border border-emerald-200 transition-colors shrink-0">
                    <span>Explore All 16 Tools</span>
                    <span>&rarr;</span>
                </a>
            </div>

            <!-- Quick Candidate Tools Grid -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-6">
                <a href="../tools.html?tool=photo-resizer" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-blue-50/60 border border-neutral-200/80 hover:border-blue-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center text-sm font-bold mb-2">📸</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-700">Photo Resizer</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">20KB – 50KB (3.5 × 4.5 cm)</p>
                    </div>
                    <span class="text-[10px] font-bold text-blue-600 mt-2 flex items-center gap-0.5">Resize Photo &rarr;</span>
                </a>

                <a href="../tools.html?tool=signature-resizer" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-indigo-50/60 border border-neutral-200/80 hover:border-indigo-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 flex items-center justify-center text-sm font-bold mb-2">✍️</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-indigo-700">Signature Resizer</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">10KB – 20KB Upload Ready</p>
                    </div>
                    <span class="text-[10px] font-bold text-indigo-600 mt-2 flex items-center gap-0.5">Resize Sign &rarr;</span>
                </a>

                <a href="../tools.html?tool=age-calculator" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-amber-50/60 border border-neutral-200/80 hover:border-amber-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center text-sm font-bold mb-2">🎂</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-amber-700">Age Calculator</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">Exact age as on cutoff date</p>
                    </div>
                    <span class="text-[10px] font-bold text-amber-700 mt-2 flex items-center gap-0.5">Check Eligibility &rarr;</span>
                </a>

                <a href="../tools.html?tool=typing-test" class="p-3.5 rounded-2xl bg-neutral-50 hover:bg-emerald-50/60 border border-neutral-200/80 hover:border-emerald-200 transition-all group flex flex-col justify-between">
                    <div>
                        <div class="w-8 h-8 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-sm font-bold mb-2">⌨️</div>
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-emerald-700">Typing Test</h4>
                        <p class="text-[10px] text-neutral-500 mt-0.5">English &amp; Hindi WPM test</p>
                    </div>
                    <span class="text-[10px] font-bold text-emerald-700 mt-2 flex items-center gap-0.5">Start Test &rarr;</span>
                </a>
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="border-t border-neutral-200 bg-white py-12 text-xs text-neutral-500 mt-12">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="flex flex-col md:flex-row items-center justify-between gap-6 pb-8 border-b border-neutral-100">
                <div class="flex items-center gap-2">
                    <img src="../assets/favicon-48x48.png" alt="RozgarOne" class="w-6 h-6 rounded-lg shadow-xs" onerror="this.src='../assets/logo-default.svg'">
                    <span class="text-sm font-black text-neutral-900">Rozgar<span class="text-blue-600">One</span></span>
                </div>
                <div class="flex flex-wrap items-center justify-center gap-6 text-xs font-semibold text-neutral-600">
                    <a href="../index.html" class="hover:text-neutral-900">Govt Jobs</a>
                    <a href="../private-jobs.html" class="hover:text-neutral-900">Private Jobs</a>
                    <a href="../news.html" class="hover:text-neutral-900">Newspaper</a>
                    <a href="../trending.html" class="hover:text-neutral-900">Trending</a>
                    <a href="../tools.html" class="hover:text-neutral-900">Tools</a>
                    <a href="../privacy.html" class="hover:text-neutral-900">Privacy Policy</a>
                    <a href="../terms.html" class="hover:text-neutral-900">Terms of Service</a>
                    <a href="../contact.html" class="hover:text-neutral-900">Contact Us</a>
                </div>
            </div>
            <div class="pt-8 text-center text-neutral-400 space-y-2">
                <p>&copy; 2026 RozgarOne. All rights reserved. India's Fastest Government &amp; Verified Private Job Portal.</p>
                <p class="text-[11px]">RozgarOne is not affiliated with any private firm or government agency. All brand logos and trademarks are property of their respective owners.</p>
            </div>
        </div>
    </footer>

</body>
</html>"""

if __name__ == '__main__':
    ensure_square_logos()
    print("Saved all square corporate SVG logos!")
    
    scripts_dir = os.path.join(BASE_DIR, "scripts")
    if scripts_dir not in sys.path:
        sys.path.append(scripts_dir)
        
    from generate_all_reliance_jobs import all_reliance_jobs
    from generate_all_amazon_jobs import all_amazon_jobs
    from generate_all_gig_jobs import gig_jobs

    all_jobs = all_reliance_jobs + all_amazon_jobs + gig_jobs
    print(f"Total jobs to rebuild with Gov Identical UI: {len(all_jobs)}")

    private_posts_dir = os.path.join(BASE_DIR, "frontend", "private-posts")
    posts_dir = os.path.join(BASE_DIR, "frontend", "posts")
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)

    count = 0
    for job in all_jobs:
        slug = job["slug"]
        html_page = render_gov_identical_page(job)

        # Write to frontend/private-posts/
        path1 = os.path.join(private_posts_dir, slug)
        with open(path1, "w", encoding="utf-8") as f:
            f.write(html_page)

        # Write mirror to frontend/posts/
        path2 = os.path.join(posts_dir, slug)
        with open(path2, "w", encoding="utf-8") as f:
            f.write(html_page)

        count += 1

    print(f"Successfully rebuilt all {count} post pages in private-posts/ and posts/ with Government-Identical UI!")
