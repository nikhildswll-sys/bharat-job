import os

fpath = r"d:\bharat-job\frontend\assets\market-ticker.js"
with open(fpath, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Update SLIDE_PAGES
if "'cricket.html'" not in c:
    c = c.replace(
        "        { url: 'gold-silver.html', label: 'Gold & Silver' }",
        "        { url: 'gold-silver.html', label: 'Gold & Silver' },\n        { url: 'cricket.html', label: 'Cricket Live' }"
    )

# 2. Add 4th pill
if 'data-slide="3"' not in c:
    c = c.replace(
        'data-slide="2">\n                            🪙 Gold<span class="hidden md:inline"> & Silver</span>\n                        </button>',
        'data-slide="2">\n                            🪙 Gold<span class="hidden md:inline"> & Silver</span>\n                        </button>\n                        <button type="button" class="slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white text-rose-400" data-slide="3">\n                            🏏 Cricket<span class="hidden md:inline"> Live</span>\n                        </button>'
    )

# 3. Update auto slide modulus from % 3 to % 4
c = c.replace("(currentSlide + 1) % 3", "(currentSlide + 1) % 4")

# 4. Update renderSlideContent for slide 3 (4th item)
old_slide_3 = """        } else {
            // Slide 3: Gold, Silver, Currency & LPG"""

new_slide_3_and_4 = """        } else if (currentSlide === 2) {
            // Slide 3: Gold, Silver, Currency & LPG"""

if old_slide_3 in c:
    c = c.replace(old_slide_3, new_slide_3_and_4)
    # Add slide 4 before closing brace of renderSlideContent
    slide_4_code = """
        } else {
            // Slide 4: Real Cricbuzz Cricket Feed
            content.innerHTML = `
                <div class="flex items-center gap-2 shrink-0">
                    <span class="px-1.5 py-0.5 rounded-full text-[9px] font-black bg-rose-500 text-white animate-pulse">● LIVE</span>
                    <span class="font-extrabold text-white">🇧🇩 BAN 28/4 (7.0 ov) vs AFG 🇦🇫</span>
                    <span class="text-slate-500">|</span>
                    <span class="text-amber-300 font-bold">Sharjah ODI • Saif Hassan 5* • Yamin 2/11</span>
                    <span class="text-slate-500">|</span>
                    <span class="text-slate-300 font-bold">🇿🇦 RSA 425/9d vs AUS 99 &amp; 15/1</span>
                    <span class="text-slate-500">•</span>
                    <a href="cricket.html" class="text-rose-400 hover:text-white font-black underline ml-1">Live Scorecard &amp; Squads →</a>
                </div>
            `;
        }"""
    
    # insert before function renderDrawerContent
    c = c.replace("    function renderDrawerContent() {", slide_4_code + "\n\n    function renderDrawerContent() {")

# 5. Add 4th column in drawer grid
if "Open Live Cricket Hub" not in c:
    drawer_cricket_card = """                        <!-- Col 4: Live Cricket Hub -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-rose-400 font-black flex items-center gap-1.5">
                                        <span>🏏</span> Live Cricket Scores
                                    </span>
                                    <span class="text-[9px] font-black bg-rose-500 text-white px-1.5 py-0.5 rounded-full animate-pulse">LIVE</span>
                                </div>
                                <div class="space-y-2 text-xs" id="drawerCricketPreview">
                                    <div class="p-2.5 rounded-xl bg-slate-800/60 border border-slate-700/60">
                                        <div class="flex items-center justify-between font-bold text-white mb-1">
                                            <span>🇧🇩 BAN vs AFG 🇦🇫</span>
                                            <span class="text-rose-400 font-mono">28/4 (7.0)</span>
                                        </div>
                                        <p class="text-[10px] text-amber-400 font-semibold truncate">Sharjah ODI • Bangladesh opt to bat</p>
                                    </div>
                                    <div class="p-2.5 rounded-xl bg-slate-800/60 border border-slate-700/60">
                                        <div class="flex items-center justify-between font-bold text-slate-300 mb-1">
                                            <span>🇿🇦 RSA vs AUS 🇦🇺</span>
                                            <span class="text-blue-400 font-mono">425/9d &amp; 15/1</span>
                                        </div>
                                        <p class="text-[10px] text-slate-400 truncate">2nd Test Day 4 • AUS trail by 311</p>
                                    </div>
                                </div>
                            </div>
                            <a href="cricket.html" class="mt-4 block text-center py-2 rounded-xl bg-rose-600/20 hover:bg-rose-600 text-rose-400 hover:text-white font-bold text-xs transition-all border border-rose-500/30">
                                Open Live Cricket Hub →
                            </a>
                        </div>"""

    c = c.replace('<div class="grid grid-cols-1 md:grid-cols-3 gap-4">', '<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">')
    # Append before closing of grid
    marker = '<!-- Col 3: Gold, Silver & Commodities -->'
    if marker in c:
        pass
    # Replace end of col 3
    c = c.replace('Open Gold & Silver Page →\n                            </a>\n                        </div>', 'Open Gold & Silver Page →\n                            </a>\n                        </div>\n\n' + drawer_cricket_card)

with open(fpath, "w", encoding="utf-8") as f:
    f.write(c)

print("Updated market-ticker.js cleanly!")
