import os
import sys
import json
import re
import urllib.parse

BASE_DIR = r"D:\bharat-job"
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

sys.path.insert(0, SCRIPTS_DIR)
import generate_daily_ai_digest

def run_digest_injection():
    # 1. Generate fresh digest data
    digest = generate_daily_ai_digest.build_digest()

    bullets = digest.get("bullets", [])
    date_hi = digest.get("date_hi", "आज")
    headline_hi = digest.get("headline_hi", "दैनिक सरकारी रोजगार बुलेटिन")
    share_text = digest.get("share_text", "").replace("\n", "\\n").replace('"', '\\"').replace("'", "\\'")

    # Build HTML for the 5 bullets
    bullets_html = ""
    colors_map = {
        "blue": "bg-blue-50 text-blue-700 border-blue-200 dark:bg-blue-950 dark:text-blue-300",
        "emerald": "bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950 dark:text-emerald-300",
        "indigo": "bg-indigo-50 text-indigo-700 border-indigo-200 dark:bg-indigo-950 dark:text-indigo-300",
        "rose": "bg-rose-50 text-rose-700 border-rose-200 dark:bg-rose-950 dark:text-rose-300",
        "purple": "bg-purple-50 text-purple-700 border-purple-200 dark:bg-purple-950 dark:text-purple-300",
        "amber": "bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950 dark:text-amber-300",
        "cyan": "bg-cyan-50 text-cyan-700 border-cyan-200 dark:bg-cyan-950 dark:text-cyan-300",
    }

    for i, b in enumerate(bullets, 1):
        badge_cls = colors_map.get(b.get("badge_color", "blue"), colors_map["blue"])
        bullets_html += f"""
            <div class="bg-white dark:bg-slate-800/80 p-4 rounded-2xl border border-slate-200 dark:border-slate-700 shadow-2xs hover:border-emerald-300 dark:hover:border-emerald-500 transition-all flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between gap-2 mb-2">
                        <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded border {badge_cls}">
                            {b.get('badge', 'ALERT')}
                        </span>
                        <span class="text-[11px] font-bold text-slate-400">#{i}</span>
                    </div>
                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 dark:text-white leading-snug mb-1.5">
                        {b.get('title_hi', '')}
                    </h3>
                    <p class="text-xs text-slate-600 dark:text-slate-300 leading-relaxed mb-3">
                        {b.get('desc_hi', '')}
                    </p>
                </div>
                <div class="pt-2 border-t border-slate-100 dark:border-slate-700/60">
                    <a href="{b.get('url', '#')}" class="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-600 dark:text-emerald-400 hover:text-emerald-700 dark:hover:text-emerald-300 transition-colors">
                        <span>विवरण व ऑनलाइन लिंक</span>
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                    </a>
                </div>
            </div>
        """

    digest_widget_html = f"""
        <!-- ======================================================= -->
        <!-- 2. DAILY 7:00 AM MORNING AI SARKARI NEWS DIGEST SECTION -->
        <!-- ======================================================= -->
        <section id="morningDigestSection" class="mb-8 rounded-3xl border-2 border-emerald-500/40 bg-gradient-to-br from-emerald-50/40 via-white to-slate-50 dark:from-slate-900 dark:via-slate-900 dark:to-slate-950 p-5 sm:p-7 shadow-sm">
            <!-- Digest Header -->
            <div class="flex flex-wrap items-center justify-between gap-3 border-b border-emerald-100 dark:border-slate-800 pb-4 mb-5">
                <div class="flex items-center gap-3">
                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-emerald-600 to-teal-700 text-white flex items-center justify-center font-bold shadow-xs shrink-0 text-2xl">
                        🌅
                    </div>
                    <div>
                        <div class="flex flex-wrap items-center gap-2 mb-0.5">
                            <span class="text-[10px] font-black uppercase tracking-wider px-2.5 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 border border-emerald-300 dark:border-emerald-800">
                                DAILY 7:00 AM AI DIGEST &bull; दैनिक बुलेटिन
                            </span>
                            <span class="text-xs text-slate-500 dark:text-slate-400 font-medium">{date_hi}</span>
                        </div>
                        <h2 class="text-base sm:text-xl font-black text-slate-900 dark:text-white tracking-tight leading-snug">
                            {headline_hi}
                        </h2>
                    </div>
                </div>

                <!-- Action Buttons: Share & Copy -->
                <div class="flex items-center gap-2">
                    <button onclick="copyDigestShareText()" id="copyDigestBtn" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-slate-900 dark:bg-slate-800 hover:bg-slate-800 dark:hover:bg-slate-700 text-white text-xs font-bold transition-all shadow-xs cursor-pointer">
                        <svg class="w-3.5 h-3.5 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"/></svg>
                        <span id="copyDigestLabel">WhatsApp / Telegram कॉपी</span>
                    </button>
                    <a href="https://api.whatsapp.com/send?text={urllib.parse.quote(digest.get('share_text', 'https://rozgarone.online/news.html'))}" target="_blank" rel="noopener noreferrer" class="p-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white transition-all shadow-xs" title="WhatsApp पर शेयर करें">
                        <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.694.073-2.124-.519-1.829-.757-3.003-2.617-3.095-2.738-.09-.121-.741-.986-.741-1.88 0-.893.468-1.332.635-1.514.167-.182.366-.227.489-.227.123 0 .245.001.352.006.113.005.263-.043.411.314.153.37.525 1.28.571 1.374.046.094.077.204.015.328-.063.125-.094.204-.188.313-.094.11-.198.245-.282.33-.094.094-.192.196-.083.383.11.188.487.804 1.045 1.301.719.64 1.326.838 1.514.932.188.094.298.078.408-.047.11-.125.469-.548.594-.736.125-.188.25-.156.422-.094.172.062 1.092.516 1.28.61.188.094.313.141.36.219.047.078.047.453-.097.858z"/></svg>
                    </a>
                </div>
            </div>

            <!-- 5 Big Bullet Items Grid -->
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {bullets_html}
            </div>
        </section>

        <script>
        function copyDigestShareText() {{
            const shareText = `{share_text}`;
            navigator.clipboard.writeText(shareText).then(() => {{
                const lbl = document.getElementById('copyDigestLabel');
                const orig = lbl.innerText;
                lbl.innerText = 'कॉपी हो गया! (Copied)';
                setTimeout(() => {{ lbl.innerText = orig; }}, 2500);
            }}).catch(err => {{
                console.warn('Copy failed:', err);
            }});
        }}
        </script>
    """

    # Inject into frontend/news.html
    news_html_path = os.path.join(FRONTEND_DIR, "news.html")
    with open(news_html_path, "r", encoding="utf-8") as f:
        news_content = f.read()

    marker = "<!-- 2. DAILY 7:00 AM MORNING AI SARKARI NEWS DIGEST SECTION -->"
    video_hub_marker = "<!-- OFFICIAL DAILY NEWS VIDEO HUB (4 BULLETINS)"

    if marker in news_content:
        news_content = re.sub(
            r"<!-- =+ -->\s*<!-- 2\. DAILY 7:00 AM MORNING AI SARKARI NEWS DIGEST SECTION -->.*?<!-- =+ -->",
            digest_widget_html + "\n\n            <!-- ============================================== -->",
            news_content,
            flags=re.DOTALL
        )
        print("Updated existing digest section in news.html")
    else:
        target_pos = news_content.find(video_hub_marker)
        if target_pos != -1:
            prev_comment = news_content.rfind("<!-- ===", 0, target_pos)
            insert_at = prev_comment if prev_comment != -1 else target_pos
            news_content = news_content[:insert_at] + digest_widget_html + "\n\n            " + news_content[insert_at:]
            print("Injected new digest section into news.html")
        else:
            print("[!] video_hub_marker not found in news.html")

    with open(news_html_path, "w", encoding="utf-8") as f:
        f.write(news_content)

    print("[OK] news.html successfully updated with Daily Morning AI Digest!")

if __name__ == "__main__":
    run_digest_injection()
