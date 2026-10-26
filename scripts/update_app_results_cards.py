import re

# 1. Update app.js card rendering
with open('frontend/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Look for card template inside updateExplorerView
old_card_logic = """        // Render Cards with Verified Data, Expiry Badges & Official Buttons
        container.innerHTML = currentSlice.map(j => {
            const logo = getRealLogo(j.category_id || j.cat, j.title);
            const slug = j.id || j.slug;
            const title = j.title || 'Government Notification';
            const org = j.org || 'Official Conducting Body';
            const cat = (j.category_id || j.cat || 'GOVT').toUpperCase();
            const isExp = j.is_expired === true;
            const dateStr = isExp ? (j.deadline_display ? `Closed: ${j.deadline_display}` : 'Application Closed') : (j.deadline_display ? `Last Date: ${j.deadline_display}` : (j.date || 'Active'));
            const statusClass = isExp ? 'bg-neutral-100 text-neutral-500 border border-neutral-200' : 'bg-emerald-50 text-emerald-700 border border-emerald-200';
            const statusText = isExp ? 'Application Closed' : (j.status || 'Active');
            const qual = j.qualification || 'Check Notification';
            const vacBadge = (j.vac && j.vac !== 'Check Notification') ? `<span class="bg-neutral-100 text-neutral-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.vac)}</span>` : '';
            const salaryBadge = j.salary ? `<span class="bg-amber-50 text-amber-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.salary)}</span>` : '';

            return `
            <div class="bg-white border ${isExp ? 'border-neutral-200/80 opacity-90' : 'border-neutral-200/90 hover:border-blue-500'} rounded-2xl p-4 flex flex-col justify-between transition-all hover:shadow-md group">
                <div>
                    <div class="flex items-start justify-between gap-2 mb-2 flex-wrap">
                        <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-neutral-100 text-neutral-700">
                            ${cat}
                        </span>
                        <span class="text-[10px] font-bold px-2 py-0.5 rounded-md ${statusClass}">
                            ${escapeHTML(statusText)}
                        </span>
                    </div>

                    <div class="flex items-start gap-3 mb-2.5">
                        <img src="${logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 rounded-xl p-1 bg-neutral-50 border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                        <div class="min-w-0 flex-1">
                            <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                                <a href="posts/${slug}.html">${escapeHTML(title)}</a>
                            </h3>
                            <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">${escapeHTML(org)}</p>
                        </div>
                    </div>

                    <div class="flex flex-wrap items-center gap-1.5 mb-3 text-[10px]">
                        ${vacBadge}
                        <span class="bg-blue-50 text-blue-700 font-semibold px-2 py-0.5 rounded-md">${escapeHTML(qual)}</span>
                        ${salaryBadge}
                        <span class="${isExp ? 'text-neutral-400 bg-neutral-100' : 'text-rose-600 font-bold bg-rose-50'} px-2 py-0.5 rounded-md font-mono">
                            ${escapeHTML(dateStr)}
                        </span>
                    </div>
                </div>

                <div class="pt-3 border-t border-neutral-100 flex items-center justify-between mt-auto gap-2">
                    <div class="flex items-center gap-1.5">
                        <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${slug}', '${escapeHTML(title)}', '${escapeHTML(org)}', event);}" 
                                class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold cursor-pointer" 
                                title="Share on WhatsApp">
                            <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                            <span>Share</span>
                        </button>
                        <a href="posts/${slug}.html" class="text-xs font-bold text-neutral-700 hover:text-blue-600 px-3 py-1.5 rounded-xl border border-neutral-200 hover:border-blue-300 bg-white transition-colors">
                            Details
                        </a>
                    </div>
                    ${isExp ? `
                        <span class="text-[11px] font-bold text-neutral-400 bg-neutral-100 px-3 py-1.5 rounded-xl cursor-not-allowed">
                            Closed
                        </span>
                    ` : `
                        <a href="${j.apply_url || ('posts/' + slug + '.html')}" target="_blank" rel="noopener noreferrer" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-[11px] px-3.5 py-1.5 rounded-xl transition-colors shadow-2xs flex items-center gap-1">
                            <span>Apply Official</span> &rarr;
                        </a>
                    `}
                </div>
            </div>
            `;
        }).join('');"""

new_card_logic = """        // Render Cards with Verified Data, Expiry Badges & Official Buttons
        container.innerHTML = currentSlice.map(j => {
            const logo = getRealLogo(j.category_id || j.cat, j.title);
            const slug = j.id || j.slug;
            const title = j.title || 'Government Notification';
            const org = j.org || 'Official Conducting Body';
            const cat = (j.category_id || j.cat || 'GOVT').toUpperCase();
            
            const tLower = title.toLowerCase();
            const sLower = (j.status || '').toLowerCase();
            const cLower = (j.category_id || j.cat || '').toLowerCase();

            const isResult = cLower === 'results' || sLower.includes('result') || tLower.includes('result') || tLower.includes('marks') || tLower.includes('scorecard') || tLower.includes('merit list') || tLower.includes('cut off');
            const isAdmit = !isResult && (cLower === 'admit_cards' || sLower.includes('admit') || tLower.includes('admit card') || tLower.includes('hall ticket') || tLower.includes('call letter'));
            const isAnsKey = !isResult && !isAdmit && (cLower.includes('answer') || sLower.includes('answer key') || tLower.includes('answer key'));

            let badgeCategory = cat;
            let statusClass = 'bg-emerald-50 text-emerald-700 border border-emerald-200';
            let statusText = j.status || 'Active';
            let dateStr = '';
            let dateClass = 'text-rose-600 font-bold bg-rose-50';
            let actionBtnText = 'Apply Official';
            let actionBtnClass = 'bg-emerald-600 hover:bg-emerald-700 text-white';
            let isItemClosed = false;

            if (isResult) {
                badgeCategory = 'RESULTS';
                statusClass = 'bg-purple-50 text-purple-700 border border-purple-200';
                statusText = 'Result Declared';
                dateStr = 'Result Declared';
                dateClass = 'text-purple-700 font-bold bg-purple-50';
                actionBtnText = 'Check Result';
                actionBtnClass = 'bg-purple-600 hover:bg-purple-700 text-white';
            } else if (isAdmit) {
                badgeCategory = 'ADMIT CARD';
                statusClass = 'bg-blue-50 text-blue-700 border border-blue-200';
                statusText = 'Admit Card Out';
                dateStr = 'Admit Card Live';
                dateClass = 'text-blue-700 font-bold bg-blue-50';
                actionBtnText = 'Download Admit Card';
                actionBtnClass = 'bg-blue-600 hover:bg-blue-700 text-white';
            } else if (isAnsKey) {
                badgeCategory = 'ANSWER KEY';
                statusClass = 'bg-amber-50 text-amber-700 border border-amber-200';
                statusText = 'Answer Key Out';
                dateStr = 'Answer Key Live';
                dateClass = 'text-amber-700 font-bold bg-amber-50';
                actionBtnText = 'Check Answer Key';
                actionBtnClass = 'bg-amber-600 hover:bg-amber-700 text-white';
            } else {
                const isExp = j.is_expired === true || sLower.includes('closed');
                if (isExp) {
                    isItemClosed = true;
                    statusClass = 'bg-neutral-100 text-neutral-500 border border-neutral-200';
                    statusText = 'Application Closed';
                    dateStr = j.deadline_display ? `Closed: ${j.deadline_display}` : 'Application Closed';
                    dateClass = 'text-neutral-400 bg-neutral-100';
                } else {
                    dateStr = j.deadline_display ? `Last Date: ${j.deadline_display}` : (j.date || 'Active');
                }
            }

            const qual = j.qualification || 'Check Notification';
            const vacBadge = (j.vac && j.vac !== 'Check Notification') ? `<span class="bg-neutral-100 text-neutral-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.vac)}</span>` : '';
            const salaryBadge = j.salary ? `<span class="bg-amber-50 text-amber-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.salary)}</span>` : '';

            return `
            <div class="bg-white border ${isItemClosed ? 'border-neutral-200/80 opacity-90' : 'border-neutral-200/90 hover:border-blue-500'} rounded-2xl p-4 flex flex-col justify-between transition-all hover:shadow-md group">
                <div>
                    <div class="flex items-start justify-between gap-2 mb-2 flex-wrap">
                        <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-neutral-100 text-neutral-700">
                            ${badgeCategory}
                        </span>
                        <span class="text-[10px] font-bold px-2 py-0.5 rounded-md ${statusClass}">
                            ${escapeHTML(statusText)}
                        </span>
                    </div>

                    <div class="flex items-start gap-3 mb-2.5">
                        <img src="${logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 rounded-xl p-1 bg-neutral-50 border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                        <div class="min-w-0 flex-1">
                            <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                                <a href="posts/${slug}.html">${escapeHTML(title)}</a>
                            </h3>
                            <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">${escapeHTML(org)}</p>
                        </div>
                    </div>

                    <div class="flex flex-wrap items-center gap-1.5 mb-3 text-[10px]">
                        ${vacBadge}
                        <span class="bg-blue-50 text-blue-700 font-semibold px-2 py-0.5 rounded-md">${escapeHTML(qual)}</span>
                        ${salaryBadge}
                        <span class="${dateClass} px-2 py-0.5 rounded-md font-mono">
                            ${escapeHTML(dateStr)}
                        </span>
                    </div>
                </div>

                <div class="pt-3 border-t border-neutral-100 flex items-center justify-between mt-auto gap-2">
                    <div class="flex items-center gap-1.5">
                        <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${slug}', '${escapeHTML(title)}', '${escapeHTML(org)}', event);}" 
                                class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold cursor-pointer" 
                                title="Share on WhatsApp">
                            <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                            <span>Share</span>
                        </button>
                        <a href="posts/${slug}.html" class="text-xs font-bold text-neutral-700 hover:text-blue-600 px-3 py-1.5 rounded-xl border border-neutral-200 hover:border-blue-300 bg-white transition-colors">
                            Details
                        </a>
                    </div>
                    ${isItemClosed ? `
                        <span class="text-[11px] font-bold text-neutral-400 bg-neutral-100 px-3 py-1.5 rounded-xl cursor-not-allowed">
                            Closed
                        </span>
                    ` : `
                        <a href="${j.apply_url || ('posts/' + slug + '.html')}" target="_blank" rel="noopener noreferrer" class="${actionBtnClass} font-bold text-[11px] px-3.5 py-1.5 rounded-xl transition-colors shadow-2xs flex items-center gap-1">
                            <span>${actionBtnText}</span> &rarr;
                        </a>
                    `}
                </div>
            </div>
            `;
        }).join('');"""

if old_card_logic in app_js:
    app_js = app_js.replace(old_card_logic, new_card_logic)
    print("Replaced card rendering logic in frontend/app.js")
else:
    print("WARNING: Could not find exact old_card_logic block in frontend/app.js")

# Also in sort: for curCat === 'results', don't penalize by isJobExpired!
old_sort = """                const expA = isJobExpired(jA);
                const expB = isJobExpired(jB);
                if (expA !== expB) return expA ? 1 : -1;"""

new_sort = """                if (curCat !== 'results' && curCat !== 'admit_cards') {
                    const expA = isJobExpired(jA);
                    const expB = isJobExpired(jB);
                    if (expA !== expB) return expA ? 1 : -1;
                }"""

if old_sort in app_js:
    app_js = app_js.replace(old_sort, new_sort)
    print("Updated sort order logic in frontend/app.js (results/admits never pushed down)")
else:
    print("WARNING: Could not find exact old_sort block in frontend/app.js")

with open('frontend/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Saved frontend/app.js")
