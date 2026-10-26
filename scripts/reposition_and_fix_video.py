import os
import sys

INDEX_PATH = r"d:\bharat-job\frontend\index.html"
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Remove the duplicate top ticker `market-ticker.js`
html = html.replace('<script src="assets/market-ticker.js?v=20261023_1" defer></script>\n', '')
html = html.replace('<script src="assets/market-ticker.js?v=20261023_1" defer></script>', '')

# 2. Extract and remove the current `#rozgarVideoTourSection` from top
import re
video_section_pattern = r'<!-- ROZGARONE 3-MINUTE VIDEO TOUR & USER GUIDE -->[\s\S]*?</section>\s*'
match = re.search(video_section_pattern, html)
if match:
    html = html[:match.start()] + html[match.end():]
    print("Removed video tour section from top location.")

# 3. Clean up navbar 'Video Tour' button so navbar doesn't wrap or crowd
html = html.replace('<a href="#rozgarVideoTourSection" class="text-amber-500 hover:text-amber-400 px-2.5 py-1.5 rounded-lg hover:bg-amber-50 dark:hover:bg-amber-950/40 transition-colors whitespace-nowrap font-extrabold flex items-center gap-1.5"><span>🎬</span><span>Video Tour</span></a>\n                ', '')

# 4. Prepare the new, bulletproof Video Tour Section to place below All Jobs Explorer
new_video_section = """
        <!-- ========================================== -->
        <!-- ROZGARONE 3-MINUTE VIDEO TOUR & USER GUIDE (BELOW ALL JOBS) -->
        <section id="rozgarVideoTourSection" class="mt-10 mb-8 max-w-[1400px] mx-auto px-3 sm:px-6">
            <div class="bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 text-white border-2 border-indigo-800/60 rounded-3xl p-5 sm:p-7 lg:p-9 shadow-2xl relative overflow-hidden">
                
                <!-- Background Glow Aesthetics -->
                <div class="absolute -top-24 -right-24 w-96 h-96 bg-blue-500/10 rounded-full blur-3xl pointer-events-none"></div>
                <div class="absolute -bottom-24 -left-24 w-96 h-96 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>

                <div class="flex flex-col lg:flex-row items-center gap-6 sm:gap-8 relative z-10">
                    
                    <!-- Left: Modern Video Player Box with Big Centered Play Trigger -->
                    <div class="w-full lg:w-7/12 rounded-2xl overflow-hidden border-2 border-amber-400/50 shadow-2xl bg-black relative aspect-video flex items-center justify-center group cursor-pointer" onclick="playRozgarTourVideo()">
                        
                        <video id="rozgarPromoVideoPlayer" playsinline webkit-playsinline preload="auto" controls poster="assets/parliament-hero.jpg" class="w-full h-full object-cover">
                            <source src="/assets/rozgarone_full_tour_3min.mp4" type="video/mp4">
                            <source src="/assets/rozgarone_intro_promo.mp4" type="video/mp4">
                            Your browser does not support HTML5 video.
                        </video>

                        <!-- Big Click-to-Play Overlay (Hides automatically on play) -->
                        <div id="rozgarVideoPlayOverlay" class="absolute inset-0 bg-slate-950/50 backdrop-blur-[2px] flex flex-col items-center justify-center gap-3 transition-opacity duration-300 group-hover:bg-slate-950/40 pointer-events-none">
                            <div class="w-16 h-16 sm:w-20 sm:h-20 rounded-full bg-gradient-to-tr from-amber-400 to-amber-500 text-slate-950 flex items-center justify-center shadow-xl transform group-hover:scale-110 transition-transform duration-300">
                                <svg class="w-8 h-8 sm:w-10 sm:h-10 fill-current translate-x-0.5" viewBox="0 0 24 24">
                                    <path d="M8 5v14l11-7z"/>
                                </svg>
                            </div>
                            <span class="text-xs sm:text-sm font-black text-white tracking-wide bg-slate-900/80 px-4 py-1.5 rounded-full border border-white/10 shadow-md">
                                ▶ वीडियो चलाएं (Watch 3-Min Tour)
                            </span>
                        </div>
                    </div>
                    
                    <!-- Right: Instructions & Highlights -->
                    <div class="w-full lg:w-5/12 flex flex-col justify-between space-y-4">
                        <div>
                            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-[11px] font-black uppercase tracking-wider bg-amber-400 text-slate-950 shadow-md mb-2">
                                <span>🎬 Video Walkthrough</span>
                                <span>•</span>
                                <span>3-Min Guide</span>
                            </div>
                            <h2 class="text-xl sm:text-2xl font-black text-white tracking-tight leading-snug">
                                RozgarOne का पूरा इस्तेमाल सीखें
                            </h2>
                            <p class="text-xs sm:text-sm text-slate-300 mt-1 leading-relaxed">
                                यह 3 मिनट का वीडियो देखकर जानिए पोर्टल के सभी एडवांस फीचर्स:
                            </p>
                        </div>

                        <!-- 4 Quick Step Instructions -->
                        <div class="space-y-2.5 text-xs">
                            <div class="flex items-start gap-3 p-2.5 rounded-xl bg-white/5 border border-white/10 hover:border-blue-400/40 transition-colors">
                                <span class="w-6 h-6 rounded-full bg-blue-600 text-white font-black flex items-center justify-center text-[11px] shrink-0 mt-0.5 shadow-sm">1</span>
                                <div>
                                    <b class="text-white text-xs sm:text-sm">100% सटीक सरकारी क्रम:</b>
                                    <span class="text-slate-300 block text-[11px] mt-0.5">SarkariResult के बिल्कुल ताज़ा 1-टू-1 क्रम में सभी नई नौकरियां सबसे पहले देखें।</span>
                                </div>
                            </div>

                            <div class="flex items-start gap-3 p-2.5 rounded-xl bg-white/5 border border-white/10 hover:border-rose-400/40 transition-colors">
                                <span class="w-6 h-6 rounded-full bg-rose-600 text-white font-black flex items-center justify-center text-[11px] shrink-0 mt-0.5 shadow-sm">2</span>
                                <div>
                                    <b class="text-white text-xs sm:text-sm">7-Day क्लोजिंग सून रडार:</b>
                                    <span class="text-slate-300 block text-[11px] mt-0.5">लास्ट डे टुडे और 1 डे लेफ्ट अलर्ट्स के साथ कोई भी फॉर्म छूटने से बचाएं।</span>
                                </div>
                            </div>

                            <div class="flex items-start gap-3 p-2.5 rounded-xl bg-white/5 border border-white/10 hover:border-purple-400/40 transition-colors">
                                <span class="w-6 h-6 rounded-full bg-purple-600 text-white font-black flex items-center justify-center text-[11px] shrink-0 mt-0.5 shadow-sm">3</span>
                                <div>
                                    <b class="text-white text-xs sm:text-sm">RozgarOne Smart AI:</b>
                                    <span class="text-slate-300 block text-[11px] mt-0.5">नीचे दाएं कोने में AI बटन दबाकर अपनी योग्यता और सिलेबस का सवाल तुरंत पूछें।</span>
                                </div>
                            </div>

                            <div class="flex items-start gap-3 p-2.5 rounded-xl bg-white/5 border border-white/10 hover:border-amber-400/40 transition-colors">
                                <span class="w-6 h-6 rounded-full bg-amber-500 text-slate-950 font-black flex items-center justify-center text-[11px] shrink-0 mt-0.5 shadow-sm">4</span>
                                <div>
                                    <b class="text-white text-xs sm:text-sm">फ्री CBT टेस्ट & टूल्स:</b>
                                    <span class="text-slate-300 block text-[11px] mt-0.5">100% फ्री ऑनलाइन मॉक टेस्ट दें और 16 फ्री टूल्स से फोटो-सिग्नेचर तुरंत रीसाइज़ करें।</span>
                                </div>
                            </div>
                        </div>

                        <!-- Action Buttons -->
                        <div class="pt-2 flex items-center gap-3">
                            <button onclick="playRozgarTourVideo()" class="flex-1 py-3 px-4 rounded-xl bg-gradient-to-r from-amber-400 to-amber-500 hover:from-amber-300 hover:to-amber-400 text-slate-950 font-black text-xs sm:text-sm transition-all shadow-lg active:scale-95 flex items-center justify-center gap-2 cursor-pointer">
                                <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
                                <span>वीडियो अभी देखें (Play Video)</span>
                            </button>
                            <a href="/assets/rozgarone_full_tour_3min.mp4" target="_blank" class="py-3 px-3.5 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-bold transition-all border border-white/10 flex items-center gap-1.5" title="New Tab me kholein">
                                <span>↗</span>
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <script>
            function playRozgarTourVideo() {
                var v = document.getElementById('rozgarPromoVideoPlayer');
                var overlay = document.getElementById('rozgarVideoPlayOverlay');
                if (!v) return;
                if (overlay) overlay.style.display = 'none';
                v.controls = true;
                var p = v.play();
                if (p !== undefined) {
                    p.catch(function(err) {
                        console.log('Play triggered, unmuting if blocked:', err);
                        v.muted = false;
                        v.play();
                    });
                }
            }
            // Auto hide overlay if user clicks native controls
            document.addEventListener('DOMContentLoaded', function() {
                var v = document.getElementById('rozgarPromoVideoPlayer');
                if (v) {
                    v.addEventListener('play', function() {
                        var o = document.getElementById('rozgarVideoPlayOverlay');
                        if (o) o.style.display = 'none';
                    });
                }
            });
        </script>
"""

# 5. Insert right after `id="allJobsExplorerSection"` ends
explorer_idx = html.find('id="allJobsExplorerSection"')
if explorer_idx != -1:
    end_tag = '</section>'
    explorer_end = html.find(end_tag, explorer_idx)
    if explorer_end != -1:
        insert_pos = explorer_end + len(end_tag)
        html = html[:insert_pos] + "\n" + new_video_section + html[insert_pos:]
        print("Successfully inserted video tour section right BELOW allJobsExplorerSection!")
    else:
        print("Could not find end of allJobsExplorerSection")
else:
    print("Could not find allJobsExplorerSection")

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("index.html layout and video playability fix complete!")
