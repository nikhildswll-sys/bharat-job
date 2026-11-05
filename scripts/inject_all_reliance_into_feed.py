import os

all_reliance_feed_cards = """
                        <!-- 1. Jio Customer Support (WFH) -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="wfh entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Reliance Jio" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-cyan-50 dark:bg-cyan-950 text-cyan-700 dark:text-cyan-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Jio</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Work From Home</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.40 - ₹3.80 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-customer-associate-2026.html" class="hover:underline">
                                            Reliance Jio Customer Support Associate (Remote / Work From Home) 2026 Online Form
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Jio Infocomm Ltd &bull; 1,850+ Posts &bull; Inbound Voice, Chat &amp; 5G Support
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 PAN India (Remote)</span>
                                        <span>🎓 12th Pass / Any Graduate</span>
                                        <span>👤 Age: 18-30 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-customer-associate-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 2. Jio Software Developer (Jio Platforms) -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Jio Platforms" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Jio Platforms</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">IT &amp; Software</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹4.50 - ₹7.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-platforms-software-developer-2026.html" class="hover:underline">
                                            Reliance Jio Platforms Software Developer &amp; Cloud Trainee 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Jio Platforms Ltd &bull; 950+ Posts &bull; Python, Java, AI, Cloud Microservices
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Navi Mumbai, Bangalore, Hyderabad</span>
                                        <span>🎓 B.Tech / MCA / M.Sc CS</span>
                                        <span>👤 Age: 20-28 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-platforms-software-developer-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 3. Jio Graduate Engineer Trainee (GET) -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Reliance Jio" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Jio</span>
                                        <span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">5G Operations</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹3.50 - ₹5.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-graduate-trainee-2026.html" class="hover:underline">
                                            Reliance Jio Graduate Engineer Trainee (GET) &amp; Network Operations 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Jio Infocomm Ltd &bull; 1,200+ Posts &bull; 5G Core, AirFiber &amp; NOC Monitoring
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Major Telecom Circles</span>
                                        <span>🎓 B.E. / B.Tech / MCA / Diploma</span>
                                        <span>👤 Age: 18-28 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-graduate-trainee-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 4. Reliance Retail Store Executive -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-reliance.svg" alt="Reliance Retail" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Retail</span>
                                        <span class="bg-rose-50 dark:bg-rose-950 text-rose-700 dark:text-rose-300 font-bold px-2 py-0.5 rounded text-[10px]">Smart Bazaar &amp; Digital</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.20 - ₹3.40 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-retail-store-executive-2026.html" class="hover:underline">
                                            Reliance Retail Store Executive &amp; Relationship Officer 2026 (Smart Bazaar &amp; Digital)
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Retail Ltd &bull; 2,400+ Posts &bull; Customer Service &amp; Store Merchandising
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 State-wise Retail Stores</span>
                                        <span>🎓 10th / 12th / Any Graduate</span>
                                        <span>👤 Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-retail-store-executive-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 5. Reliance Retail Cashier & POS Billing Specialist -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-reliance.svg" alt="Reliance Trends & Smart" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Trends &amp; Smart</span>
                                        <span class="bg-teal-50 dark:bg-teal-950 text-teal-700 dark:text-teal-300 font-bold px-2 py-0.5 rounded text-[10px]">Cash Counter</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.10 - ₹3.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-retail-cashier-billing-specialist-2026.html" class="hover:underline">
                                            Reliance Retail Cashier &amp; POS Billing Specialist 2026 (Trends, Smart, Fresh)
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Retail Ltd &bull; 1,600+ Posts &bull; Barcode Invoicing, UPI &amp; Cash Balancing
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 All District Store Counters</span>
                                        <span>🎓 12th Pass / Graduate</span>
                                        <span>👤 Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-retail-cashier-billing-specialist-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 6. JioMart Warehouse & Logistics Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-reliance.svg" alt="JioMart Logistics" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-orange-50 dark:bg-orange-950 text-orange-700 dark:text-orange-300 font-bold px-2 py-0.5 rounded text-[10px]">JioMart Logistics</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">10th Pass Eligible</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.00 - ₹2.90 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/jiomart-warehouse-logistics-associate-2026.html" class="hover:underline">
                                            JioMart Warehouse &amp; Logistics Operations Associate 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Retail &amp; JioMart &bull; 2,100+ Posts &bull; Parcel Packing, Scanning &amp; Dispatch
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Central Fulfillment Hubs</span>
                                        <span>🎓 10th / 12th / ITI Pass</span>
                                        <span>👤 Age: 18-35 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/jiomart-warehouse-logistics-associate-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 7. Jio Territory Sales Executive -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Reliance Jio" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-cyan-50 dark:bg-cyan-950 text-cyan-700 dark:text-cyan-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Jio</span>
                                        <span class="bg-rose-50 dark:bg-rose-950 text-rose-700 dark:text-rose-300 font-bold px-2 py-0.5 rounded text-[10px]">Jio Point Lead</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.60 - ₹4.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-territory-sales-executive-2026.html" class="hover:underline">
                                            Reliance Jio Territory Sales Executive &amp; Jio Point Lead 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Jio Infocomm Ltd &bull; 1,350+ Posts &bull; SIM, AirFiber &amp; Merchant Distribution
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Block &amp; Tehsil Jio Centers</span>
                                        <span>🎓 Any Graduate / 12th Pass</span>
                                        <span>👤 Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-territory-sales-executive-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 8. Jio Financial Services Accounts Trainee -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="banking">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Jio Financial Services" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Jio Financial Services</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">Banking &amp; Loans</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹3.00 - ₹4.50 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/jio-financial-services-accounts-trainee-2026.html" class="hover:underline">
                                            Jio Financial Services Accounts &amp; Loan Operations Trainee 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Jio Financial Services Ltd &bull; 750+ Posts &bull; Credit KYC, NACH Mandates &amp; Settlements
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Metro &amp; State Capital Offices</span>
                                        <span>🎓 B.Com / BBA / Graduate</span>
                                        <span>👤 Age: 20-30 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/jio-financial-services-accounts-trainee-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 9. Jio Fiber Field Technician -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Reliance Jio" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-cyan-50 dark:bg-cyan-950 text-cyan-700 dark:text-cyan-300 font-bold px-2 py-0.5 rounded text-[10px]">Reliance Jio</span>
                                        <span class="bg-teal-50 dark:bg-teal-950 text-teal-700 dark:text-teal-300 font-bold px-2 py-0.5 rounded text-[10px]">Broadband Tech</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹2.10 - ₹3.20 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-fibre-technician-2026.html" class="hover:underline">
                                            Reliance Jio Home Connect Associate / Fiber Broadband Field Technician 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Jio Infocomm Ltd &bull; 1,500+ Posts &bull; Fiber Splicing &amp; Wi-Fi Router Setup
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 City Wards &amp; Towns</span>
                                        <span>🎓 10th / 12th / ITI / Diploma</span>
                                        <span>👤 Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-fibre-technician-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>

                        <!-- 10. Jio Enterprise B2B Sales Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-jio.svg" alt="Reliance Jio Enterprise" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-cyan-50 dark:bg-cyan-950 text-cyan-700 dark:text-cyan-300 font-bold px-2 py-0.5 rounded text-[10px]">Jio Enterprise</span>
                                        <span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Corporate B2B</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">₹4.00 - ₹6.50 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/reliance-jio-enterprise-b2b-sales-associate-2026.html" class="hover:underline">
                                            Reliance Jio Enterprise Connectivity &amp; B2B Sales Associate 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Reliance Jio Infocomm Ltd &bull; 620+ Posts &bull; Leased Lines, Cloud &amp; Corporate SD-WAN
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>📍 Industrial &amp; Metro Hubs</span>
                                        <span>🎓 Any Graduate / B.Tech / MBA</span>
                                        <span>👤 Age: 21-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">💳 Fee: ₹0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-100 dark:border-slate-800">
                                <a href="private-posts/reliance-jio-enterprise-b2b-sales-associate-2026.html" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-bold transition-all shadow-xs flex items-center gap-1">
                                    <span>Full Details &amp; PDF</span>
                                    <span>&rarr;</span>
                                </a>
                                <span class="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold">100% Free Apply</span>
                            </div>
                        </div>
"""

# Read frontend/private-jobs.html
path = r"D:\bharat-job\frontend\private-jobs.html"
with open(path, "r", encoding="utf-8") as f:
    html = f.read()

import re

# Find the start of privateJobsList
target_container = '<div id="privateJobsList" class="flex flex-col divide-y divide-slate-100 dark:divide-slate-800">'

# Find where the other MNC jobs start (Job Item 1: Amazon WFH)
m = re.search(r'<!-- Job Item 1: Amazon WFH -->', html)
if m and target_container in html:
    prefix = html[:html.find(target_container) + len(target_container)]
    suffix = html[m.start():]
    new_html = prefix + "\n" + all_reliance_feed_cards + "\n" + suffix
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_html)
    print("Successfully injected all 10 Reliance jobs with real SVG logos and PDF links into private-jobs.html!")
else:
    print("Could not find markers to replace in private-jobs.html!")
