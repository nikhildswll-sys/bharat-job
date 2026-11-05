import re

path = r"D:\bharat-job\frontend\index.html"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Clean up old injected switcher & private view
c = re.sub(
    r"<!-- =+ -->\s*<!-- INSTAGRAM-STYLE MODERN FEED SWITCHER \(SARKARI VS PRIVATE\) -->.*?</script>",
    "",
    c,
    flags=re.DOTALL
)

# 2. In index.html navbar, add Private Jobs link
nav_target = '<a class="bg-blue-600 text-white rounded-lg px-2.5 py-1.5 shadow-xs whitespace-nowrap" href="index.html">Jobs</a>'
nav_replacement = '<a class="bg-blue-600 text-white rounded-lg px-2.5 py-1.5 shadow-xs whitespace-nowrap" href="index.html">Govt Jobs</a>\n<a class="text-emerald-700 dark:text-emerald-400 bg-emerald-50 dark:bg-emerald-950/60 px-2.5 py-1.5 rounded-lg hover:bg-emerald-100 dark:hover:bg-emerald-900/40 transition-colors whitespace-nowrap font-bold flex items-center gap-1" href="private-jobs.html"><span>🏢</span><span>Private Jobs</span></a>'

if nav_target in c and "private-jobs.html" not in c[:15000]:
    c = c.replace(nav_target, nav_replacement, 1)
    print("Added Private Jobs link in index.html navbar.")

# 3. Insert modern English-only Instagram-style Switcher right above Latest Government Jobs
start_marker = '<!-- 3. "LATEST GOVERNMENT JOBS" CARD (MATCHING SCREENSHOT) -->'

english_switcher_html = """
        <!-- ======================================================== -->
        <!-- INSTAGRAM-STYLE APP FEED SWITCHER (ENGLISH ONLY)         -->
        <!-- ======================================================== -->
        <div class="my-5 sm:my-8 flex flex-col items-center justify-center">
            <div class="inline-flex p-1.5 bg-slate-100 dark:bg-slate-800/90 rounded-2xl border border-slate-200 dark:border-slate-700 shadow-inner w-full sm:w-auto max-w-lg">
                <a href="index.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 shadow-xs bg-white dark:bg-slate-900 text-blue-700 dark:text-blue-400">
                    <span class="text-base">🏛️</span>
                    <span>Government Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-950 text-blue-800 dark:text-blue-300 text-[10px] font-black">1,470+</span>
                </a>
                <a href="private-jobs.html" 
                   class="flex-1 sm:flex-initial flex items-center justify-center gap-2 px-5 sm:px-6 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold transition-all duration-200 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white group">
                    <span class="text-base">🏢</span>
                    <span>Private &amp; MNC Jobs</span>
                    <span class="px-2 py-0.5 rounded-full bg-emerald-100 dark:bg-emerald-950 text-emerald-800 dark:text-emerald-300 text-[10px] font-black group-hover:bg-emerald-200">WFH &amp; MNC</span>
                </a>
            </div>
            <p class="text-[11px] text-slate-400 dark:text-slate-500 mt-2 font-medium">
                Tap switch to browse Verified MNC Openings, Banking Careers &amp; Work-From-Home (WFH)
            </p>
        </div>
"""

if start_marker in c:
    c = c.replace(start_marker, english_switcher_html + "\n        " + start_marker, 1)
    print("Injected English-only switcher in index.html.")

with open(path, "w", encoding="utf-8") as f:
    f.write(c)

print("Updated index.html successfully.")
