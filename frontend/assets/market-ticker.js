/**
 * RozgarOne Live Sensex, Nifty & Financial Market Ticker
 * Renders a sleek real-time financial bar at the top of the portal.
 */

(function() {
    function initTicker() {
        if (document.getElementById('rozgarMarketTicker')) return;

        const tickerDiv = document.createElement('div');
        tickerDiv.id = 'rozgarMarketTicker';
        tickerDiv.className = 'w-full bg-[#0b1120] text-slate-200 border-b border-slate-800 text-[11px] font-semibold py-1.5 px-3 sm:px-6 select-none z-50 transition-colors shadow-2xs';

        tickerDiv.innerHTML = `
            <div class="max-w-[1400px] mx-auto flex items-center justify-between gap-3">
                
                <!-- Live Indicator -->
                <div class="flex items-center gap-1.5 shrink-0 bg-slate-800/80 px-2 py-0.5 rounded-md border border-slate-700/60">
                    <span class="relative flex h-2 w-2">
                        <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                        <span class="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
                    </span>
                    <span class="uppercase tracking-wider font-black text-[9px] text-emerald-400">MARKET LIVE</span>
                </div>

                <!-- Scrolling Ticker Container -->
                <div id="marketIndicesRow" class="flex items-center gap-4 sm:gap-6 overflow-x-auto no-scrollbar py-0.5 text-[11px] font-medium flex-1">
                    <!-- Populated dynamically -->
                </div>

                <!-- Timestamp -->
                <div id="marketTimestamp" class="hidden xl:flex items-center gap-1 text-[10px] text-slate-400 shrink-0 font-mono">
                    <!-- Updated time -->
                </div>
            </div>
        `;

        // Prepend to body before any header
        document.body.insertBefore(tickerDiv, document.body.firstChild);

        renderMarketData();

        // Refresh market data every 60 seconds
        setInterval(refreshMarketData, 60000);
    }

    function renderMarketData() {
        const row = document.getElementById('marketIndicesRow');
        const timeEl = document.getElementById('marketTimestamp');
        if (!row) return;

        const data = window.ROZGAR_MARKET || {};
        const indices = data.indices || [
            { name: "BSE SENSEX", price: "73,709.69", change: "-143.21", percent: "-0.19%", is_up: false },
            { name: "NIFTY 50", price: "22,811.35", change: "-77.60", percent: "-0.34%", is_up: false },
            { name: "BANK NIFTY", price: "54,976.90", change: "-511.20", percent: "-0.92%", is_up: false },
            { name: "USD / INR", price: "₹84.45", change: "+0.04", percent: "+0.05%", is_up: true },
            { name: "GOLD (24K/10g)", price: "₹78,450", change: "+320", percent: "+0.41%", is_up: true }
        ];

        if (timeEl && data.timestamp) {
            timeEl.textContent = '🕒 ' + data.timestamp;
        }

        row.innerHTML = indices.map(item => {
            const isUp = item.is_up;
            const colorClass = isUp ? 'text-emerald-400' : 'text-rose-400';
            const arrow = isUp ? '▲' : '▼';

            return `
                <div class="flex items-center gap-1.5 shrink-0 group cursor-default">
                    <span class="text-slate-400 font-bold text-[10px] uppercase tracking-wide">${item.name}</span>
                    <span class="font-extrabold text-white text-[11px]">${item.price}</span>
                    <span class="text-[10px] font-bold ${colorClass} flex items-center gap-0.5">
                        <span>${arrow}</span>
                        <span>${item.change}</span>
                        <span class="hidden sm:inline">(${item.percent})</span>
                    </span>
                </div>
            `;
        }).join('<span class="text-slate-700 select-none">•</span>');
    }

    function refreshMarketData() {
        const s = document.createElement('script');
        s.src = 'market_data.js?v=' + Date.now();
        s.onload = function() {
            renderMarketData();
            document.body.removeChild(s);
        };
        document.body.appendChild(s);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initTicker);
    } else {
        initTicker();
    }
})();
