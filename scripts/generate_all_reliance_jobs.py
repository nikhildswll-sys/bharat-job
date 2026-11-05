import os

def create_corporate_post_page(job):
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
    application_fee = job["application_fee"]
    start_date = job["start_date"]
    last_date = job["last_date"]
    kya_kaam_hoga = job["kya_kaam_hoga"]
    selection_process = job["selection_process"]
    how_to_apply = job["how_to_apply"]
    official_apply_url = job["official_apply_url"]
    official_website = job["official_website"]
    logo_file = job.get("logo_file", "logo-jio.svg")
    pdf_file = job["slug"].replace(".html", ".pdf")

    kaam_html = "".join([f'<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed"><span class="text-emerald-600 font-bold text-base">&bull;</span><span>{k}</span></li>' for k in kya_kaam_hoga])
    
    selection_html = "".join([f'<div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-700/80"><span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-xs shrink-0">{i+1}</span><span class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-200">{step}</span></div>' for i, step in enumerate(selection_process)])
    
    apply_steps_html = "".join([f'<li class="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700 dark:text-slate-300 leading-relaxed"><span class="w-5 h-5 rounded-md bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">{i+1}</span><span>{step}</span></li>' for i, step in enumerate(how_to_apply)])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — RozgarOne Verified Corporate Desk</title>
    <meta name="description" content="{title}: Full notification, vacancies, age limit, application fee (₹0), salary breakdown, daily job responsibilities (Kya Kaam Hoga), and direct official career apply links.">
    
    <!-- SEO Master Canonical & Social Tags -->
    <link rel="canonical" href="https://rozgarone.online/private-posts/{slug}">
    <meta name="keywords" content="{title}, reliance careers 2026, jio jobs, private jobs, work from home, fresher hiring, rozgarone">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    
    <!-- Open Graph -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title} — RozgarOne">
    <meta property="og:description" content="{title}: Complete recruitment details, ₹0 fee, official apply portal.">
    <meta property="og:url" content="https://rozgarone.online/private-posts/{slug}">
    <meta property="og:site_name" content="RozgarOne">
    
    <!-- Theme & Icons -->
    <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32x32.png">
    <meta name="theme-color" content="#059669">
    <link href="https://rozgarone.online/manifest.json" rel="manifest">
    <script defer src="../assets/theme.js"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="stylesheet" href="../assets/tailwind.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800;900&display=swap" rel="stylesheet">
    
    <style>
        body {{ font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif; }}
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
                        <span>🏛️ Govt Jobs</span>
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
            <span class="text-xl shrink-0">🛡️</span>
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
                        <span>&check;</span> No Application Fee (₹0)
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
                        📅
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
                        💳
                    </div>
                    <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 dark:text-white">Application Fee Details</h3>
                </div>
                <div class="space-y-2.5 text-xs">
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">General / OBC / EWS Candidates</span>
                        <span class="text-emerald-600 font-extrabold">{application_fee}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">SC / ST / PwD Candidates</span>
                        <span class="text-emerald-600 font-extrabold">{application_fee}</span>
                    </div>
                    <div class="flex items-center justify-between py-1.5 border-b border-slate-100 dark:border-slate-800">
                        <span class="text-slate-500 dark:text-slate-400">All Female Candidates</span>
                        <span class="text-emerald-600 font-extrabold">{application_fee}</span>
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
                    👤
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
                <strong>Educational Qualification:</strong> {qualification}. Both freshers (2025/2026 Batch) and experienced candidates can apply online.
            </div>
        </div>

        <!-- ======================================================== -->
        <!-- CORE SECTION: KYA KAAM HOGA (DETAILED JOB RESPONSIBILITIES) -->
        <!-- ======================================================== -->
        <section class="p-5 sm:p-7 rounded-2xl sm:rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="flex items-center gap-2.5">
                    <span class="text-xl">💼</span>
                    <div>
                        <h2 class="text-base sm:text-lg font-black text-slate-900 dark:text-white tracking-tight">
                            Job Profile &amp; Daily Responsibilities (Kya Kaam Hoga)
                        </h2>
                        <p class="text-[11px] text-slate-500 dark:text-slate-400">Complete day-to-day work profile for this role at {company}</p>
                    </div>
                </div>
                <span class="hidden sm:inline-block px-2.5 py-1 rounded-full bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 text-xs font-bold">
                    Role Clarity
                </span>
            </div>

            <ul class="space-y-3 pt-2">
                {kaam_html}
            </ul>

            <div class="mt-4 p-4 rounded-2xl bg-indigo-50/80 dark:bg-indigo-950/40 border border-indigo-200/80 dark:border-indigo-800/60 text-xs text-indigo-900 dark:text-indigo-200 leading-relaxed">
                <span class="font-extrabold block text-indigo-800 dark:text-indigo-300 mb-1">Company Benefits &amp; Perks:</span>
                Apart from basic monthly salary, employees receive <strong>Provident Fund (PF)</strong>, <strong>ESIC / Health Insurance</strong>, Annual Performance Bonus, Laptop/Equipment setup for remote workers, and Employee Mobile/Broadband discounts.
            </div>
        </section>

        <!-- Selection Process (How You Will Be Selected) -->
        <section class="p-5 sm:p-6 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs space-y-4">
            <div class="flex items-center gap-2 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-7 h-7 rounded-lg bg-teal-50 dark:bg-teal-950 text-teal-600 flex items-center justify-center font-bold text-xs">
                    🎯
                </div>
                <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-slate-900 dark:text-white">Selection Process (Step-by-Step)</h3>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {selection_html}
            </div>
        </section>

        <!-- How to Apply (Step by Step Instructions) -->
        <section class="p-5 sm:p-6 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-xs space-y-4">
            <div class="flex items-center gap-2 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="w-7 h-7 rounded-lg bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center font-bold text-xs">
                    📝
                </div>
                <h3 class="text-xs sm:text-sm font-bold uppercase tracking-wider text-slate-900 dark:text-white">How to Apply Online for {company}</h3>
            </div>

            <ol class="space-y-3">
                {apply_steps_html}
            </ol>
        </section>

        <!-- ======================================================== -->
        <!-- IMPORTANT DIRECT OFFICIAL LINKS TABLE                    -->
        <!-- ======================================================== -->
        <section id="important-links" class="p-5 sm:p-6 rounded-2xl sm:rounded-3xl border border-emerald-300 dark:border-emerald-800 bg-white dark:bg-slate-900 shadow-md space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="flex items-center gap-2">
                    <span class="text-xl">🔗</span>
                    <h2 class="text-sm sm:text-base font-black text-slate-900 dark:text-white">Direct Official Links &amp; Application Portal</h2>
                </div>
                <span class="text-[10px] font-bold text-emerald-600 bg-emerald-50 dark:bg-emerald-950 px-2 py-0.5 rounded-full">100% Verified Safe</span>
            </div>

            <div class="overflow-x-auto border border-slate-200 dark:border-slate-800 rounded-2xl">
                <table class="w-full text-left border-collapse text-xs">
                    <thead class="bg-slate-50 dark:bg-slate-800/80 border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4">Link Description</th>
                            <th class="py-3 px-4">Type</th>
                            <th class="py-3 px-4 text-right">Action</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Apply Online (Official Career Portal)
                            </td>
                            <td class="py-3 px-4 text-emerald-600 font-semibold">Online Portal</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl inline-flex items-center gap-1 shadow-xs transition-colors">
                                    <span>Apply Now</span>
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
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Join RozgarOne Telegram Alerts
                            </td>
                            <td class="py-3 px-4 text-sky-600 font-semibold">Job Alerts</td>
                            <td class="py-3 px-4 text-right">
                                <a href="https://t.me/rozgaroneofficial" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-sky-50 dark:bg-sky-950 text-sky-700 dark:text-sky-300 hover:bg-sky-100 font-bold rounded-xl inline-flex items-center gap-1 transition-colors">
                                    <span>Join Telegram</span>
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
</html>
"""
    return html

# 10 ALL-INCLUSIVE RELIANCE OPENINGS (SMALL TO BIG)
all_reliance_jobs = [
    {
        "slug": "reliance-jio-customer-associate-2026.html",
        "title": "Reliance Jio Customer Support Associate (Remote / Work From Home) 2026",
        "short_title": "Reliance Jio Customer Support Associate",
        "company": "Reliance Jio Infocomm Ltd",
        "vacancies": "1,850+ Openings",
        "salary_range": "₹2.40 LPA &ndash; ₹3.80 LPA",
        "in_hand": "₹18,500 &ndash; ₹26,000 / Month",
        "job_type": "Work From Home &bull; Remote",
        "location": "PAN India (Remote / Home-Based)",
        "qualification": "12th Pass / Any Graduate (Freshers Eligible)",
        "min_age": "18",
        "max_age": "30",
        "age_rules": "Candidates born between 01 Jan 1996 and 01 Jan 2008 are eligible.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Rolling Hiring (Immediate Joiners Preferred)",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Customer Inbound Support: Receiving customer queries via inbound calls, live chat, and MyJio App ticketing system.",
            "5G & Fiber Broadband Troubleshooting: Helping users resolve Wi-Fi connection errors, router resets, APN settings, and speed issues.",
            "Billing & Plan Recharges: Assisting customers with prepaid/postpaid plan upgrades, international roaming packs, and JioCinema/JioFiber OTT subscriptions.",
            "SIM & eSIM Activation: Guiding users through digital KYC, new SIM delivery tracking, and MNP (Mobile Number Portability) status.",
            "Feedback & CRM Logging: Recording customer interactions and issue resolutions in the Jio CRM software."
        ],
        "selection_process": [
            "Online Application on official Jio Careers portal",
            "Virtual English Comprehension & Basic Aptitude Test",
            "Telephonic / Video Interview with HR Manager",
            "Background Verification & Official Offer Letter"
        ],
        "how_to_apply": [
            "Click on the 'Apply Now' button in the Direct Official Links table below.",
            "You will be redirected to the official Reliance Jio Careers website (careers.jio.com).",
            "Select 'Customer Services' or search for 'Associate'.",
            "Register with your Name, Mobile Number, and Email ID.",
            "Upload your updated Resume and submit application."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "reliance-jio-graduate-trainee-2026.html",
        "title": "Reliance Jio Graduate Engineer Trainee (GET) & Network Operations 2026",
        "short_title": "Reliance Jio Graduate Engineer Trainee",
        "company": "Reliance Jio Infocomm Ltd",
        "vacancies": "1,200+ Openings",
        "salary_range": "₹3.50 LPA &ndash; ₹5.00 LPA",
        "in_hand": "₹27,000 &ndash; ₹38,000 / Month",
        "job_type": "Full-Time &bull; Engineering Track",
        "location": "Major Cities & State Telecom Circles",
        "qualification": "B.E. / B.Tech / MCA / Diploma in CS, IT, ECE, Electrical",
        "min_age": "18",
        "max_age": "28",
        "age_rules": "Open to 2024, 2025, and 2026 passing out batch candidates.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Batch-wise Selection (Open Now)",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "5G / 4G Network Monitoring: Operating in the State Network Operations Center (NOC) to monitor cell tower signals, fiber uptime, and traffic loads.",
            "AirFiber & Broadband Deployment: Supporting RF planning, fiber backbone mapping, and local point-of-presence (PoP) link health.",
            "Issue Diagnosis & Fault Clearing: Identifying optical link cuts, hardware power alarms, and coordinating with field teams for swift restoration.",
            "Automation & Diagnostics: Writing and running automated testing scripts for network speed tests, latency reduction, and routing quality.",
            "Vendor & Telecom Coordination: Working alongside equipment partners (Ericsson, Nokia, Samsung) for firmware updates and cell expansions."
        ],
        "selection_process": [
            "Online Profile Registration on careers.jio.com",
            "Online Technical & Logical Reasoning Assessment",
            "Technical Domain Interview (Networking / Telecom fundamentals)",
            "HR Discussion & Medical/Document Verification"
        ],
        "how_to_apply": [
            "Visit the official Reliance Jio Careers portal via the link below.",
            "Navigate to 'Jobs by Function' -> 'Engineering & Technology'.",
            "Choose 'Graduate Engineer Trainee' or 'Operations Engineer'.",
            "Upload resume and submit application."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "reliance-retail-store-executive-2026.html",
        "title": "Reliance Retail Store Executive & Relationship Officer 2026 (Smart Bazaar & Digital)",
        "short_title": "Reliance Retail Store Executive",
        "company": "Reliance Retail Limited",
        "vacancies": "2,400+ Openings",
        "salary_range": "₹2.20 LPA &ndash; ₹3.40 LPA",
        "in_hand": "₹16,500 &ndash; ₹24,000 / Month + Sales Incentives",
        "job_type": "Full-Time &bull; Retail Operations",
        "location": "All Major Towns & District Retail Stores PAN India",
        "qualification": "10th / 12th Pass / Any Graduate",
        "min_age": "18",
        "max_age": "32",
        "age_rules": "Minimum age 18 years complete. Freshers welcome.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Continuous Walk-in & Online Hiring",
        "logo_file": "logo-reliance.svg",
        "kya_kaam_hoga": [
            "Store Front Assistance: Welcoming shoppers, understanding customer requirements, and guiding them to product sections (Electronics, Groceries, Apparel).",
            "Product Demonstration: Explaining features of smartphones, home appliances, laptops, and consumer offers in Reliance Digital & Smart Bazaar.",
            "Billing POS Operations: Operating computerized billing counters, scanning barcodes, processing UPI/Card payments, and issuing invoices.",
            "Stock & Inventory Merchandising: Arranging merchandise neatly on display shelves, checking expiration dates, and tracking daily store stock levels.",
            "Customer Relationship: Handling product exchanges, warranty registration, and enrolling shoppers in Reliance One loyalty reward points."
        ],
        "selection_process": [
            "Direct Online Application on ril.com/careers or local Store Walk-in",
            "Store Manager / HR Face-to-Face Interview",
            "Basic Verification of 10th/12th/Degree Marksheet and Aadhaar",
            "Immediate Store Induction & Onboarding"
        ],
        "how_to_apply": [
            "Click on the official link below to open Reliance Industries Careers (ril.com/careers).",
            "Select 'Reliance Retail' businesses.",
            "Browse retail associate roles in your preferred district or town.",
            "Fill in basic personal information, contact number, and submit."
        ],
        "official_apply_url": "https://www.ril.com/careers",
        "official_website": "https://www.ril.com/careers"
    },
    {
        "slug": "reliance-jio-fibre-technician-2026.html",
        "title": "Reliance Jio Home Connect Associate / Fiber Broadband Field Technician 2026",
        "short_title": "Reliance Jio Fiber Field Technician",
        "company": "Reliance Jio Infocomm Ltd",
        "vacancies": "1,500+ Openings",
        "salary_range": "₹2.10 LPA &ndash; ₹3.20 LPA",
        "in_hand": "₹16,000 &ndash; ₹23,000 / Month + Travel Allowance + Tool Kit",
        "job_type": "Full-Time &bull; Field Operations",
        "location": "Local City Wards & Town Centers",
        "qualification": "10th / 12th / ITI (Electrician / Wireman) or Diploma",
        "min_age": "18",
        "max_age": "32",
        "age_rules": "Minimum age 18 years complete. Valid two-wheeler driving license preferred.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Immediate Requirement",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Home Broadband Installation: Visiting customer residential & office premises for JioFiber and Jio AirFiber device setup.",
            "Optical Fiber Splicing: Laying drop cables from street distribution distribution boxes (JC boxes) into homes and performing clean fusion splicing.",
            "Router & Set-Top Box Configuration: Connecting Wi-Fi 6 routers, activating Jio 4K Set-Top Boxes, and configuring home landline numbers.",
            "Customer Speed Test & Demonstration: Demonstrating internet speeds on the MyJio app and explaining OTT app access to the customer.",
            "Field Fault Rectification: Attending customer service tickets for broken fiber lines, power issues, or router replacements."
        ],
        "selection_process": [
            "Online Application or Local Jio Center walk-in",
            "Basic Technical Practical Test (Optical fiber handling & tools)",
            "Personal Interview with Area Field Lead",
            "Document Verification, Company Kit Issuance & Training"
        ],
        "how_to_apply": [
            "Click on the 'Apply Online' link below to open Jio Careers.",
            "Select 'Home Delivery & Fiber Technician' vacancies in your state.",
            "Enter your address and nearest landmark for local posting preference.",
            "Submit the application."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "reliance-jio-platforms-software-developer-2026.html",
        "title": "Reliance Jio Platforms Software Developer & Cloud Trainee 2026",
        "short_title": "Reliance Jio Software Developer",
        "company": "Jio Platforms Limited",
        "vacancies": "950+ Openings",
        "salary_range": "₹4.50 LPA &ndash; ₹7.00 LPA",
        "in_hand": "₹34,000 &ndash; ₹52,000 / Month + Annual Tech Bonus",
        "job_type": "Full-Time &bull; IT & Software Track",
        "location": "Navi Mumbai (RCP), Bangalore, Hyderabad, Pune",
        "qualification": "B.E. / B.Tech (CS/IT/ECE) / MCA / M.Sc Computer Science",
        "min_age": "20",
        "max_age": "28",
        "age_rules": "Open to fresh graduates and 0-2 years experienced programmers.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Batch-wise Technical Interviews",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Application Development: Writing scalable backend APIs and microservices in Python, Java, Go, or Node.js for MyJio, JioCinema, and JioCloud.",
            "Cloud Infrastructure: Deploying and orchestrating microservices on Jio Cloud using Docker containers and Kubernetes clusters.",
            "Database & Cache Management: Optimizing queries and indexing across MongoDB, PostgreSQL, Redis, and Kafka distributed streams.",
            "Code Quality & CI/CD: Building automated test suites and deploying code through Git CI/CD pipelines.",
            "AI / ML Integration: Supporting machine learning models for recommendation engines, speech-to-text, and image search on Jio devices."
        ],
        "selection_process": [
            "Online Coding & Technical Aptitude Test (DSA & Problem Solving)",
            "Technical Domain Interview (System Design & Core Language)",
            "Managerial Discussion & Problem Solving Review",
            "HR Interaction & Official Offer Letter"
        ],
        "how_to_apply": [
            "Visit Jio Careers (careers.jio.com) -> 'Information Technology'.",
            "Select 'Graduate Software Developer' or 'Cloud Engineer Trainee'.",
            "Upload GitHub portfolio link, resume, and submit."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "reliance-retail-cashier-billing-specialist-2026.html",
        "title": "Reliance Retail Cashier & POS Billing Specialist 2026 (Trends, Smart, Fresh)",
        "short_title": "Reliance Retail Cashier & Billing",
        "company": "Reliance Retail Limited",
        "vacancies": "1,600+ Openings",
        "salary_range": "₹2.10 LPA &ndash; ₹3.00 LPA",
        "in_hand": "₹15,500 &ndash; ₹22,000 / Month + Cash Handling Allowance",
        "job_type": "Full-Time &bull; Cash Counter Operations",
        "location": "Pan India District Store Outlets",
        "qualification": "12th Pass / Any Graduate (Basic Maths/Computer knowledge)",
        "min_age": "18",
        "max_age": "32",
        "age_rules": "Minimum age 18 years complete as of application date.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Immediate Store Walk-ins & Online Hiring",
        "logo_file": "logo-reliance.svg",
        "kya_kaam_hoga": [
            "Counter Billing: Scanning barcoded items, entering manual item codes, and generating official GST tax invoices for shoppers.",
            "Payment Processing: Handling cash payments, counting currency accurately, and operating POS card swipers / Bharat QR / UPI scanners.",
            "Tally & Cash Balancing: Verifying day-end physical cash with digital register tally reports and handing over balances to the Cash Vault Manager.",
            "Customer Bill Clarification: Assisting shoppers with discount voucher redemptions, gift cards, credit note validation, and refund processing.",
            "Return & Exchange Logging: Logging returned apparel or defective grocery products into the central POS ERP system."
        ],
        "selection_process": [
            "Online Registration on ril.com/careers or walk-in at nearest Reliance store",
            "Basic Numeracy & Computer Billing Speed Test",
            "Store Operations Manager Interview",
            "Aadhaar/PAN Document Verification & Joining"
        ],
        "how_to_apply": [
            "Open Reliance Careers portal (ril.com/careers).",
            "Select 'Reliance Retail' -> 'Store Operations & Billing'.",
            "Choose your city/district and submit your contact details."
        ],
        "official_apply_url": "https://www.ril.com/careers",
        "official_website": "https://www.ril.com/careers"
    },
    {
        "slug": "jiomart-warehouse-logistics-associate-2026.html",
        "title": "JioMart Warehouse & Logistics Operations Associate 2026",
        "short_title": "JioMart Warehouse Associate",
        "company": "Reliance Retail & JioMart Logistics",
        "vacancies": "2,100+ Openings",
        "salary_range": "₹2.00 LPA &ndash; ₹2.90 LPA",
        "in_hand": "₹15,000 &ndash; ₹21,500 / Month + Overtime & Performance Incentives",
        "job_type": "Full-Time &bull; Supply Chain Operations",
        "location": "Central Fulfillment Centers & District Hubs PAN India",
        "qualification": "10th Pass / 12th Pass / ITI Pass",
        "min_age": "18",
        "max_age": "35",
        "age_rules": "Minimum age 18 years complete. Physically active candidates preferred.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Continuous Requirement Across All Hubs",
        "logo_file": "logo-reliance.svg",
        "kya_kaam_hoga": [
            "Inbound Receiving: Unloading incoming manufacturer freight trucks, inspecting product packaging, and counting carton quantities against delivery challans.",
            "Barcoding & Stacking: Tagging inventory with warehouse barcodes and stacking products in designated rack aisles using handheld RF scanners.",
            "Order Picking & Packing: Picking consumer items ordered on JioMart app from warehouse shelves and packaging them securely with bubble wrap and tamper-proof tape.",
            "Outbound Dispatch: Sorting packed parcels according to delivery pincodes and loading local courier vans and last-mile delivery riders.",
            "Inventory Stock Auditing: Participating in weekly physical stock audits to identify damaged, broken, or expired grocery items."
        ],
        "selection_process": [
            "Direct Registration on Reliance Careers or Local Logistics Hub walk-in",
            "Physical Fitness & Scanner Literacy Check",
            "Supervisor Interaction & Safety Briefing",
            "Document Verification (Aadhaar & Bank Passbook) & Immediate Joining"
        ],
        "how_to_apply": [
            "Click on the official link below to open Reliance Careers.",
            "Select 'Supply Chain & Logistics' category.",
            "Select your local warehouse or district hub and submit form."
        ],
        "official_apply_url": "https://www.ril.com/careers",
        "official_website": "https://www.ril.com/careers"
    },
    {
        "slug": "reliance-jio-territory-sales-executive-2026.html",
        "title": "Reliance Jio Territory Sales Executive & Jio Point Lead 2026",
        "short_title": "Reliance Jio Territory Sales Lead",
        "company": "Reliance Jio Infocomm Ltd",
        "vacancies": "1,350+ Openings",
        "salary_range": "₹2.60 LPA &ndash; ₹4.00 LPA",
        "in_hand": "₹20,000 &ndash; ₹28,000 / Month + High Field Sales Incentives",
        "job_type": "Full-Time &bull; Field Sales & Distribution",
        "location": "Block, Tehsil & District Jio Point Outlets PAN India",
        "qualification": "Any Graduate / 12th Pass with Sales Experience",
        "min_age": "18",
        "max_age": "32",
        "age_rules": "Must possess a valid two-wheeler driving license and Android smartphone.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Rolling Monthly Drive",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Retailer Network Expansion: Onboarding local kirana stores, mobile shops, and electronic retailers as authorized Jio recharge & SIM points.",
            "Stock Distribution: Supplying Jio SIM cards, JioBharat 4G phones, and AirFiber demo kits to retailer outlets across the assigned territory.",
            "Sales Target Achievement: Driving gross customer additions for 5G SIM activations, MNP port-ins, and JioFiber broadband bookings in the local zone.",
            "Retailer Training: Training local shopkeepers on using the JioPOS Plus app, processing Aadhaar e-KYC, and earning retailer commissions.",
            "Promotional Canvassing: Setting up Jio canopy stalls at weekly village haats, college campuses, and market centers for on-spot SIM distribution."
        ],
        "selection_process": [
            "Online Application on careers.jio.com",
            "Telephonic Screening by State HR",
            "Face-to-Face Interview with Area Sales Manager (ASM)",
            "Appointment Letter & Territory Allocation"
        ],
        "how_to_apply": [
            "Open Jio Careers (careers.jio.com) -> 'Sales and Distribution'.",
            "Select 'Territory Sales Executive' or 'Jio Point Lead'.",
            "Enter your home district and submit application."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "jio-financial-services-accounts-trainee-2026.html",
        "title": "Jio Financial Services Accounts & Loan Operations Trainee 2026",
        "short_title": "Jio Financial Services Trainee",
        "company": "Jio Financial Services Limited",
        "vacancies": "750+ Openings",
        "salary_range": "₹3.00 LPA &ndash; ₹4.50 LPA",
        "in_hand": "₹23,000 &ndash; ₹34,000 / Month + Annual Performance Bonus",
        "job_type": "Full-Time &bull; Banking & Financial Operations",
        "location": "Mumbai, Delhi NCR, Bangalore, Chennai, Kolkata, Ahmedabad",
        "qualification": "B.Com / BBA / Any Graduate / Inter CA / MBA Finance",
        "min_age": "20",
        "max_age": "30",
        "age_rules": "Relaxation applicable for candidates with prior NBFC or banking experience.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Batch-wise Selection",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Loan Application Verification: Reviewing customer identity proofs, salary slips, bank statements, and CIBIL credit scores for personal & business loan applications.",
            "Digital KYC & Compliance: Performing video KYC verification and AML (Anti-Money Laundering) checks in compliance with RBI guidelines.",
            "Disbursement & Reconciliations: Coordinating with partner banks for automated loan disbursements, NACH mandate setups, and EMI repayment tracking.",
            "Merchant Soundbox Accounts: Managing merchant payment settlements, daily transaction reconciliations, and digital payment dispute resolutions.",
            "Accounting Journal Entries: Preparing monthly financial ledger entries, balance sheet reconciliations, and GST input credit schedules."
        ],
        "selection_process": [
            "Online Application on official Jio Careers portal",
            "Financial Aptitude & Banking Fundamentals Assessment",
            "Virtual Interview with Financial Operations Lead",
            "HR Verification & Offer Letter Issuance"
        ],
        "how_to_apply": [
            "Visit careers.jio.com -> 'Finance & Accounts' section.",
            "Select 'Jio Financial Services - Operations Associate'.",
            "Upload CV detailing accounting skills (Tally/Excel) and submit."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    },
    {
        "slug": "reliance-jio-enterprise-b2b-sales-associate-2026.html",
        "title": "Reliance Jio Enterprise Connectivity & B2B Sales Associate 2026",
        "short_title": "Reliance Jio Enterprise B2B Sales",
        "company": "Reliance Jio Infocomm Ltd (Enterprise Division)",
        "vacancies": "620+ Openings",
        "salary_range": "₹4.00 LPA &ndash; ₹6.50 LPA",
        "in_hand": "₹30,000 &ndash; ₹48,000 / Month + High Corporate Commissions",
        "job_type": "Full-Time &bull; Corporate B2B Solutions",
        "location": "Metro & Tier-1 Industrial Business Hubs",
        "qualification": "Any Graduate / B.Tech / BBA / MBA",
        "min_age": "21",
        "max_age": "32",
        "age_rules": "Excellent English and corporate communication skills required.",
        "application_fee": "₹0 (100% Free Apply)",
        "start_date": "01 November 2026",
        "last_date": "Open for 2026 Hiring Calendar",
        "logo_file": "logo-jio.svg",
        "kya_kaam_hoga": [
            "Corporate Client Acquisition: Pitching Jio Enterprise leased lines, MPLS networks, cloud servers, and IoT connectivity to SMEs and corporate businesses.",
            "Proposal & Quotation Drafting: Preparing tailored commercial proposals, SLA contracts, and tariff plans matching client bandwidth requirements.",
            "Client Relationship Management: Conducting quarterly review meetings with CXOs and IT Managers of client companies to ensure high network uptime.",
            "Cross-Selling Digital Services: Promoting JioCloud storage, Microsoft 365 enterprise licenses, and SIP trunking voice systems to existing business accounts.",
            "Revenue Collection & Contract Renewal: Tracking monthly corporate billing collections, handling enterprise disputes, and securing multi-year contract renewals."
        ],
        "selection_process": [
            "Online Profile Submission on careers.jio.com",
            "HR Screening & Corporate Communication Assessment",
            "Business Case Presentation Interview with Enterprise Head",
            "Final Selection & Corporate Induction"
        ],
        "how_to_apply": [
            "Go to careers.jio.com -> Select 'Enterprise Sales & Business Solutions'.",
            "Select your state industrial circle and submit your detailed profile."
        ],
        "official_apply_url": "https://careers.jio.com/",
        "official_website": "https://careers.jio.com/"
    }
]

if __name__ == '__main__':
    from rebuild_all_private_post_pages import render_gov_identical_page
    dirs = [
        r"D:\bharat-job\frontend\private-posts",
        r"D:\bharat-job\frontend\posts"
    ]

    for d in dirs:
        os.makedirs(d, exist_ok=True)
        for job in all_reliance_jobs:
            filepath = os.path.join(d, job["slug"])
            html = render_gov_identical_page(job)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"Generated: {d} -> {job['slug']}")

    print("All 10 Reliance post pages successfully generated with Government-Identical UI!")
