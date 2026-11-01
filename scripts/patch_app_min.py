import os

APP_MIN_PATH = os.path.abspath('frontend/app.min.js')
INDEX_PATH = os.path.abspath('frontend/index.html')

with open(APP_MIN_PATH, 'r', encoding='utf-8') as f:
    c = f.read()

old_ue = 'function ue(n){const t=document.getElementById("closingSoonContainer");if(!t)return;'

new_ue = '''function ue(n){const t=document.getElementById("closingSoonContainer");if(!t)return;if(window.CLOSING_SOON_JOBS&&Array.isArray(window.CLOSING_SOON_JOBS)&&window.CLOSING_SOON_JOBS.length>0){const l=window.CLOSING_SOON_JOBS.slice(0,4);t.innerHTML=l.map(({job:a,diffDays:o,deadlineDisplay:f})=>{let u=a.title||"Government Recruitment",i=f||a.deadline_display||a.date||"Closing Soon",d=u.replace(/Recruitment\\s*20\\d\\d.*/i,"").replace(/Apply Online.*/i,"").replace(/for\\s*\\d+\\s*Post.*/i,"").replace(/:.*/,"").trim();d.length>26&&(d=d.slice(0,24)+"...");let p=i||"Closing Soon",c="",g="";return o===0?(c="\\u{1F6A8} Last Day Today!",g="bg-rose-100 text-rose-800 border-rose-300 animate-pulse"):o===1?(c="\\u{1F525} 1 Day Left",g="bg-rose-50 text-rose-700 border-rose-200"):(c=`\\u23F3 ${o} Days Left`,g=o<=3?"bg-rose-50 text-rose-700 border-rose-200":"bg-amber-50 text-amber-700 border-amber-200"),`<a href="posts/${a.id||a.slug}.html" class="py-2 sm:py-2.5 flex items-center justify-between hover:bg-neutral-50 px-1 rounded transition-colors group" title="${m(a.title)}"><div class="flex items-center gap-1.5 sm:gap-2 min-w-0 pr-2"><svg class="w-3.5 h-3.5 sm:w-4 sm:h-4 text-rose-500 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg><span class="font-bold text-[11px] sm:text-xs text-neutral-900 group-hover:text-blue-600 truncate max-w-[130px] sm:max-w-[180px] md:max-w-[220px]">${m(d)}</span></div><div class="flex items-center gap-1.5 sm:gap-2 shrink-0"><span class="text-[9px] sm:text-[10px] text-neutral-400 hidden sm:inline font-mono">Last: ${m(p)}</span><span class="px-2 py-0.5 rounded-md text-[9px] sm:text-[10px] font-bold ${g} border">${c}</span></div></a>`}).join("");return}'''

if old_ue in c:
    c = c.replace(old_ue, new_ue)
    c = c.replace('if(l.length===0){t.innerHTML=\'<div class="py-4 text-center text-xs text-neutral-400">No active applications closing in the next 7 days.</div>\';return}', 'if(l.length===0){if(!t.children||t.children.length===0){t.innerHTML=\'<div class="py-4 text-center text-xs text-neutral-400">No active applications closing in the next 7 days.</div>\'}return}')
    with open(APP_MIN_PATH, 'w', encoding='utf-8') as f:
        f.write(c)
    print("[OK] Successfully patched ue() in frontend/app.min.js!")
else:
    print("[!] old_ue not found in app.min.js")

# Bump cache buster for app.min.js in index.html
with open(INDEX_PATH, 'r', encoding='utf-8') as f:
    idx_content = f.read()

import re
idx_content = re.sub(r'app\.min\.js\?v=[^"\'\s>]+', 'app.min.js?v=20261101_LIVE_V3', idx_content)
with open(INDEX_PATH, 'w', encoding='utf-8') as f:
    f.write(idx_content)

print("[OK] Bumped app.min.js cache version in frontend/index.html to v=20261101_LIVE_V3")
