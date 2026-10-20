# -*- coding: utf-8 -*-
import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Remove the sidebar game widget from newspaper column
sidebar_game_pattern = r'<!-- PLAYZORA GAME ZONE SIDEBAR CARD -->.*?</div>\s*</div>\s*</div>\s*</div>'
# Let's inspect the exact lines around sidebar game widget
target_sidebar = """                <!-- PLAYZORA GAME ZONE SIDEBAR CARD -->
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
                </div>"""

c_norm = c.replace('\r\n', '\n')
target_sidebar_norm = target_sidebar.replace('\r\n', '\n')

if target_sidebar_norm in c_norm:
    c_norm = c_norm.replace(target_sidebar_norm, '')
    print("Removed duplicate sidebar game card.")
else:
    print("Sidebar game target not found, skipping.")

# 2. Extract and Remove Main Game Zone Section from above explorer
game_section_marker = """        <!-- ========================================== -->
        <!-- ROZGAR GAME ZONE INTERACTIVE SHOWCASE -->
        <!-- ========================================== -->"""

game_section_full = """        <!-- ========================================== -->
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
        </section>"""

game_section_norm = game_section_full.replace('\r\n', '\n')
if game_section_norm in c_norm:
    c_norm = c_norm.replace(game_section_norm, '')
    print("Extracted game section from above explorer.")
else:
    print("Game section full string not found directly, checking regex...")

# 3. Remove the redundant second search bar in explorerSection
old_explorer_header = """            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
                <div>
                    <div class="flex items-center gap-2 mb-1">
                        <span class="w-2.5 h-5 rounded bg-blue-600 inline-block"></span>
                        <h2 class="text-xl sm:text-2xl font-black text-neutral-900 tracking-tight">
                            Explore All Government Jobs &amp; Opportunities
                        </h2>
                    </div>
                    <p class="text-xs sm:text-sm text-neutral-500 font-medium">
                        Browse across all <strong class="text-neutral-900 font-bold" id="totalJobsCounter">4,453</strong> active &amp; historical notifications with direct official PDF links.
                    </p>
                </div>

                <!-- Instant Filter Search Input -->
                <div class="relative w-full md:w-80">
                    <svg class="w-4 h-4 text-neutral-400 absolute left-3.5 top-1/2 -translate-y-1/2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                    <input type="text" id="explorerSearchInput" placeholder="Filter 4,453 jobs, exams, board..." 
                           class="w-full pl-10 pr-4 py-2.5 text-xs bg-white border border-neutral-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-600 focus:border-transparent transition-all shadow-xs">
                </div>
            </div>"""

new_explorer_header = """            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-6">
                <div>
                    <div class="flex items-center gap-2 mb-1">
                        <span class="w-2.5 h-5 rounded bg-blue-600 inline-block"></span>
                        <h2 class="text-lg sm:text-2xl font-black text-neutral-900 tracking-tight">
                            Explore All Government Jobs &amp; Opportunities
                        </h2>
                    </div>
                    <p class="text-xs text-neutral-500 font-medium">
                        Browse across all <strong class="text-neutral-900 font-bold" id="totalJobsCounter">4,453</strong> verified notifications with direct official PDF links.
                    </p>
                </div>

                <div class="flex items-center gap-2 self-start sm:self-center">
                    <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-blue-50 text-blue-700 border border-blue-200/60">
                        <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                        4,453 Active Posts
                    </span>
                </div>
            </div>"""

old_exp_norm = old_explorer_header.replace('\r\n', '\n')
new_exp_norm = new_explorer_header.replace('\r\n', '\n')

if old_exp_norm in c_norm:
    c_norm = c_norm.replace(old_exp_norm, new_exp_norm, 1)
    print("Cleaned up explorer header and removed redundant second search bar.")
else:
    print("Explorer header not found!")

# 4. Place the Game Zone section right after the Explorer pagination and before </main>
# Search for end of explorer section
explorer_end_target = """            </div>
        </section>

    </main>"""

clean_game_section = """            </div>
        </section>

        <!-- ========================================== -->
        <!-- ROZGAR GAME ZONE — PLAY & REFRESH (PLAYZORAGAME.ONLINE) -->
        <!-- ========================================== -->
        <section class="mt-10 sm:mt-14 bg-gradient-to-br from-slate-950 via-indigo-950 to-slate-900 rounded-2xl sm:rounded-3xl p-5 sm:p-8 text-white shadow-lg border border-indigo-800/40 relative overflow-hidden">
            <div class="absolute -right-8 -bottom-8 w-48 h-48 bg-rose-500/10 rounded-full blur-3xl pointer-events-none"></div>
            <div class="relative z-10 flex flex-col md:flex-row items-center justify-between gap-6">
                <div class="max-w-xl text-center md:text-left">
                    <div class="flex flex-wrap items-center justify-center md:justify-start gap-2 mb-3">
                        <span class="bg-rose-500 text-white text-[10px] sm:text-xs font-black uppercase tracking-wider px-2.5 py-0.5 rounded-full flex items-center gap-1.5 shadow-xs">
                            <span class="w-1.5 h-1.5 rounded-full bg-white animate-pulse"></span> Free Online Games
                        </span>
                        <span class="text-xs text-amber-300 font-bold flex items-center gap-1">
                            ⭐ Playzora Games
                        </span>
                    </div>
                    <h2 class="text-xl sm:text-2xl lg:text-3xl font-black tracking-tight text-white mb-2 leading-snug">
                        Rozgar Game Zone &mdash; Play &amp; Refresh Your Mind!
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-300 font-medium leading-relaxed mb-5">
                        Exam preparation aur daily padhai ke beech 5-minute ka stress buster! Playzora par 100+ free games bina install ke seedhe khelein &mdash; Brain IQ Puzzles, Speed Runners aur Action Games.
                    </p>
                    <div class="flex flex-wrap items-center justify-center md:justify-start gap-2.5">
                        <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-400 via-orange-500 to-rose-500 hover:opacity-95 text-slate-950 font-black px-6 py-2.5 rounded-xl text-xs sm:text-sm flex items-center gap-2 shadow-lg transition-transform hover:scale-105 active:scale-95">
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
                            <span class="mt-2 text-[10px] bg-rose-500/90 group-hover:bg-rose-500 text-white px-2.5 py-0.5 rounded-full font-bold">Play Now &rarr;</span>
                        </div>
                    </div>
                </a>
            </div>
        </section>

    </main>"""

exp_end_norm = explorer_end_target.replace('\r\n', '\n')
clean_game_norm = clean_game_section.replace('\r\n', '\n')

if exp_end_norm in c_norm:
    c_norm = c_norm.replace(exp_end_norm, clean_game_norm, 1)
    print("Placed Game Zone cleanly after the explorer section and before footer.")
else:
    print("Explorer end target not found!")

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(c_norm)

print("Saved updated index.html successfully!")
