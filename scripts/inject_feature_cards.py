import os

index_path = 'frontend/index.html'
with open(index_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '<!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->'

featured_block = '''<!-- FEATURED INTERACTIVE TOOLS SHOWCASE -->
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <!-- Tool 1: 60s Quiz Battle -->
                    <div class="relative overflow-hidden rounded-2xl bg-gradient-to-br from-amber-500/10 via-orange-500/5 to-transparent border-2 border-amber-400/50 dark:border-amber-600/40 p-5 shadow-sm hover:shadow-md transition-all flex flex-col justify-between group">
                        <div class="flex items-start justify-between gap-3 mb-3">
                            <div class="flex items-center gap-2.5">
                                <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-amber-500 to-orange-500 text-white flex items-center justify-center text-xl shadow-md shrink-0 group-hover:scale-110 transition-transform">
                                    ⚡
                                </div>
                                <div>
                                    <div class="flex items-center gap-2">
                                        <h3 class="text-base font-black text-slate-900 dark:text-white leading-tight">60s Daily Quiz Battle</h3>
                                        <span class="px-2 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-rose-500 text-white animate-pulse">LIVE</span>
                                    </div>
                                    <p class="text-[11px] font-semibold text-amber-700 dark:text-amber-400">Current Affairs &amp; Sarkari GK Speed Test</p>
                                </div>
                            </div>
                        </div>
                        <p class="text-xs text-slate-600 dark:text-slate-300 font-medium mb-4 leading-relaxed">
                            10 rapid questions, 60-second timer, streak multipliers! Unlock your <b>Sarkari Topper</b> badge aur dosto ko WhatsApp par challenge karo!
                        </p>
                        <div class="flex items-center justify-between pt-2 border-t border-amber-200/50 dark:border-amber-800/40">
                            <span class="text-[11px] font-bold text-slate-500 dark:text-slate-400">🔥 Free • No Login Needed</span>
                            <a href="/quiz-battle" class="inline-flex items-center gap-1.5 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 text-white font-extrabold px-4 py-2 rounded-xl text-xs shadow-md hover:shadow-lg transition-all active:scale-95">
                                <span>Play 60s Battle</span>
                                <span>&rarr;</span>
                            </a>
                        </div>
                    </div>

                    <!-- Tool 2: Result PDF Roll Finder -->
                    <div class="relative overflow-hidden rounded-2xl bg-gradient-to-br from-blue-500/10 via-indigo-500/5 to-transparent border-2 border-blue-400/50 dark:border-blue-600/40 p-5 shadow-sm hover:shadow-md transition-all flex flex-col justify-between group">
                        <div class="flex items-start justify-between gap-3 mb-3">
                            <div class="flex items-center gap-2.5">
                                <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 text-white flex items-center justify-center text-xl shadow-md shrink-0 group-hover:scale-110 transition-transform">
                                    🔍
                                </div>
                                <div>
                                    <div class="flex items-center gap-2">
                                        <h3 class="text-base font-black text-slate-900 dark:text-white leading-tight">Result PDF Roll Finder</h3>
                                        <span class="px-2 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-blue-600 text-white">100-PAGE</span>
                                    </div>
                                    <p class="text-[11px] font-semibold text-blue-700 dark:text-blue-400">Client-Side Instant Merit Scanner</p>
                                </div>
                            </div>
                        </div>
                        <p class="text-xs text-slate-600 dark:text-slate-300 font-medium mb-4 leading-relaxed">
                            Bina phone hang kiye 500-page merit list me apna roll number 1 second me dhoondhein with celebration confetti &amp; proof save!
                        </p>
                        <div class="flex items-center justify-between pt-2 border-t border-blue-200/50 dark:border-blue-800/40">
                            <span class="text-[11px] font-bold text-slate-500 dark:text-slate-400">🛡️ 100% Private • Zero Lag</span>
                            <a href="/roll-finder" class="inline-flex items-center gap-1.5 bg-blue-600 hover:bg-blue-700 text-white font-extrabold px-4 py-2 rounded-xl text-xs shadow-md hover:shadow-lg transition-all active:scale-95">
                                <span>Open PDF Scanner</span>
                                <span>&rarr;</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->'''

if target in content:
    content = content.replace(target, featured_block, 1)
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS: Injected feature cards")
else:
    print("FAILED: Target not found")
