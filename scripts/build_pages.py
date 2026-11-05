import subprocess
import re

# 1. Read clean original index.html from git commit a9867ca93 (the complete live version with all cards)
res = subprocess.run(['git', '-C', r'd:\bharat-job', 'show', 'a9867ca93:frontend/index.html'], capture_output=True, text=True, encoding='utf-8')
if res.returncode != 0:
    raise RuntimeError(f"Git show failed: {res.stderr}")

orig_index = res.stdout
print(f"Loaded a9867ca93 index.html, length: {len(orig_index)}")

# Switcher markup for index.html (Govt active)
switcher_govt_active = """
        <!-- ======================================================== -->
        <!-- INSTAGRAM-STYLE APP FEED SWITCHER (SARKARI VS PRIVATE)   -->
        <!-- ======================================================== -->
        <div class="my-5 sm:my-8 flex flex-col items-center justify-center">
            <div class="inline-flex p-1.5 bg-slate-100 dark:bg-slate-800/90 rounded-2xl border border-slate-200 dark:border-slate-700 shadow-inner w-full sm:w-auto max-w-lg">
                <a href="index.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-blue-700 dark:text-blue-400">
                    <span class="text-base">🏛️</span>
                    <span>Government Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-950 text-blue-800 dark:text-blue-300 text-[10px] font-black">1,470+</span>
                </a>
                <a href="private-jobs.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white group">
                    <span class="text-base">🏢</span>
                    <span>Private &amp; MNC Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 text-[10px] font-black group-hover:bg-emerald-200">WFH &amp; MNC</span>
                </a>
            </div>
            <p class="text-[11px] text-slate-400 dark:text-slate-500 mt-2 font-medium">
                Tap switch to browse Verified MNC Openings, Banking Careers &amp; Work-From-Home (WFH)
            </p>
        </div>
"""

# Switcher markup for private-jobs.html (Private active)
switcher_private_active = """
        <!-- ======================================================== -->
        <!-- INSTAGRAM-STYLE APP FEED SWITCHER (SARKARI VS PRIVATE)   -->
        <!-- ======================================================== -->
        <div class="my-5 sm:my-8 flex flex-col items-center justify-center">
            <div class="inline-flex p-1.5 bg-slate-100 dark:bg-slate-800/90 rounded-2xl border border-slate-200 dark:border-slate-700 shadow-inner w-full sm:w-auto max-w-lg">
                <a href="index.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white group">
                    <span class="text-base">🏛️</span>
                    <span>Government Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-950 text-blue-800 dark:text-blue-300 text-[10px] font-black group-hover:bg-blue-200">1,470+</span>
                </a>
                <a href="private-jobs.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-emerald-700 dark:text-emerald-400">
                    <span class="text-base">🏢</span>
                    <span>Private &amp; MNC Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 text-[10px] font-black">WFH &amp; MNC</span>
                </a>
            </div>
            <p class="text-[11px] text-slate-400 dark:text-slate-500 mt-2 font-medium">
                Tap switch to browse Verified MNC Openings, Banking Careers &amp; Work-From-Home (WFH)
            </p>
        </div>
"""

card3_marker = '<!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->'
card4_marker = '<!-- 4. TWO SIDE-BY-SIDE CARDS: ADMIT CARDS & RESULTS -->'

if card3_marker not in orig_index:
    raise ValueError("card3_marker not found in a9867ca93!")

if card4_marker not in orig_index:
    raise ValueError("card4_marker not found in a9867ca93!")

# ==========================================
# 1. GENERATE FRONTEND/INDEX.HTML
# ==========================================
# In index.html, we simply INSERT the switcher right before card 3. NOTHING IS REMOVED!
new_index = orig_index.replace(card3_marker, switcher_govt_active + "\n" + card3_marker, 1)

with open(r'd:\bharat-job\frontend\index.html', 'w', encoding='utf-8') as f:
    f.write(new_index)
print("1. frontend/index.html updated successfully with ALL cards intact.")


# ==========================================
# 2. GENERATE FRONTEND/PRIVATE-JOBS.HTML
# ==========================================
private_jobs_card_html = """
                <!-- 3. "LATEST PRIVATE & MNC JOBS" CARD (SAME DESIGN AS GOVT JOBS) -->
                <div class="bg-white border border-neutral-200/90 rounded-2xl p-4 sm:p-6 shadow-sm">
                    <div class="flex items-center justify-between pb-4 mb-4 border-b border-neutral-100">
                        <div class="flex items-center gap-2.5">
                            <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/>
                                </svg>
                            </div>
                            <div>
                                <h2 class="text-base sm:text-lg font-bold text-neutral-900 tracking-tight">Latest Private &amp; MNC Jobs</h2>
                                <p class="text-[11px] text-slate-500 font-medium">100% Verified Corporate Drives &bull; Zero Registration Fee Guarantee</p>
                            </div>
                        </div>
                        <div class="flex items-center gap-2">
                            <span class="hidden sm:inline-flex px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-xs font-bold border border-emerald-200">
                                3,450+ Active Roles
                            </span>
                        </div>
                    </div>

                    <!-- Job Items List (Identical to Govt Jobs List Layout) -->
                    <div id="privateJobsContainer" class="flex flex-col divide-y divide-neutral-100">

                        <!-- Job Item 1: Amazon WFH -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-amber-50 border border-amber-200 flex items-center justify-center font-black text-amber-700 text-xs shrink-0 shadow-2xs">
                                    AMZN
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-indigo-50 text-indigo-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Work From Home</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹2.80 - ₹4.50 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.amazon.jobs/en/job_categories/customer-service" target="_blank" rel="noopener noreferrer">Amazon India Customer Support Associate (Remote / Work From Home) 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Amazon Development Centre India &bull; Digital &amp; Voice Operations</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Location: All India (WFH / Remote)</span>
                                        <span>🎓 Any Graduate / 12th Pass</span>
                                        <span>💼 Exp: Fresher / 0-2 Years</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.amazon.jobs/en/job_categories/customer-service" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 2: TCS BPS -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-blue-50 border border-blue-200 flex items-center justify-center font-black text-blue-700 text-xs shrink-0 shadow-2xs">
                                    TCS
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">MNC Mega Drive</span>
                                        <span class="bg-purple-50 text-purple-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹3.30 - ₹4.20 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.tcs.com/careers/india/tcs-bps-hiring" target="_blank" rel="noopener noreferrer">TCS BPS Fresher Hiring 2026 for Arts, Commerce &amp; Science Graduates</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Tata Consultancy Services Ltd &bull; Business Process Services</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 PAN India (Delhi NCR, Mumbai, Pune, Bangalore, Kolkata)</span>
                                        <span>🎓 B.Com, BA, B.Sc, BBA (2025/2026 Batch)</span>
                                        <span>💼 Freshers Welcome</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.tcs.com/careers/india/tcs-bps-hiring" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 3: HDFC Bank -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-red-50 border border-red-200 flex items-center justify-center font-black text-red-700 text-xs shrink-0 shadow-2xs">
                                    HDFC
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-indigo-50 text-indigo-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Private Banking</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹3.00 - ₹4.80 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.hdfcbank.com/personal/about-us/careers" target="_blank" rel="noopener noreferrer">HDFC Bank Branch Relationship Executive &amp; Front-Desk Banking Officer 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">HDFC Bank Limited &bull; Retail Branch Banking Operations</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 All District Branches Across India</span>
                                        <span>🎓 Any Graduate</span>
                                        <span>💼 Exp: 0 to 2 Years</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.hdfcbank.com/personal/about-us/careers" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 4: Infosys BPM -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-sky-50 border border-sky-200 flex items-center justify-center font-black text-sky-700 text-xs shrink-0 shadow-2xs">
                                    INFY
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-sky-50 text-sky-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Tech BPM</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹2.60 - ₹3.60 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.infosysbpm.com/careers" target="_blank" rel="noopener noreferrer">Infosys BPM Operations Executive &amp; Customer Support Process Associate 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Infosys BPM Limited &bull; Global Operations Division</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Bangalore, Pune, Hyderabad, Gurgaon, Jaipur</span>
                                        <span>🎓 Any Graduate / Post Graduate</span>
                                        <span>💼 Freshers Eligible</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.infosysbpm.com/careers" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 5: Teleperformance WFH -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-violet-50 border border-violet-200 flex items-center justify-center font-black text-violet-700 text-xs shrink-0 shadow-2xs">
                                    TP
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-indigo-50 text-indigo-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Work From Home</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹2.40 - ₹3.80 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.teleperformance.com/en-us/careers" target="_blank" rel="noopener noreferrer">Teleperformance Customer Experience Specialist (Remote / Work From Home)</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Teleperformance Global Services &bull; Inbound Customer Care</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Anywhere in India (Pan India WFH)</span>
                                        <span>🎓 12th Pass / Undergraduate / Any Graduate</span>
                                        <span>💼 Freshers Eligible</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.teleperformance.com/en-us/careers" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 6: Wipro -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-emerald-50 border border-emerald-200 flex items-center justify-center font-black text-emerald-700 text-xs shrink-0 shadow-2xs">
                                    WIPRO
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">IT &amp; Software</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹3.50 - ₹5.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://careers.wipro.com/careers-home" target="_blank" rel="noopener noreferrer">Wipro Elite Talent Hunt: Project Engineer &amp; Associate Developer 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Wipro Limited &bull; Global Engineering &amp; IT Solutions</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Bangalore, Chennai, Hyderabad, Noida, Pune</span>
                                        <span>🎓 B.E. / B.Tech / MCA / M.Sc CS</span>
                                        <span>💼 Freshers (2025/2026 Batch)</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://careers.wipro.com/careers-home" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 7: ICICI Bank -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-amber-50 border border-amber-200 flex items-center justify-center font-black text-amber-700 text-xs shrink-0 shadow-2xs">
                                    ICICI
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-indigo-50 text-indigo-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Private Banking</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹3.60 - ₹5.20 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://www.icicicareers.com/" target="_blank" rel="noopener noreferrer">ICICI Bank Phone Banking Officer &amp; Deputy Manager Band I Recruitment 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">ICICI Bank Limited &bull; Retail Assets &amp; Phone Banking Center</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Major Cities Across India</span>
                                        <span>🎓 Any Graduate with 50%+ marks</span>
                                        <span>💼 Freshers &amp; Exp (0-2 Yrs)</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://www.icicicareers.com/" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- Job Item 8: Reliance Jio -->
                        <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                            <div class="flex items-start gap-3 flex-1 min-w-0">
                                <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-cyan-50 border border-cyan-200 flex items-center justify-center font-black text-cyan-700 text-xs shrink-0 shadow-2xs">
                                    JIO
                                </div>
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1 flex-wrap">
                                        <span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Active</span>
                                        <span class="bg-cyan-50 text-cyan-700 font-bold px-2 py-0.5 rounded-md text-[10px]">Telecom &amp; Retail</span>
                                        <span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md text-[10px]">₹2.50 - ₹3.80 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="https://careers.jio.com/" target="_blank" rel="noopener noreferrer">Reliance Jio Graduate Trainee &amp; Store Operations Specialist 2026</a>
                                    </h3>
                                    <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">Reliance Jio Infocomm Ltd &bull; Customer Service &amp; Broadband Setup</p>
                                    <div class="flex items-center gap-3 text-[10px] text-neutral-400 mt-1 font-medium flex-wrap">
                                        <span>📍 State-wise Towns &amp; District Centers</span>
                                        <span>🎓 12th Pass / Any Graduate / Diploma</span>
                                        <span>💼 Freshers Eligible</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1.5 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-neutral-100">
                                <a href="https://careers.jio.com/" target="_blank" rel="noopener noreferrer" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Apply Official</span>
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                                </a>
                                <span class="text-[10px] text-emerald-600 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                    </div>
                </div>
"""

private_page = orig_index

# 1. Update Title and Canonical
private_page = private_page.replace(
    "<title>RozgarOne — Latest Govt Jobs, Admit Cards, Results &amp; Free Exam Tools 2026</title>",
    "<title>RozgarOne — Latest Private &amp; MNC Jobs, Work From Home (WFH) &amp; Fresher Hiring 2026</title>"
)
private_page = private_page.replace(
    '<link rel="canonical" href="https://rozgarone.online/">',
    '<link rel="canonical" href="https://rozgarone.online/private-jobs">'
)

# 2. Update Hero punchline & subtitle
private_page = private_page.replace(
    "Latest Government Jobs, Admit Cards, Results, News and Updates &ndash; All in One Place",
    "100% Verified Corporate Openings, Work From Home (WFH) &amp; Fresher MNC Mega Drives &ndash; Zero Fraud Guarantee"
)
private_page = private_page.replace(
    'placeholder="Search for jobs, exams, organizations..."',
    'placeholder="Search MNCs (e.g. Amazon, TCS, Infosys, Wipro, Remote WFH, HDFC Bank)..."'
)

# 3. In private_page, replace ONLY Card 3 (Latest Government Jobs) with Card 3 (Latest Private Jobs) + switcher
# In orig_index, Card 3 starts at card3_marker and ends right before card4_marker!
idx_c3 = private_page.find(card3_marker)
idx_c4 = private_page.find(card4_marker)

if idx_c3 != -1 and idx_c4 != -1:
    private_page = private_page[:idx_c3] + switcher_private_active + "\n" + private_jobs_card_html + "\n" + private_page[idx_c4:]
    with open(r'd:\bharat-job\frontend\private-jobs.html', 'w', encoding='utf-8') as f:
        f.write(private_page)
    print("2. frontend/private-jobs.html updated successfully with ONLY Card 3 swapped, all other cards preserved!")
else:
    raise ValueError(f"Could not locate card markers in private page: c3={idx_c3}, c4={idx_c4}")
