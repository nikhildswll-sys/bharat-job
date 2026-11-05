import os
import re

INDEX_PATH = r"D:\bharat-job\frontend\index.html"

with open(INDEX_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# Marker where Latest Govt Jobs begins
start_marker = '<!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->'
# Marker where the 3 columns end (before Trending Now)
end_marker = '<!-- 5. BOTTOM ROW: TRENDING NOW & CLOSING SOON -->'

switcher_html = """
        <!-- ======================================================== -->
        <!-- INSTAGRAM-STYLE MODERN FEED SWITCHER (SARKARI VS PRIVATE) -->
        <!-- ======================================================== -->
        <div class="my-5 sm:my-8 flex flex-col items-center justify-center">
            <div class="inline-flex p-1.5 bg-slate-100 dark:bg-slate-800/90 rounded-2xl border border-slate-200 dark:border-slate-700 shadow-inner w-full sm:w-auto max-w-lg">
                <button id="feedTabGovt" onclick="switchJobFeedTab('govt')" 
                        class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-blue-700 dark:text-blue-400 cursor-pointer">
                    <span class="text-base">🏛️</span>
                    <span>Sarkari Jobs (सरकारी)</span>
                    <span class="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-950 text-blue-800 dark:text-blue-300 text-[10px] font-black">1,470+</span>
                </button>
                <button id="feedTabPrivate" onclick="switchJobFeedTab('private')" 
                        class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white cursor-pointer">
                    <span class="text-base">🏢</span>
                    <span>Private &amp; MNC (प्राइवेट)</span>
                    <span class="px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 text-[10px] font-black">WFH &amp; Freshers</span>
                </button>
            </div>
            <p class="text-[11px] text-slate-400 dark:text-slate-500 mt-2 font-medium">
                Tap switch to browse Verified MNC, Banking &amp; Work-From-Home (WFH) Vacancies
            </p>
        </div>

        <!-- GOVERNMENT JOBS FEED CONTAINER -->
        <div id="govtJobsFeedView" class="transition-opacity duration-300">
"""

private_feed_html = """
        </div>
        <!-- END GOVERNMENT JOBS FEED CONTAINER -->

        <!-- ======================================================== -->
        <!-- PRIVATE & CORPORATE JOBS FEED VIEW (INSTAGRAM SWITCH)    -->
        <!-- ======================================================== -->
        <div id="privateJobsFeedView" class="hidden transition-opacity duration-300">
            <div class="bg-white dark:bg-slate-900 border-2 border-emerald-500/30 rounded-3xl p-5 sm:p-7 shadow-sm mb-6">
                <!-- Desk Header -->
                <div class="flex flex-wrap items-center justify-between gap-4 pb-5 mb-5 border-b border-slate-100 dark:border-slate-800">
                    <div class="flex items-center gap-3">
                        <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-emerald-600 to-teal-700 text-white flex items-center justify-center text-2xl shadow-sm shrink-0">
                            🏢
                        </div>
                        <div>
                            <div class="flex items-center gap-2 mb-0.5">
                                <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300">
                                    VERIFIED CORPORATE HIRING
                                </span>
                                <span class="text-xs text-slate-500 dark:text-slate-400 font-medium">Zero Registration Fee • Direct HR Portals</span>
                            </div>
                            <h2 class="text-lg sm:text-2xl font-black text-slate-900 dark:text-white tracking-tight">
                                Top Verified Private &amp; MNC Jobs Desk
                            </h2>
                        </div>
                    </div>
                    <div class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 border border-emerald-200 dark:border-emerald-800 text-emerald-800 dark:text-emerald-300 text-xs font-bold">
                        <svg class="w-4 h-4 text-emerald-600" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>
                        <span>100% Free Application • No Consultancy Fraud</span>
                    </div>
                </div>

                <!-- Filter Chips -->
                <div class="flex items-center gap-2 overflow-x-auto pb-3 mb-5 text-xs font-bold scrollbar-none">
                    <button onclick="filterPrivateCategory('all')" class="pvt-filter-btn px-4 py-2 rounded-xl bg-slate-900 dark:bg-white text-white dark:text-slate-900 transition-colors shrink-0">All Vacancies (सभी)</button>
                    <button onclick="filterPrivateCategory('wfh')" class="pvt-filter-btn px-4 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 transition-colors shrink-0">🏠 Work From Home (घर बैठे)</button>
                    <button onclick="filterPrivateCategory('it')" class="pvt-filter-btn px-4 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 transition-colors shrink-0">💻 IT &amp; Tech Freshers (आईटी)</button>
                    <button onclick="filterPrivateCategory('bank')" class="pvt-filter-btn px-4 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 transition-colors shrink-0">🏦 Private Banks (एचडीएफसी/आईसीआईसीआई)</button>
                    <button onclick="filterPrivateCategory('12th')" class="pvt-filter-btn px-4 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 transition-colors shrink-0">🎓 12th Pass Entry Level (12वीं पास)</button>
                </div>

                <!-- 3 Columns of Corporate Jobs -->
                <div class="grid grid-cols-1 md:grid-cols-3 gap-5">

                    <!-- Col 1: Work From Home & Support -->
                    <div class="bg-slate-50/70 dark:bg-slate-800/40 p-4 rounded-2xl border border-slate-200 dark:border-slate-800">
                        <div class="flex items-center justify-between pb-3 mb-3 border-b border-slate-200 dark:border-slate-700">
                            <div class="flex items-center gap-2">
                                <span class="text-base">🏠</span>
                                <h3 class="text-xs sm:text-sm font-black text-slate-900 dark:text-white uppercase tracking-wider">Work From Home (WFH)</h3>
                            </div>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300">Remote</span>
                        </div>
                        <div class="space-y-3.5">
                            <!-- Card 1: Amazon WFH -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-emerald-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-amber-700 bg-amber-50 px-2 py-0.5 rounded">Amazon Virtual</span>
                                    <span class="text-[10px] font-extrabold text-emerald-600">₹24,000 - ₹30,000/mo</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">Virtual Customer Service Associate (Hindi/Eng)</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">100% Remote / Laptop Provided • Any 12th Pass or Graduate</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">Pan India</span>
                                    <a href="https://www.amazon.jobs/en/job_categories/customer-service" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-emerald-600 hover:text-emerald-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>

                            <!-- Card 2: Teleperformance WFH -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-emerald-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-purple-700 bg-purple-50 px-2 py-0.5 rounded">Teleperformance</span>
                                    <span class="text-[10px] font-extrabold text-emerald-600">₹20,000 - ₹26,000/mo</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">Customer Care Voice &amp; Chat Support (Domestic/Intl)</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">Work From Home / Hybrid Options • 12th Pass Eligible</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">Delhi / Jaipur / Remote</span>
                                    <a href="https://www.teleperformance.com/en-us/careers/" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-emerald-600 hover:text-emerald-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Col 2: Top MNCs & Tech Freshers -->
                    <div class="bg-slate-50/70 dark:bg-slate-800/40 p-4 rounded-2xl border border-slate-200 dark:border-slate-800">
                        <div class="flex items-center justify-between pb-3 mb-3 border-b border-slate-200 dark:border-slate-700">
                            <div class="flex items-center gap-2">
                                <span class="text-base">💼</span>
                                <h3 class="text-xs sm:text-sm font-black text-slate-900 dark:text-white uppercase tracking-wider">Top Tech &amp; MNCs</h3>
                            </div>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded bg-blue-100 dark:bg-blue-950 text-blue-800 dark:text-blue-300">Fresher</span>
                        </div>
                        <div class="space-y-3.5">
                            <!-- Card 3: TCS BPS -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-blue-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-blue-700 bg-blue-50 px-2 py-0.5 rounded">TCS Careers</span>
                                    <span class="text-[10px] font-extrabold text-blue-600">₹2.80 - ₹3.40 LPA</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">TCS BPS &amp; Back-Office Operations Executive 2026</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">Arts, Commerce, Science Graduates (BA, B.Com, B.Sc, BBA, BCA)</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">Pan India Locations</span>
                                    <a href="https://www.tcs.com/careers/india" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-blue-600 hover:text-blue-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>

                            <!-- Card 4: Infosys BPM -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-blue-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-blue-700 bg-blue-50 px-2 py-0.5 rounded">Infosys BPM</span>
                                    <span class="text-[10px] font-extrabold text-blue-600">₹2.60 - ₹3.20 LPA</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">Process Executive &amp; Technical Support Associate</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">Graduates (Any Stream) • 5 Days Working with Cab Facility</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">Noida / Pune / Bangalore</span>
                                    <a href="https://www.infosys.com/careers/" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-blue-600 hover:text-blue-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Col 3: Banking & Logistics -->
                    <div class="bg-slate-50/70 dark:bg-slate-800/40 p-4 rounded-2xl border border-slate-200 dark:border-slate-800">
                        <div class="flex items-center justify-between pb-3 mb-3 border-b border-slate-200 dark:border-slate-700">
                            <div class="flex items-center gap-2">
                                <span class="text-base">🏦</span>
                                <h3 class="text-xs sm:text-sm font-black text-slate-900 dark:text-white uppercase tracking-wider">Private Banking</h3>
                            </div>
                            <span class="text-[10px] font-bold px-2 py-0.5 rounded bg-indigo-100 dark:bg-indigo-950 text-indigo-800 dark:text-indigo-300">Corporate</span>
                        </div>
                        <div class="space-y-3.5">
                            <!-- Card 5: HDFC Bank -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-indigo-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-indigo-700 bg-indigo-50 px-2 py-0.5 rounded">HDFC Bank</span>
                                    <span class="text-[10px] font-extrabold text-indigo-600">₹3.00 - ₹4.20 LPA</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">Branch Relationship Executive &amp; Front-Desk Officer</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">Any Graduate (Fresher / 0-2 Yr) • District Bank Branches</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">All District Branches</span>
                                    <a href="https://www.hdfcbank.com/personal/about-us/careers" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-indigo-600 hover:text-indigo-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>

                            <!-- Card 6: Reliance Jio -->
                            <div class="bg-white dark:bg-slate-800 p-3.5 rounded-xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-indigo-400 transition-all">
                                <div class="flex items-center justify-between gap-2 mb-1.5">
                                    <span class="text-[10px] font-black uppercase text-teal-700 bg-teal-50 px-2 py-0.5 rounded">Reliance Jio</span>
                                    <span class="text-[10px] font-extrabold text-teal-600">₹2.40 - ₹3.20 LPA</span>
                                </div>
                                <h4 class="text-xs font-bold text-slate-900 dark:text-white leading-snug">Jio Graduate Trainee &amp; Store Operations Executive</h4>
                                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-1">12th Pass / Graduate • Customer Service &amp; Broadband Setup</p>
                                <div class="mt-2.5 pt-2 border-t border-slate-100 dark:border-slate-700 flex items-center justify-between">
                                    <span class="text-[10px] text-slate-400">State-wise Towns</span>
                                    <a href="https://careers.jio.com/" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-teal-600 hover:text-teal-700 flex items-center gap-1">Apply Official &rarr;</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <script>
        function switchJobFeedTab(tab) {
            const govtView = document.getElementById('govtJobsFeedView');
            const privateView = document.getElementById('privateJobsFeedView');
            const tabGovt = document.getElementById('feedTabGovt');
            const tabPrivate = document.getElementById('feedTabPrivate');

            if (tab === 'private') {
                if (govtView) govtView.classList.add('hidden');
                if (privateView) privateView.classList.remove('hidden');

                // Update active tab styles
                if (tabGovt) {
                    tabGovt.className = 'flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white cursor-pointer';
                }
                if (tabPrivate) {
                    tabPrivate.className = 'flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-emerald-700 dark:text-emerald-400 cursor-pointer';
                }
            } else {
                if (govtView) govtView.classList.remove('hidden');
                if (privateView) privateView.classList.add('hidden');

                if (tabGovt) {
                    tabGovt.className = 'flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-blue-700 dark:text-blue-400 cursor-pointer';
                }
                if (tabPrivate) {
                    tabPrivate.className = 'flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white cursor-pointer';
                }
            }
        }

        function filterPrivateCategory(cat) {
            // Placeholder for category filter
            console.log('Filtering private jobs by:', cat);
        }
        </script>
"""

# Check if already injected
if "INSTAGRAM-STYLE MODERN FEED SWITCHER" in content:
    print("Already injected switcher, skipping.")
else:
    pos_start = content.find(start_marker)
    pos_end = content.find(end_marker)

    if pos_start != -1 and pos_end != -1:
        # Wrap the govt jobs section
        new_content = content[:pos_start] + switcher_html + content[pos_start:pos_end] + private_feed_html + content[pos_end:]
        with open(INDEX_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully injected Instagram-Style Switcher & Private Jobs Feed UI into index.html!")
    else:
        print("[!] Markers not found in index.html")
