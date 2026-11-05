import os

amazon_cards = """
                        <!-- 1. Amazon Customer Service WFH -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="wfh entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon India" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon India</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">100% Work From Home</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">2.80 - 4.50 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-customer-service-associate-wfh-2026.html" class="hover:underline">
                                            Amazon India Customer Service Associate (Virtual Remote / Work From Home) 2026 Online Form
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Development Centre &bull; 2,500+ Posts &bull; Inbound Voice, Chat &amp; Email Support
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; PAN India (Remote)</span>
                                        <span>&#127891; 12th Pass / Any Graduate</span>
                                        <span>&#128197; Age: 18-35 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 22K - 32K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-customer-service-associate-wfh-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-customer-service-associate-wfh-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 2. Amazon Fulfillment Center Operations Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon India" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon Operations</span>
                                        <span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Warehouse Operations</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">2.20 - 3.20 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-fulfillment-center-operations-associate-2026.html" class="hover:underline">
                                            Amazon Fulfillment Center Warehouse Operations Associate 2026 Recruitment (FC Associate)
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Seller Services &bull; 3,200+ Posts &bull; Inbound, Stow, Pick &amp; Pack
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Delhi NCR, Bengaluru, Mumbai, Pune, Hyd</span>
                                        <span>&#127891; 10th / 12th / ITI Pass</span>
                                        <span>&#128197; Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 17.5K - 24K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-fulfillment-center-operations-associate-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-fulfillment-center-operations-associate-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 3. Amazon Logistics Delivery Station Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon India" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon Logistics</span>
                                        <span class="bg-teal-50 dark:bg-teal-950 text-teal-700 dark:text-teal-300 font-bold px-2 py-0.5 rounded text-[10px]">AMZL Station</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">2.00 - 3.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-logistics-delivery-station-associate-2026.html" class="hover:underline">
                                            Amazon Logistics (AMZL) Delivery Station Sortation Associate 2026 Recruitment
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Logistics India &bull; 1,800+ Posts &bull; Parcel Sortation &amp; Dispatch Staging
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; PAN India (50+ Cities)</span>
                                        <span>&#127891; 10th / 12th Pass</span>
                                        <span>&#128197; Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 16.5K - 23K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-logistics-delivery-station-associate-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-logistics-delivery-station-associate-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 4. Amazon Seller Support Operations Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="wfh entry">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon India" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon SPS</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Seller Support (Hybrid/WFH)</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">3.40 - 5.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-seller-support-operations-associate-2026.html" class="hover:underline">
                                            Amazon Seller Support Operations Associate (Merchant Services &amp; SPS) 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Seller Services &bull; 950+ Posts &bull; Merchant Support, FBA &amp; Catalog Resolution
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Bengaluru, Hyderabad, Pune, Virtual</span>
                                        <span>&#127891; Any Graduate (BA, B.Com, B.Sc, BBA)</span>
                                        <span>&#128197; Age: 18-32 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 26K - 38K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-seller-support-operations-associate-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-seller-support-operations-associate-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 5. Amazon AWS Cloud Support Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon AWS" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-orange-50 dark:bg-orange-950 text-orange-700 dark:text-orange-300 font-bold px-2 py-0.5 rounded text-[10px]">AWS Cloud</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">Cloud &amp; DevOps</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">6.50 - 10.50 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-aws-cloud-support-associate-2026.html" class="hover:underline">
                                            Amazon Web Services (AWS) Cloud Support Associate 2026 Recruitment
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Web Services India &bull; 600+ Posts &bull; EC2, S3, Linux &amp; Networking
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Bengaluru, Hyderabad, Mumbai</span>
                                        <span>&#127891; B.Tech / BE / MCA / B.Sc IT (Freshers Eligible)</span>
                                        <span>&#128197; Age: 20-30 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 48K - 72K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-aws-cloud-support-associate-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-aws-cloud-support-associate-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 6. Amazon SDE-1 -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon Software Engineering" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-purple-50 dark:bg-purple-950 text-purple-700 dark:text-purple-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon Engineering</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">Software Development (SDE-1)</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">15.00 - 24.00 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-software-development-engineer-sde1-2026.html" class="hover:underline">
                                            Amazon Software Development Engineer (SDE-1) Campus &amp; Off-Campus Drive 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Development Centre &bull; 450+ Posts &bull; Distributed Systems, Java &amp; Python
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Bengaluru, Hyderabad, Chennai, Delhi NCR</span>
                                        <span>&#127891; B.Tech / BE / M.Tech / MCA</span>
                                        <span>&#128197; Age: 20-29 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 95K - 1.35L/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-software-development-engineer-sde1-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-software-development-engineer-sde1-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 7. Amazon Alexa Data Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="wfh it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon Alexa AI" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon AI &amp; Alexa</span>
                                        <span class="bg-indigo-50 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold px-2 py-0.5 rounded text-[10px]">AI / ML Operations (WFH)</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">3.00 - 4.40 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-alexa-data-associate-ml-operations-2026.html" class="hover:underline">
                                            Amazon Alexa Data Associate (Machine Learning &amp; AI Operations) 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Data Services &bull; 800+ Posts &bull; Speech AI Annotation &amp; Multilingual Quality
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Chennai, Hyderabad, PAN India (WFH)</span>
                                        <span>&#127891; Any Graduate (English + Regional)</span>
                                        <span>&#128197; Age: 18-30 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 23K - 34K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-alexa-data-associate-ml-operations-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-alexa-data-associate-ml-operations-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>

                        <!-- 8. Amazon Device QA Associate -->
                        <div class="job-item py-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-slate-50/80 dark:hover:bg-slate-800/40 p-3 rounded-2xl transition-all border-b border-slate-100 dark:border-slate-800" data-cat="it">
                            <div class="flex items-start gap-3.5 flex-1 min-w-0">
                                <img src="assets/logo-amazon.svg" alt="Amazon QA Testing" class="w-12 h-12 rounded-2xl p-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 object-contain shrink-0 shadow-2xs">
                                <div class="min-w-0 flex-1">
                                    <div class="flex items-center gap-1.5 mb-1.5 flex-wrap">
                                        <span class="bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 font-black px-2 py-0.5 rounded text-[10px]">Active Drive</span>
                                        <span class="bg-amber-50 dark:bg-amber-950 text-amber-700 dark:text-amber-300 font-bold px-2 py-0.5 rounded text-[10px]">Amazon QA Services</span>
                                        <span class="bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 font-bold px-2 py-0.5 rounded text-[10px]">Device &amp; App Testing</span>
                                        <span class="bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 font-bold px-2 py-0.5 rounded text-[10px]">3.20 - 4.60 LPA</span>
                                    </div>
                                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white hover:text-emerald-600 transition-colors leading-snug line-clamp-2">
                                        <a href="private-posts/amazon-device-quality-testing-associate-2026.html" class="hover:underline">
                                            Amazon Quality Services Associate (QSA - Device &amp; App Testing) 2026
                                        </a>
                                    </h3>
                                    <p class="text-[11px] text-slate-500 dark:text-slate-400 font-medium truncate mt-0.5">
                                        Amazon Development Centre &bull; 520+ Posts &bull; Echo, Fire TV &amp; Kindle Hardware QA
                                    </p>
                                    <div class="flex items-center gap-3 text-[10px] text-slate-400 mt-1 font-medium flex-wrap">
                                        <span>&#128205; Chennai, Bengaluru</span>
                                        <span>&#127891; BCA / B.Sc / B.Tech / Any Graduate</span>
                                        <span>&#128197; Age: 18-30 Yrs</span>
                                        <span class="text-emerald-600 font-bold">&#10003; Fee: Rs 0</span>
                                    </div>
                                </div>
                            </div>
                            <div class="flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-2 shrink-0 border-t sm:border-t-0 pt-2 sm:pt-0 border-slate-100 dark:border-slate-800">
                                <span class="text-xs sm:text-sm font-black text-emerald-600 dark:text-emerald-400">Rs 25K - 36K/mo</span>
                                <div class="flex items-center gap-1.5">
                                    <a href="assets/docs/amazon-device-quality-testing-associate-2026.pdf" download class="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold transition-colors" title="Download RozgarOne Verified PDF">
                                        PDF &darr;
                                    </a>
                                    <a href="private-posts/amazon-device-quality-testing-associate-2026.html" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-colors shadow-2xs">
                                        View Details &rarr;
                                    </a>
                                </div>
                            </div>
                        </div>
"""

with open(r"D:\bharat-job\frontend\private-jobs.html", "r", encoding="utf-8") as f:
    content = f.read()

# We want to place Amazon cards right at the top of id="corporateJobList" (or right alongside Reliance cards)
target = '<!-- 1. Jio Customer Support (WFH) -->'

if target in content:
    new_content = content.replace(target, amazon_cards + "\n                        " + target)
    
    # Also update Total Private Roles count in top metrics (e.g., 3,450+ -> 15,200+)
    new_content = new_content.replace('3,450+', '15,200+')
    
    with open(r"D:\bharat-job\frontend\private-jobs.html", "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully injected all 8 Amazon India cards into frontend/private-jobs.html!")
else:
    print("Target container not found in private-jobs.html!")
