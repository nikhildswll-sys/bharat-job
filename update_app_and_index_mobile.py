# -*- coding: utf-8 -*-
import re

# 1. Update frontend/app.js
with open('frontend/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Replace getRealLogo function with cache-busted authentic paths
new_get_real_logo = """    function getRealLogo(cat, title) {
        const c = (cat || '').toLowerCase();
        const t = (title || '').toLowerCase();
        const full = `${c} ${t}`;
        const v = '?v=20261020_7';

        // 1. Railways
        if (full.includes('railway') || full.includes('rrb') || full.includes('rrc') || full.includes('ntpc') || full.includes('alp') || full.includes('loco pilot')) {
            return 'assets/logo-railway.png' + v;
        }

        // 2. India Post / Postal Dept
        if (full.includes('post office') || full.includes('india post') || full.includes('dak sevak') || full.includes('gds') || full.includes('postal')) {
            return 'assets/logo-post.svg' + v;
        }

        // 3. Court / Law / Judiciary / Bar Exam
        if (full.includes('court') || full.includes('judiciary') || full.includes('sci') || full.includes('high court') || full.includes('district court') || full.includes('judge') || full.includes('bar examination') || full.includes('aibe') || full.includes('bar council')) {
            return 'assets/logo-court.svg' + v;
        }

        // 4. Police
        if (full.includes('police') || full.includes('constable') || full.includes('sub inspector') || full.includes('daroga') || full.includes('cisf') || full.includes('crpf') || full.includes('bsf') || full.includes('itbp') || full.includes('ssb')) {
            return 'assets/logo-police.png' + v;
        }

        // 5. Defence & Paramilitary
        if (full.includes('defence') || full.includes('army') || full.includes('navy') || full.includes('airforce') || full.includes('air force') || full.includes('agniveer') || full.includes('nda') || full.includes('cds') || full.includes('afcat') || full.includes('coast guard') || full.includes('assam rifles')) {
            return 'assets/logo-defence.svg' + v;
        }

        // 6. Teaching & Education
        if (c === 'teaching' || full.includes('teacher') || full.includes('teaching') || full.includes('tet') || full.includes('ctet') || full.includes('pgt') || full.includes('tgt') || full.includes('prt') || full.includes('professor') || full.includes('lecturer') || full.includes('school') || full.includes('dav')) {
            return 'assets/logo-teaching.svg' + v;
        }

        // 7. SSC
        if (c === 'ssc' || /\\b(ssc|cgl|chsl|mts|stenographer)\\b/.test(full)) {
            return 'assets/logo-ssc.png' + v;
        }

        // 8. UPSC
        if (c === 'upsc' || /\\b(upsc|civil service|civil services|ias|ips|ifs)\\b/.test(full)) {
            return 'assets/logo-upsc.png' + v;
        }

        // 9. Banking
        if (c.includes('bank') || /\\b(bank|banking|ibps|sbi|pnb|rbi|nabard|sebi|bob|canara|uco)\\b/.test(full) || /\\bpo\\b/.test(t) || /\\bclerk\\b/.test(t)) {
            if (full.includes('sbi')) return 'assets/logo-sbi.svg' + v;
            return 'assets/logo-ibps.png' + v;
        }

        // 10. Default: Authentic National Emblem of India (Ashoka Stambh)
        return 'assets/logo-default.svg' + v;
    }"""

app_js = re.sub(r'function getRealLogo\(cat, title\) \{.*?return \'assets/logo-default\.svg\';\s*\}', new_get_real_logo, app_js, flags=re.DOTALL)

# Replace renderFeaturedJobs with compact, elegant layout (pill button on the right)
new_render_featured = """        container.innerHTML = items.slice(0, 6).map(j => {
            const logo = getRealLogo(j.cat, j.title);
            const { pay, qual } = getPayAndQual(j);
            const slug = j.id;
            const title = j.title || 'Government Recruitment';
            const org = j.org || 'Official Conducting Body';
            const dateStr = j.date ? `Last Date: ${j.date}` : 'Closing Soon';

            return `
            <div class="py-3 sm:py-3.5 flex items-center justify-between gap-3 hover:bg-neutral-50/80 p-2 sm:p-2.5 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                <div class="flex items-start gap-3 flex-1 min-w-0">
                    <img src="${logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-white border border-neutral-200/90 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg?v=7'">
                    <div class="min-w-0 flex-1">
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                            <a href="posts/${slug}.html">${title}</a>
                        </h3>
                        <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">${org}</p>
                        
                        <div class="flex flex-wrap items-center gap-1.5 mt-1.5 text-[10px] font-semibold text-neutral-600">
                            <span class="text-neutral-700 bg-neutral-100 px-2 py-0.5 rounded-md">${pay}</span>
                            <span class="bg-neutral-100 px-2 py-0.5 rounded-md text-neutral-600">${qual}</span>
                            <span class="text-neutral-400 font-mono text-[10px]">
                                ${dateStr}
                            </span>
                        </div>
                    </div>
                </div>

                <div class="shrink-0 self-center">
                    <a href="posts/${slug}.html" 
                       class="inline-flex items-center gap-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-3.5 py-1.5 rounded-xl transition-all shadow-2xs whitespace-nowrap">
                        <span>Apply</span>
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>
            `;
        }).join('');"""

app_js = re.sub(r'container\.innerHTML = items\.slice\(0, 6\)\.map\(j => \{.*?return `.*?<a href="posts/\$\{slug\}\.html".*?Apply Now.*?</a>.*?</div>\s*</div>\s*`;\s*\}\)\.join\(\'\'\);', new_render_featured, app_js, flags=re.DOTALL)

with open('frontend/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Updated frontend/app.js successfully!")

# 2. Update frontend/index.html Header and Cache-busting
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Add overflow-x-hidden to body
idx = idx.replace(
    '<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white">',
    '<body class="bg-[#f8fafc] text-neutral-900 antialiased min-h-screen flex flex-col selection:bg-blue-600 selection:text-white overflow-x-hidden w-full">'
)

# Replace entire header with mobile-overflow-proof header
old_header_pat = r'<!-- Top Navigation Bar.*?<main class='
new_header = """<!-- Top Navigation Bar (Mobile Perfect & Zero Overflow) -->
    <header class="bg-white border-b border-neutral-200 sticky top-0 z-50 w-full overflow-hidden">
        <div class="max-w-[1400px] mx-auto px-3 sm:px-6 h-14 sm:h-16 flex items-center justify-between gap-2 w-full">
            
            <!-- Brand Logo -->
            <a href="index.html" class="flex items-center gap-2 group shrink-0 py-1" title="RozgarOne">
                <img src="assets/favicon-48x48.png" alt="RozgarOne Logo" class="w-8 h-8 rounded-xl shadow-xs group-hover:scale-105 transition-transform">
                <div class="flex flex-col">
                    <span class="text-base sm:text-lg font-black tracking-tight text-slate-900 leading-none">
                        Rozgar<span class="text-blue-600">One</span>
                    </span>
                    <span class="text-[8px] font-bold text-slate-400 tracking-wider uppercase leading-none mt-0.5">Govt Jobs Portal</span>
                </div>
            </a>

            <!-- Desktop Navigation Tabs (Hidden on mobile) -->
            <nav class="hidden md:flex items-center gap-1 sm:gap-2 text-xs sm:text-sm font-semibold">
                <a href="index.html" class="bg-blue-600 text-white rounded-lg px-3 py-1.5 shadow-sm">Jobs</a>
                <a href="javascript:void(0)" onclick="scrollToNewspaper()" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Newspaper</a>
                <a href="javascript:void(0)" onclick="filterByTab('admit_cards')" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Admit Card</a>
                <a href="javascript:void(0)" onclick="filterByTab('results')" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Results</a>
                <a href="trending.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Trending</a>
                <a href="closing-soon.html" class="text-neutral-600 hover:text-neutral-900 px-3 py-1.5 rounded-lg hover:bg-neutral-100 transition-colors">Closing Soon</a>
            </nav>

            <!-- Right Controls: Game Zone Button + Search Icon -->
            <div class="flex items-center gap-2 shrink-0">
                <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-500 via-orange-500 to-rose-500 hover:from-amber-600 text-white font-black px-3 py-1.5 rounded-xl text-xs flex items-center gap-1.5 shadow-xs transition-transform active:scale-95 shrink-0">
                    <span>🎮</span>
                    <span>Game Zone</span>
                </a>

                <button onclick="document.getElementById('mainSearchInput').focus()" class="w-8 h-8 rounded-full hover:bg-neutral-100 flex items-center justify-center text-neutral-600 transition-colors shrink-0" title="Search">
                    <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
                    </svg>
                </button>
            </div>
        </div>

        <!-- Mobile Quick Sub-Bar -->
        <div class="md:hidden flex items-center gap-2 px-3 py-1.5 bg-neutral-50/90 border-t border-neutral-100 overflow-x-auto no-scrollbar text-xs font-bold text-neutral-600">
            <a href="index.html" class="text-blue-600 bg-white px-3 py-1 rounded-lg shadow-2xs border border-neutral-200/80 whitespace-nowrap">📋 Jobs</a>
            <a href="javascript:void(0)" onclick="scrollToNewspaper()" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">📰 Newspaper</a>
            <a href="javascript:void(0)" onclick="filterByTab('admit_cards')" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">🎫 Admit Card</a>
            <a href="javascript:void(0)" onclick="filterByTab('results')" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">🏆 Results</a>
            <a href="trending.html" class="px-2.5 py-1 hover:text-neutral-900 whitespace-nowrap">🔥 Trending</a>
        </div>
    </header>

    <!-- Main Container Grid -->
    <main class="""

idx = re.sub(old_header_pat, new_header, idx, count=1, flags=re.DOTALL)

# Cache-busting scripts in index.html
idx = idx.replace('<script src="home_data.js"></script>', '<script src="home_data.js?v=20261020_7"></script>')
idx = idx.replace('<script src="news_data.js"></script>', '<script src="news_data.js?v=20261020_7"></script>')
idx = idx.replace('<script src="app.js"></script>', '<script src="app.js?v=20261020_7"></script>')

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(idx)

print("Updated frontend/index.html header and cache-busting successfully!")
