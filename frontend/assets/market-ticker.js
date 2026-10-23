/**
 * RozgarOne — Above-the-Fold 16 Free Candidate Utility Tools Bar
 * Highlights Candidate Tools (Photo Resizer 20-50KB, Signature Resizer, Age Calculator, Name on Photo)
 * Shifts financial tickers to More menu & Footer as requested.
 */
(function() {
    function initCandidateToolsBar() {
        if (document.getElementById('rozgarTopCandidateToolsBar')) return;

        const header = document.querySelector('header');
        if (!header) return;

        const container = document.createElement('div');
        container.id = 'rozgarTopCandidateToolsBar';
        container.className = 'w-full max-w-full overflow-hidden bg-gradient-to-r from-slate-950 via-indigo-950 to-blue-950 text-slate-200 border-b border-indigo-900/60 text-xs font-semibold select-none z-30 transition-colors shadow-xs py-1.5 px-3 sm:px-6';

        container.innerHTML = `
            <div class="max-w-[1400px] mx-auto flex items-center justify-between gap-2.5 sm:gap-4">
                <!-- Left Highlight Badge -->
                <a href="tools.html" class="flex items-center gap-2 shrink-0 group">
                    <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-blue-600 text-white shadow-xs group-hover:bg-blue-500 transition-colors">
                        <span>🛠️</span>
                        <span>16 Free Tools</span>
                    </span>
                    <span class="hidden md:inline-block text-[11px] font-extrabold text-amber-300">Zero Server Uploads &bull; Instant Form Resizer</span>
                </a>

                <!-- Quick 1-Click Interactive Tool Pills -->
                <div class="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar shrink min-w-0 text-[11px] font-bold py-0.5">
                    <a href="tools.html" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-blue-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-blue-500 shadow-2xs">
                        <span>📸 Photo Resizer (20–50KB)</span>
                    </a>
                    <a href="tools.html" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-emerald-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-emerald-500 shadow-2xs">
                        <span>✍️ Signature Resizer (10–20KB)</span>
                    </a>
                    <a href="tools.html" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-amber-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-amber-500 shadow-2xs">
                        <span>🎂 Govt Age Calculator</span>
                    </a>
                    <a href="tools.html" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-purple-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-purple-500 shadow-2xs">
                        <span>🏷️ Name &amp; DOB on Photo</span>
                    </a>
                    <a href="tools.html" class="hidden lg:inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-rose-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-rose-500 shadow-2xs">
                        <span>📄 PDF Compressor</span>
                    </a>
                    <a href="tools.html" class="hidden xl:inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-indigo-600 text-white transition-all whitespace-nowrap shrink-0 border border-white/10 hover:border-indigo-500 shadow-2xs">
                        <span>🎓 CGPA to %</span>
                    </a>
                </div>

                <!-- Right Action Link -->
                <a href="tools.html" class="inline-flex items-center gap-1 text-[11px] font-black text-amber-400 hover:text-amber-300 transition-colors whitespace-nowrap shrink-0 bg-amber-400/10 hover:bg-amber-400/20 px-2.5 py-1 rounded-lg border border-amber-400/20">
                    <span>Open Candidate Desk</span>
                    <span>&rarr;</span>
                </a>
            </div>
        `;

        header.parentNode.insertBefore(container, header);
    }

    // Still maintain market data for sidebar & footer
    function syncMarketData() {
        if (window.ROZGAR_MARKET && typeof window.updateHomeMarket === 'function') {
            window.updateHomeMarket(window.ROZGAR_MARKET);
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => {
            initCandidateToolsBar();
            syncMarketData();
        });
    } else {
        initCandidateToolsBar();
        syncMarketData();
    }
})();
