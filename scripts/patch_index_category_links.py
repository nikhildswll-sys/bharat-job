import os
import re

INDEX_PATH = os.path.abspath('frontend/index.html')

with open(INDEX_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the 5 bottom desk links
replacements = [
    (
        '<a href="tools.html" class="text-[11px] font-bold text-amber-600 hover:text-amber-700 dark:text-amber-400 inline-flex items-center gap-1">All Documents &amp; Forms &rarr;</a>',
        '<a href="documents.html" class="text-[11px] font-bold text-amber-600 hover:text-amber-700 dark:text-amber-400 inline-flex items-center gap-1">All Documents &amp; Forms &rarr;</a>'
    ),
    (
        '<a href="latest-jobs.html" class="text-[11px] font-bold text-indigo-600 hover:text-indigo-700 dark:text-indigo-400 inline-flex items-center gap-1">All Admissions &rarr;</a>',
        '<a href="admission.html" class="text-[11px] font-bold text-indigo-600 hover:text-indigo-700 dark:text-indigo-400 inline-flex items-center gap-1">All Admissions &rarr;</a>'
    ),
    (
        '<a href="latest-jobs.html" class="text-[11px] font-bold text-orange-600 hover:text-orange-700 dark:text-orange-400 inline-flex items-center gap-1">All Contract Jobs &rarr;</a>',
        '<a href="outsourcing-jobs.html" class="text-[11px] font-bold text-orange-600 hover:text-orange-700 dark:text-orange-400 inline-flex items-center gap-1">All Outsourcing Jobs &rarr;</a>'
    ),
    (
        '<a href="prep.html" class="text-[11px] font-bold text-blue-600 hover:text-blue-700 dark:text-blue-400 inline-flex items-center gap-1">Prep Zone &amp; Syllabus &rarr;</a>',
        '<a href="syllabus.html" class="text-[11px] font-bold text-blue-600 hover:text-blue-700 dark:text-blue-400 inline-flex items-center gap-1">All Syllabus &amp; Exam Patterns &rarr;</a>'
    )
]

for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        print(f"[OK] Replaced desk link to: {new[:40]}...")
    else:
        print(f"[WARN] Target not found: {old[:40]}...")

# 2. Add Specialized Desks into the 'More' Dropdown
more_dropdown_target = '<a class="flex items-center gap-2 px-3 py-2 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-neutral-100 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="tools.html">'

specialized_dropdown_block = '''<div class="py-1 border-t border-neutral-100 dark:border-slate-800 mt-1">
<span class="px-3 py-1 text-[10px] font-black uppercase tracking-wider text-blue-600 block">🏛️ Category Portals</span>
<a class="flex items-center gap-2 px-3 py-1.5 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-blue-50 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="documents.html">
<span>📄</span> Documents &amp; Certificates
</a>
<a class="flex items-center gap-2 px-3 py-1.5 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-blue-50 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="admission.html">
<span>🎓</span> Admissions &amp; Entrance
</a>
<a class="flex items-center gap-2 px-3 py-1.5 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-blue-50 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="10th-pass-jobs.html">
<span>🎒</span> 10th Pass &amp; ITI Jobs
</a>
<a class="flex items-center gap-2 px-3 py-1.5 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-blue-50 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="outsourcing-jobs.html">
<span>🏢</span> Outsourcing &amp; Samvida
</a>
<a class="flex items-center gap-2 px-3 py-1.5 text-xs font-semibold rounded-xl text-neutral-800 dark:text-slate-100 hover:bg-blue-50 dark:hover:bg-slate-800 hover:text-blue-600 transition-colors" href="syllabus.html">
<span>📚</span> Exam Syllabus
</a>
</div>
'''

if 'Category Portals' not in content and more_dropdown_target in content:
    content = content.replace(more_dropdown_target, specialized_dropdown_block + '\n' + more_dropdown_target)
    print("[OK] Added Specialized Category Desks to 'More' navigation dropdown.")

with open(INDEX_PATH, 'w', encoding='utf-8') as f:
    f.write(content)

print("[OK] frontend/index.html updated successfully!")
