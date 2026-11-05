import re

path = r"D:\bharat-job\frontend\private-jobs.html"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Fix Top Announcement Bar
c = c.replace(
    'class="bg-gradient-to-r from-emerald-900 via-slate-900 to-emerald-950 text-white text-[11px] font-semibold py-1.5 px-3 border-b border-emerald-800/40"',
    'class="text-white text-[11px] font-semibold py-1.5 px-3 border-b border-emerald-900" style="background: #022c22; color: #ffffff;"'
)

# 2. Fix Corporate Hero Banner
c = c.replace(
    'class="bg-gradient-to-br from-emerald-900 via-slate-900 to-teal-950 rounded-2xl sm:rounded-3xl p-5 sm:p-8 text-white shadow-md border border-emerald-800/40 relative overflow-hidden"',
    'class="rounded-2xl sm:rounded-3xl p-5 sm:p-8 text-white shadow-lg border border-emerald-800/50 relative overflow-hidden" style="background: linear-gradient(135deg, #022c22 0%, #064e3b 45%, #0f172a 100%); color: #ffffff;"'
)

# 3. Fix Filter buttons inside Hero Banner
c = c.replace(
    'class="cat-pill px-3 py-1 rounded-lg bg-white/10 hover:bg-white/20 text-emerald-100 font-semibold transition-colors"',
    'class="cat-pill px-3.5 py-1.5 rounded-lg font-bold transition-all" style="background: rgba(255, 255, 255, 0.18); color: #ffffff; border: 1px solid rgba(255, 255, 255, 0.3);"'
)

# 4. Point the 4 Reliance jobs links to private-posts/
c = c.replace('href="posts/reliance-', 'href="private-posts/reliance-')

with open(path, "w", encoding="utf-8") as f:
    f.write(c)

print("Updated private-jobs.html styling & links successfully!")
