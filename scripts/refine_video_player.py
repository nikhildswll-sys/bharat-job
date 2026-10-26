with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace wrapper div onclick with clean overlay onclick
old_wrapper = '<div class="w-full lg:w-7/12 rounded-2xl overflow-hidden border-2 border-amber-400/50 shadow-2xl bg-black relative aspect-video flex items-center justify-center group cursor-pointer" onclick="playRozgarTourVideo()">'
new_wrapper = '<div class="w-full lg:w-7/12 rounded-2xl overflow-hidden border-2 border-amber-400/50 shadow-2xl bg-black relative aspect-video flex items-center justify-center group">'

old_overlay = '<div id="rozgarVideoPlayOverlay" class="absolute inset-0 bg-slate-950/50 backdrop-blur-[2px] flex flex-col items-center justify-center gap-3 transition-opacity duration-300 group-hover:bg-slate-950/40 pointer-events-none">'
new_overlay = '<div id="rozgarVideoPlayOverlay" class="absolute inset-0 bg-slate-950/60 backdrop-blur-[2px] flex flex-col items-center justify-center gap-3 transition-opacity duration-300 group-hover:bg-slate-950/50 cursor-pointer z-20" onclick="playRozgarTourVideo()">'

html = html.replace(old_wrapper, new_wrapper)
html = html.replace(old_overlay, new_overlay)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated video player wrapper and overlay in frontend/index.html")
