import os
import sys

FRONTEND_DIR = r"d:\bharat-job\frontend"

# 1. Update index.html
index_path = os.path.join(FRONTEND_DIR, "index.html")
with open(index_path, "r", encoding="utf-8") as f:
    index_html = f.read()

# Add Video Tour Section right before <!-- 3. "LATEST GOVERNMENT JOBS" CARD
target_str = '<!-- 3. "LATEST GOVERNMENT JOBS" CARD'
video_section = """<!-- ROZGARONE 3-MINUTE VIDEO TOUR & USER GUIDE -->
                <section id="rozgarVideoTourSection" class="bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900 text-white border border-blue-800/60 rounded-2xl sm:rounded-3xl p-4 sm:p-6 lg:p-7 shadow-lg relative overflow-hidden mb-6">
                    <div class="flex flex-col lg:flex-row items-center gap-6">
                        <!-- Left: Video Player Box -->
                        <div class="w-full lg:w-7/12 rounded-2xl overflow-hidden border-2 border-amber-400/40 shadow-2xl bg-black relative aspect-video flex items-center justify-center group">
                            <video id="rozgarPromoVideoPlayer" controls preload="metadata" poster="assets/parliament-hero.jpg" class="w-full h-full object-cover">
                                <source src="assets/rozgarone_full_tour_3min.mp4" type="video/mp4">
                                Your browser does not support the video tag.
                            </video>
                        </div>
                        
                        <!-- Right: Instructions & Highlights -->
                        <div class="w-full lg:w-5/12 flex flex-col justify-between space-y-3.5">
                            <div>
                                <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 shadow-sm mb-2.5">
                                    <span>🎬 3-Min Tour</span>
                                    <span>•</span>
                                    <span>Portal User Guide</span>
                                </div>
                                <h2 class="text-base sm:text-lg font-extrabold text-white tracking-tight leading-snug">
                                    RozgarOne का पूरा इस्तेमाल सीखें (How to Use)
                                </h2>
                                <p class="text-xs text-slate-300 mt-1 leading-relaxed">
                                    यह 3 मिनट का वीडियो देखें और जानें कि कैसे आप RozgarOne के सभी आधुनिक फीचर्स का लाभ उठा सकते हैं:
                                </p>
                            </div>

                            <!-- 4 Key Steps Instructions -->
                            <div class="space-y-2 text-xs">
                                <div class="flex items-start gap-2.5 p-2 rounded-xl bg-white/5 border border-white/10">
                                    <span class="w-5 h-5 rounded-full bg-blue-500 text-white font-black flex items-center justify-center text-[10px] shrink-0 mt-0.5">1</span>
                                    <div>
                                        <b class="text-white">100% सटीक सरकारी क्रम:</b>
                                        <span class="text-slate-300 block text-[11px]">SarkariResult के बिल्कुल ताज़ा 1-टू-1 क्रम में सभी नई नौकरियां सबसे पहले देखें।</span>
                                    </div>
                                </div>

                                <div class="flex items-start gap-2.5 p-2 rounded-xl bg-white/5 border border-white/10">
                                    <span class="w-5 h-5 rounded-full bg-rose-500 text-white font-black flex items-center justify-center text-[10px] shrink-0 mt-0.5">2</span>
                                    <div>
                                        <b class="text-white">7-Day क्लोजिंग सून रडार:</b>
                                        <span class="text-slate-300 block text-[11px]">लास्ट डे टुडे और 1 डे लेफ्ट अलर्ट्स के साथ कोई भी फॉर्म छूटने से बचाएं।</span>
                                    </div>
                                </div>

                                <div class="flex items-start gap-2.5 p-2 rounded-xl bg-white/5 border border-white/10">
                                    <span class="w-5 h-5 rounded-full bg-purple-500 text-white font-black flex items-center justify-center text-[10px] shrink-0 mt-0.5">3</span>
                                    <div>
                                        <b class="text-white">RozgarOne Smart AI:</b>
                                        <span class="text-slate-300 block text-[11px]">दाएं कोने में AI बटन दबाकर अपनी योग्यता और सिलेबस का सवाल तुरंत पूछें।</span>
                                    </div>
                                </div>

                                <div class="flex items-start gap-2.5 p-2 rounded-xl bg-white/5 border border-white/10">
                                    <span class="w-5 h-5 rounded-full bg-amber-500 text-white font-black flex items-center justify-center text-[10px] shrink-0 mt-0.5">4</span>
                                    <div>
                                        <b class="text-white">फ्री CBT टेस्ट & टूल्स:</b>
                                        <span class="text-slate-300 block text-[11px]">100% फ्री ऑनलाइन मॉक टेस्ट दें और 16 फ्री टूल्स से फोटो-सिग्नेचर रीसाइज़ करें।</span>
                                    </div>
                                </div>
                            </div>

                            <!-- Play button -->
                            <div class="pt-1">
                                <button onclick="document.getElementById('rozgarPromoVideoPlayer').play()" class="w-full py-2.5 px-4 rounded-xl bg-gradient-to-r from-amber-400 to-amber-500 hover:from-amber-300 hover:to-amber-400 text-slate-950 font-black text-xs transition-all shadow-md active:scale-95 flex items-center justify-center gap-2 cursor-pointer">
                                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
                                    <span>वीडियो अभी चलाएं (Play 3-Min Tour)</span>
                                </button>
                            </div>
                        </div>
                    </div>
                </section>

                """

if "id=\"rozgarVideoTourSection\"" not in index_html and target_str in index_html:
    index_html = index_html.replace(target_str, video_section + target_str)
    print("Added Video Tour section to index.html")

# Add live-rates.js to index.html
if "assets/live-rates.js" not in index_html:
    index_html = index_html.replace("</body>", '    <script src="assets/live-rates.js?v=20261026_live" defer></script>\n</body>')
    print("Added live-rates.js to index.html")

# Add Video Tour navbar pill if not present
nav_target = '<a href="marketplace.html"'
nav_pill = '<a href="#rozgarVideoTourSection" class="text-amber-500 hover:text-amber-400 px-2.5 py-1.5 rounded-lg hover:bg-amber-50 dark:hover:bg-amber-950/40 transition-colors whitespace-nowrap font-extrabold flex items-center gap-1.5"><span>🎬</span><span>Video Tour</span></a>\n                '
if "Video Tour" not in index_html and nav_target in index_html:
    index_html = index_html.replace(nav_target, nav_pill + nav_target, 1)
    print("Added Video Tour to navigation in index.html")

with open(index_path, "w", encoding="utf-8") as f:
    f.write(index_html)

# 2. Update gold-silver.html
gold_path = os.path.join(FRONTEND_DIR, "gold-silver.html")
with open(gold_path, "r", encoding="utf-8") as f:
    gold_html = f.read()

if "assets/live-rates.js" not in gold_html:
    gold_html = gold_html.replace("</body>", '    <script src="assets/live-rates.js?v=20261026_live" defer></script>\n</body>')

# Ensure immediate fetch on gold-silver.html
gold_old = "window.updateGoldSilverPage = updateGoldSilverView;\n\n            const initData = window.ROZGAR_MARKET || {};"
gold_new = """window.updateGoldSilverPage = updateGoldSilverView;

            const initData = window.ROZGAR_MARKET || {};
            if (initData.commodities) {
                updateGoldSilverView(initData.commodities);
            }

            // Real-time immediate fetch from JSON
            fetch('/market_data.json?v=' + Date.now(), { cache: 'no-store' })
                .then(r => r.json())
                .then(data => {
                    if (data && data.commodities) {
                        updateGoldSilverView(data.commodities);
                    }
                })
                .catch(() => {});"""

if gold_old in gold_html:
    gold_html = gold_html.replace(gold_old, gold_new)
    print("Updated gold-silver.html with immediate live fetch")

with open(gold_path, "w", encoding="utf-8") as f:
    f.write(gold_html)

# 3. Update fuel.html
fuel_path = os.path.join(FRONTEND_DIR, "fuel.html")
with open(fuel_path, "r", encoding="utf-8") as f:
    fuel_html = f.read()

if "assets/live-rates.js" not in fuel_html:
    fuel_html = fuel_html.replace("</body>", '    <script src="assets/live-rates.js?v=20261026_live" defer></script>\n</body>')

with open(fuel_path, "w", encoding="utf-8") as f:
    f.write(fuel_html)

# 4. Update market.html
market_path = os.path.join(FRONTEND_DIR, "market.html")
with open(market_path, "r", encoding="utf-8") as f:
    market_html = f.read()

if "assets/live-rates.js" not in market_html:
    market_html = market_html.replace("</body>", '    <script src="assets/live-rates.js?v=20261026_live" defer></script>\n</body>')

with open(market_path, "w", encoding="utf-8") as f:
    f.write(market_html)

# 5. Update weather.html
weather_path = os.path.join(FRONTEND_DIR, "weather.html")
with open(weather_path, "r", encoding="utf-8") as f:
    weather_html = f.read()

if "assets/live-rates.js" not in weather_html:
    weather_html = weather_html.replace("</body>", '    <script src="assets/live-rates.js?v=20261026_live" defer></script>\n</body>')

with open(weather_path, "w", encoding="utf-8") as f:
    f.write(weather_html)

print("All HTML files updated with Video Tour and Live Rates Sync!")
