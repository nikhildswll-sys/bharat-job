# -*- coding: utf-8 -*-
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    c = f.read()

target = """                <div id="newspaperListContainer" class="flex flex-col divide-y divide-neutral-100 max-h-[680px] overflow-y-auto no-scrollbar pr-1">
                    <!-- Populated dynamically by app.js from news.json -->
                </div>
            </div>

        </div>
    
        <!-- ========================================== -->
        <!-- FULL ALL-JOBS DIRECTORY & EXPLORER"""

replacement = """                <div id="newspaperListContainer" class="flex flex-col divide-y divide-neutral-100 max-h-[680px] overflow-y-auto no-scrollbar pr-1">
                    <!-- Populated dynamically by app.js from news.json -->
                </div>

                <!-- PLAYZORA GAME ZONE SIDEBAR CARD -->
                <div class="mt-4 pt-4 border-t border-neutral-100">
                    <div class="bg-gradient-to-br from-indigo-950 via-purple-900 to-slate-900 text-white rounded-2xl p-4 shadow-sm border border-purple-500/20 relative overflow-hidden">
                        <div class="flex items-center justify-between mb-2">
                            <span class="text-xs font-black uppercase tracking-wider text-amber-400 bg-amber-400/10 px-2 py-0.5 rounded-full border border-amber-400/20 flex items-center gap-1">
                                <span>🎮</span> Study Break
                            </span>
                            <span class="text-[10px] bg-rose-500/90 text-white px-2 py-0.5 rounded-full font-bold">Free Games</span>
                        </div>
                        <h4 class="text-sm font-black tracking-tight mb-1 text-white">Exam Stress? Play 100+ Games!</h4>
                        <p class="text-[11px] text-neutral-300 font-medium mb-3 leading-relaxed">
                            Brain boost quizzes, speed puzzles &amp; action games bina download ke seedhe browser me khelein.
                        </p>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="w-full bg-gradient-to-r from-amber-400 to-orange-500 hover:from-amber-500 hover:to-orange-600 text-slate-950 font-black py-2 px-3 rounded-xl text-xs text-center flex items-center justify-center gap-1.5 shadow-md hover:shadow-lg transition-transform hover:scale-[1.02] active:scale-95 group">
                            <span>Play on Playzora Games</span>
                            <svg class="w-3.5 h-3.5 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                        </a>
                    </div>
                </div>
            </div>

        </div>

        <!-- ========================================== -->
        <!-- ROZGAR GAME ZONE INTERACTIVE SHOWCASE -->
        <!-- ========================================== -->
        <section class="mt-8 bg-gradient-to-r from-slate-950 via-indigo-950 to-slate-900 rounded-2xl sm:rounded-3xl p-5 sm:p-7 text-white shadow-md border border-indigo-800/40 relative overflow-hidden">
            <div class="relative z-10 flex flex-col md:flex-row items-center justify-between gap-6">
                <div class="max-w-xl">
                    <div class="flex items-center gap-2 mb-2.5">
                        <span class="bg-rose-500 text-white text-[10px] sm:text-xs font-black uppercase tracking-wider px-2.5 py-0.5 rounded-full flex items-center gap-1.5 shadow-xs">
                            <span class="w-1.5 h-1.5 rounded-full bg-white animate-pulse"></span> Free Online Games
                        </span>
                        <span class="text-xs text-amber-300 font-semibold flex items-center gap-1">
                            ⭐ Playzora Game Hub
                        </span>
                    </div>
                    <h2 class="text-xl sm:text-2xl lg:text-3xl font-black tracking-tight text-white mb-2 leading-snug">
                        Rozgar Game Zone &mdash; Play &amp; Refresh Your Mind!
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-300 font-medium leading-relaxed mb-4">
                        Padhai aur exam prep ke beech 5-minute ka stress-buster! Playzora Games par 100+ verified web games khelein bina kisi install ke &mdash; Brain IQ Puzzles, Speed Runners, Quiz aur Action games.
                    </p>
                    <div class="flex flex-wrap items-center gap-2 sm:gap-3">
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black px-5 py-2.5 rounded-xl text-xs sm:text-sm flex items-center gap-2 shadow-lg transition-transform hover:scale-105 active:scale-95">
                            <span>🕹️ Play Free Games Now</span>
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                        </a>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-white/10 hover:bg-white/20 text-white font-bold px-4 py-2.5 rounded-xl text-xs transition-colors border border-white/10 flex items-center gap-1.5">
                            <span>🧠 Brain IQ Puzzles</span>
                        </a>
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-white/10 hover:bg-white/20 text-white font-bold px-4 py-2.5 rounded-xl text-xs transition-colors border border-white/10 flex items-center gap-1.5">
                            <span>⚡ Speed Reflex</span>
                        </a>
                    </div>
                </div>

                <!-- Visual Badge -->
                <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="group shrink-0 relative block">
                    <div class="w-36 h-36 sm:w-44 sm:h-44 rounded-2xl bg-gradient-to-tr from-purple-600 via-pink-600 to-amber-500 p-1 shadow-xl transition-transform group-hover:scale-105">
                        <div class="w-full h-full bg-slate-950 rounded-[14px] flex flex-col items-center justify-center p-3 text-center">
                            <span class="text-4xl sm:text-5xl mb-2 group-hover:rotate-12 transition-transform duration-300">🎮</span>
                            <span class="text-xs font-black text-white tracking-wide">PLAYZORA</span>
                            <span class="text-[10px] text-amber-400 font-bold uppercase tracking-wider mt-0.5">Instant Free Games</span>
                            <span class="mt-2 text-[10px] bg-rose-500/80 group-hover:bg-rose-500 text-white px-2.5 py-0.5 rounded-full font-bold">Play Now &rarr;</span>
                        </div>
                    </div>
                </a>
            </div>
        </section>
    
        <!-- ========================================== -->
        <!-- FULL ALL-JOBS DIRECTORY & EXPLORER"""

# Standardize line breaks for replacement
c_norm = c.replace('\r\n', '\n')
target_norm = target.replace('\r\n', '\n')
replacement_norm = replacement.replace('\r\n', '\n')

if target_norm in c_norm:
    c_norm = c_norm.replace(target_norm, replacement_norm, 1)
    with open('frontend/index.html', 'w', encoding='utf-8') as f:
        f.write(c_norm)
    print("Successfully replaced target in frontend/index.html")
else:
    print("Target NOT found in c_norm!")
