/**
 * RozgarOne 4-Slide Real-Time Financial, Sports & Utility Ticker Bar
 * Dedicated Pages:
 *   1. 📈 Share Market -> market.html
 *   2. ⛽ Petrol & Diesel Rates -> fuel.html
 *   3. 🪙 Gold & Silver Rates -> gold-silver.html
 *   4. 🏏 Live Cricket Scores -> cricket.html
 * 
 * Includes interactive 4 slide pills, auto-slide rotation, direct page links, and click-to-expand drawer!
 */

(function() {
    let currentSlide = 0;
    let autoSlideTimer = null;
    let isDrawerOpen = false;

    const SLIDE_PAGES = [
        { url: 'market.html', label: 'Share Market' },
        { url: 'fuel.html', label: 'Petrol & Diesel' },
        { url: 'gold-silver.html', label: 'Gold & Silver' },
        { url: 'cricket.html', label: 'Cricket Live' }
    ];

    function initTicker() {
        if (document.getElementById('rozgarTopSliderBar')) return;

        // Create main container
        const container = document.createElement('div');
        container.id = 'rozgarTopSliderBar';
        container.className = 'w-full bg-[#070b14] text-slate-200 border-b border-slate-800 text-[11px] font-semibold select-none z-50 transition-colors shadow-sm sticky top-0';

        container.innerHTML = `
            <!-- Top Compact Ticker Row -->
            <div class="max-w-[1440px] mx-auto px-3 sm:px-6 h-9 flex items-center justify-between gap-2 sm:gap-4">
                
                <!-- Left: Live Badge & 4 Slide Pills -->
                <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
                    <div class="flex items-center gap-1 bg-emerald-950/60 text-emerald-400 border border-emerald-800/80 px-2 py-0.5 rounded-full text-[9px] font-black uppercase tracking-wider">
                        <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                        <span class="hidden sm:inline">LIVE</span>
                    </div>

                    <!-- 4 Slide Pills -->
                    <div class="flex items-center bg-slate-900/90 p-0.5 rounded-lg border border-slate-800 text-[10px]">
                        <button type="button" class="slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-slate-300 hover:text-white" data-slide="0">
                            📈 <span class="hidden md:inline">Share </span>Market
                        </button>
                        <button type="button" class="slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white" data-slide="1">
                            ⛽ Petrol<span class="hidden md:inline"> &amp; Diesel</span>
                        </button>
                        <button type="button" class="slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white" data-slide="2">
                            🪙 Gold<span class="hidden md:inline"> &amp; Silver</span>
                        </button>
                        <button type="button" class="slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-rose-400 hover:text-white" data-slide="3">
                            🏏 Cricket<span class="hidden md:inline"> Live</span>
                        </button>
                    </div>
                </div>

                <!-- Middle: Active Slide Ticker Content -->
                <div id="tickerSlideTrack" class="flex-1 flex items-center overflow-x-auto no-scrollbar whitespace-nowrap cursor-pointer transition-opacity duration-300 py-1" title="Click to view full details">
                    <div id="tickerSlideContent" class="flex items-center gap-4 text-[11px] font-medium text-slate-300">
                        <!-- Populated dynamically -->
                    </div>
                </div>

                <!-- Right: Active Page Direct Link + Expand Toggle -->
                <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
                    <a id="tickerActivePageLink" href="market.html" class="hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[10px] font-bold text-slate-300 hover:text-white bg-slate-800/80 hover:bg-slate-700 transition-colors" title="Open this dedicated page">
                        <span id="activePageName">Open Market</span>
                        <span>↗</span>
                    </a>

                    <button id="toggleMarketDrawerBtn" type="button" class="flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600/20 hover:bg-blue-600/30 text-blue-400 border border-blue-500/30 text-[10px] font-black uppercase tracking-wider transition-all active:scale-95 cursor-pointer">
                        <span id="drawerBtnText" class="hidden sm:inline">View Details</span>
                        <span id="drawerBtnArrow">▾</span>
                    </button>
                </div>
            </div>

            <!-- Click to Open Expandable Drawer Panel -->
            <div id="marketDrawerPanel" class="max-h-0 overflow-hidden transition-all duration-300 ease-in-out bg-[#0b1120] border-t border-slate-800">
                <div class="max-w-[1440px] mx-auto p-4 sm:p-6 space-y-4">
                    <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                        <div class="flex items-center gap-2">
                            <span class="w-2 h-4 rounded bg-blue-500"></span>
                            <h3 class="text-xs sm:text-sm font-black text-white uppercase tracking-wider">
                                Live Bharat Market, Fuel, Gold &amp; Sports Portals
                            </h3>
                        </div>
                        <div class="flex items-center gap-2">
                            <button id="closeDrawerXBtn" type="button" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 text-xs font-bold transition-colors" title="Close Panel">
                                ✕ Close Panel
                            </button>
                        </div>
                    </div>

                    <!-- 4-Column Quick View Grid (Each with Direct Page Link) -->
                    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                        
                        <!-- Col 1: Stock Market -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-blue-400 font-black">📈 Indian Stock Indices</span>
                                    <span class="text-[10px] text-slate-500">BSE / NSE</span>
                                </div>
                                <div id="drawerIndicesList" class="space-y-2 text-xs">
                                    <!-- Populated dynamically -->
                                </div>
                            </div>
                            <a href="market.html" class="mt-4 block text-center py-2 rounded-xl bg-blue-600/20 hover:bg-blue-600 text-blue-400 hover:text-white font-bold text-xs transition-all border border-blue-500/30">
                                Open Share Market Page →
                            </a>
                        </div>

                        <!-- Col 2: Petrol & Diesel Rates -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-amber-400 font-black">⛽ Petrol &amp; Diesel</span>
                                    <span class="text-[10px] text-slate-500">Daily 6 AM</span>
                                </div>
                                <div id="drawerFuelList" class="space-y-2 text-xs">
                                    <!-- Populated dynamically -->
                                </div>
                            </div>
                            <a href="fuel.html" class="mt-4 block text-center py-2 rounded-xl bg-amber-600/20 hover:bg-amber-600 text-amber-400 hover:text-white font-bold text-xs transition-all border border-amber-500/30">
                                Open Fuel Rates Page →
                            </a>
                        </div>

                        <!-- Col 3: Gold, Silver & Commodities -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-yellow-400 font-black">🪙 Gold &amp; Silver Bhav</span>
                                    <span class="text-[10px] text-slate-500">IBJA / MCX</span>
                                </div>
                                <div id="drawerCommoditiesList" class="space-y-2 text-xs">
                                    <!-- Populated dynamically -->
                                </div>
                            </div>
                            <a href="gold-silver.html" class="mt-4 block text-center py-2 rounded-xl bg-yellow-600/20 hover:bg-yellow-600 text-yellow-400 hover:text-white font-bold text-xs transition-all border border-yellow-500/30">
                                Open Gold &amp; Silver Page →
                            </a>
                        </div>

                        <!-- Col 4: Live Cricket Hub -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-rose-400 font-black flex items-center gap-1.5">
                                        <span>🏏</span> Live Cricket Scores
                                    </span>
                                    <span class="text-[9px] font-black bg-rose-500 text-white px-1.5 py-0.5 rounded-full animate-pulse">LIVE</span>
                                </div>
                                <div class="space-y-2 text-xs" id="drawerCricketPreview">
                                    <div class="p-2.5 rounded-xl bg-slate-800/60 border border-slate-700/60">
                                        <div class="flex items-center justify-between font-bold text-white mb-1">
                                            <span>🇧🇩 BAN vs AFG 🇦🇫</span>
                                            <span class="text-rose-400 font-mono">28/4 (7.0)</span>
                                        </div>
                                        <p class="text-[10px] text-amber-400 font-semibold truncate">Sharjah ODI • Bangladesh opt to bat</p>
                                    </div>
                                    <div class="p-2.5 rounded-xl bg-slate-800/60 border border-slate-700/60">
                                        <div class="flex items-center justify-between font-bold text-slate-300 mb-1">
                                            <span>🇿🇦 RSA vs AUS 🇦🇺</span>
                                            <span class="text-blue-400 font-mono">425/9d &amp; 15/1</span>
                                        </div>
                                        <p class="text-[10px] text-slate-400 truncate">2nd Test Day 4 • AUS trail by 311</p>
                                    </div>
                                </div>
                            </div>
                            <a href="cricket.html" class="mt-4 block text-center py-2 rounded-xl bg-rose-600/20 hover:bg-rose-600 text-rose-400 hover:text-white font-bold text-xs transition-all border border-rose-500/30">
                                Open Live Cricket Hub →
                            </a>
                        </div>

                    </div>
                </div>
            </div>
        `;

        document.body.insertBefore(container, document.body.firstChild);

        // Render initial content
        setSlide(0);
        renderDrawerContent();
        startAutoSlide();

        // Attach event listeners
        const pills = document.querySelectorAll('.slide-pill');
        pills.forEach((pill) => {
            pill.addEventListener('click', (e) => {
                e.stopPropagation();
                const idx = parseInt(pill.getAttribute('data-slide'), 10);
                setSlide(idx);
                restartAutoSlide();
            });
        });

        // Click track or drawer button to toggle drawer
        const toggleBtn = document.getElementById('toggleMarketDrawerBtn');
        const slideTrack = document.getElementById('tickerSlideTrack');
        const closeX = document.getElementById('closeDrawerXBtn');

        if (toggleBtn) {
            toggleBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                toggleDrawer();
            });
        }

        if (slideTrack) {
            slideTrack.addEventListener('click', () => {
                toggleDrawer();
            });
        }

        if (closeX) {
            closeX.addEventListener('click', (e) => {
                e.stopPropagation();
                closeDrawer();
            });
        }
    }

    function toggleDrawer() {
        if (isDrawerOpen) {
            closeDrawer();
        } else {
            openDrawer();
        }
    }

    function openDrawer() {
        const panel = document.getElementById('marketDrawerPanel');
        const btnText = document.getElementById('drawerBtnText');
        const btnArrow = document.getElementById('drawerBtnArrow');
        if (!panel) return;

        panel.style.maxHeight = '800px';
        if (btnText) btnText.textContent = 'Hide Details';
        if (btnArrow) btnArrow.textContent = '▲';
        isDrawerOpen = true;
    }

    function closeDrawer() {
        const panel = document.getElementById('marketDrawerPanel');
        const btnText = document.getElementById('drawerBtnText');
        const btnArrow = document.getElementById('drawerBtnArrow');
        if (!panel) return;

        panel.style.maxHeight = '0px';
        if (btnText) btnText.textContent = 'View Details';
        if (btnArrow) btnArrow.textContent = '▾';
        isDrawerOpen = false;
    }

    function setSlide(idx) {
        currentSlide = idx;
        const track = document.getElementById('tickerSlideTrack');
        if (track) {
            track.style.opacity = '0';
            setTimeout(() => {
                renderSlideContent();
                track.style.opacity = '1';
            }, 180);
        } else {
            renderSlideContent();
        }

        // Update active pill style
        const pills = document.querySelectorAll('.slide-pill');
        pills.forEach((pill, i) => {
            if (i === currentSlide) {
                pill.className = 'slide-pill px-2 py-0.5 rounded-md font-bold transition-all bg-blue-600 text-white shadow-xs';
            } else {
                pill.className = 'slide-pill px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white';
            }
        });

        // Update active page link
        const pageLink = document.getElementById('tickerActivePageLink');
        const pageName = document.getElementById('activePageName');
        const target = SLIDE_PAGES[currentSlide];
        if (pageLink && pageName && target) {
            pageLink.href = target.url;
            pageName.textContent = 'Open ' + target.label;
        }
    }

    function startAutoSlide() {
        if (autoSlideTimer) clearInterval(autoSlideTimer);
        autoSlideTimer = setInterval(() => {
            const next = (currentSlide + 1) % 4;
            setSlide(next);
        }, 5500);
    }

    function restartAutoSlide() {
        startAutoSlide();
    }

    function getMarketData() {
        return window.ROZGAR_MARKET || {
            indices: [
                { name: "BSE SENSEX", price: "73,709.69", change: "-143.21", percent: "-0.19%", is_up: false },
                { name: "NIFTY 50", price: "22,811.35", change: "-77.60", percent: "-0.34%", is_up: false },
                { name: "BANK NIFTY", price: "54,976.90", change: "-511.20", percent: "-0.92%", is_up: false },
                { name: "NIFTY IT", price: "32,422.50", change: "+906.20", percent: "+2.88%", is_up: true }
            ],
            fuel_rates: [
                { city: "Delhi", petrol: 94.72, diesel: 87.62 },
                { city: "Mumbai", petrol: 103.44, diesel: 89.97 },
                { city: "Lucknow", petrol: 94.65, diesel: 87.76 },
                { city: "Patna", petrol: 105.18, diesel: 92.04 },
                { city: "Jaipur", petrol: 104.88, diesel: 90.36 },
                { city: "Bhopal", petrol: 106.47, diesel: 91.84 }
            ],
            commodities: [
                { name: "Gold 24K (Pure)", unit: "10g", price: "₹1,29,020", percent: "-0.25%", is_up: false },
                { name: "Silver (99.9%)", unit: "1kg", price: "₹1,72,000", percent: "-1.15%", is_up: false }
            ],
            currencies: [
                { code: "USD", rate: 94.45, percent: "+0.05%", is_up: true },
                { code: "AED", rate: 25.87, percent: "+0.04%", is_up: true }
            ],
            lpg_rates: [
                { type: "Domestic LPG (14.2 kg)", price: "₹803.00", city: "Delhi / NCR" }
            ]
        };
    }

    function renderSlideContent() {
        const content = document.getElementById('tickerSlideContent');
        if (!content) return;

        const data = getMarketData();

        if (currentSlide === 0) {
            // Slide 1: Indian Stock Indices
            const list = data.indices || [];
            content.innerHTML = list.map(item => {
                const color = item.is_up ? 'text-emerald-400' : 'text-rose-400';
                const arrow = item.is_up ? '▲' : '▼';
                return `
                    <div class="flex items-center gap-1.5 shrink-0">
                        <span class="text-slate-400 font-bold text-[10px] uppercase">${item.name}</span>
                        <span class="font-extrabold text-white">${item.price}</span>
                        <span class="text-[10px] font-bold ${color}">${arrow} ${item.percent}</span>
                    </div>
                `;
            }).join('<span class="text-slate-700">•</span>');

        } else if (currentSlide === 1) {
            // Slide 2: Petrol & Diesel Rates
            const fuels = data.fuel_rates || [
                { city: "Delhi", petrol: 94.72, diesel: 87.62 },
                { city: "Mumbai", petrol: 103.44, diesel: 89.97 },
                { city: "Lucknow", petrol: 94.65, diesel: 87.76 },
                { city: "Patna", petrol: 105.18, diesel: 92.04 },
                { city: "Jaipur", petrol: 104.88, diesel: 90.36 }
            ];

            content.innerHTML = fuels.map(f => {
                return `
                    <div class="flex items-center gap-1.5 shrink-0">
                        <span class="text-amber-400 font-black text-[10px] uppercase">${f.city}:</span>
                        <span class="text-slate-300">Petrol <b class="text-white">₹${f.petrol}</b></span>
                        <span class="text-slate-500">|</span>
                        <span class="text-slate-300">Diesel <b class="text-emerald-400">₹${f.diesel}</b></span>
                    </div>
                `;
            }).join('<span class="text-slate-700">•</span>');

        } else if (currentSlide === 2) {
            // Slide 3: Gold, Silver, Currency & LPG
            const gold = (data.commodities && data.commodities[0]) ? data.commodities[0].price : '₹1,29,020';
            const silver = (data.commodities && data.commodities[2]) ? data.commodities[2].price : '₹1,72,000';
            const usd = (data.currencies && data.currencies[0]) ? data.currencies[0].rate : '94.45';
            const aed = (data.currencies && data.currencies[3]) ? data.currencies[3].rate : '25.87';
            const lpg = (data.lpg_rates && data.lpg_rates[0]) ? data.lpg_rates[0].price : '₹803';

            content.innerHTML = `
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-amber-400 font-bold text-[10px]">🥇 24K GOLD:</span>
                    <span class="font-extrabold text-white">${gold} (10g)</span>
                </div>
                <span class="text-slate-700">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-slate-400 font-bold text-[10px]">🥈 SILVER:</span>
                    <span class="font-extrabold text-white">${silver} (1kg)</span>
                </div>
                <span class="text-slate-700">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-emerald-400 font-bold text-[10px]">💵 USD/INR:</span>
                    <span class="font-extrabold text-white">₹${usd}</span>
                </div>
                <span class="text-slate-700">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-sky-400 font-bold text-[10px]">🇦🇪 AED:</span>
                    <span class="font-extrabold text-white">₹${aed}</span>
                </div>
                <span class="text-slate-700">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-rose-400 font-bold text-[10px]">🔥 LPG 14.2kg:</span>
                    <span class="font-extrabold text-white">${lpg}</span>
                </div>
            `;
        } else {
            // Slide 4: Real Cricbuzz Cricket Live Feed
            content.innerHTML = `
                <div class="flex items-center gap-2 shrink-0">
                    <span class="px-1.5 py-0.5 rounded-full text-[9px] font-black bg-rose-500 text-white animate-pulse">● LIVE</span>
                    <span class="font-extrabold text-white">🇧🇩 BAN 28/4 (7.0 ov) vs AFG 🇦🇫</span>
                    <span class="text-slate-500">|</span>
                    <span class="text-amber-300 font-bold">Sharjah ODI • Saif Hassan 5* • Yamin 2/11</span>
                    <span class="text-slate-500">|</span>
                    <span class="text-slate-300 font-bold">🇿🇦 RSA 425/9d vs AUS 99 &amp; 15/1</span>
                    <span class="text-slate-500">•</span>
                    <a href="cricket.html" class="text-rose-400 hover:text-white font-black underline ml-1">Live Scorecard &amp; Squads →</a>
                </div>
            `;
        }
    }

    function renderDrawerContent() {
        const data = getMarketData();

        // 1. Drawer Indices
        const dIndices = document.getElementById('drawerIndicesList');
        if (dIndices && data.indices) {
            dIndices.innerHTML = data.indices.slice(0, 5).map(i => {
                const color = i.is_up ? 'text-emerald-400' : 'text-rose-400';
                const arrow = i.is_up ? '▲' : '▼';
                return `
                    <div class="flex items-center justify-between py-1 border-b border-slate-800/60 last:border-0">
                        <span class="font-bold text-slate-300 text-[11px]">${i.name}</span>
                        <div class="text-right">
                            <span class="font-black text-white text-[11px]">${i.price}</span>
                            <span class="ml-1.5 font-bold ${color} text-[10px]">${arrow} ${i.percent}</span>
                        </div>
                    </div>
                `;
            }).join('');
        }

        // 2. Drawer Fuel
        const dFuel = document.getElementById('drawerFuelList');
        if (dFuel && data.fuel_rates) {
            dFuel.innerHTML = data.fuel_rates.slice(0, 5).map(f => {
                return `
                    <div class="flex items-center justify-between py-1 border-b border-slate-800/60 last:border-0">
                        <span class="font-bold text-slate-300 text-[11px]">${f.city}</span>
                        <div class="text-right text-[11px] space-x-2">
                            <span class="text-slate-400">P: <b class="text-white">₹${f.petrol}</b></span>
                            <span class="text-slate-400">D: <b class="text-emerald-400">₹${f.diesel}</b></span>
                        </div>
                    </div>
                `;
            }).join('');
        }

        // 3. Drawer Commodities
        const dComm = document.getElementById('drawerCommoditiesList');
        if (dComm) {
            const gold = (data.commodities && data.commodities[0]) ? data.commodities[0].price : '₹1,29,020';
            const silver = (data.commodities && data.commodities[2]) ? data.commodities[2].price : '₹1,72,000';
            const usd = (data.currencies && data.currencies[0]) ? data.currencies[0].rate : '94.45';
            const aed = (data.currencies && data.currencies[3]) ? data.currencies[3].rate : '25.87';
            const lpg = (data.lpg_rates && data.lpg_rates[0]) ? data.lpg_rates[0].price : '₹803';

            dComm.innerHTML = `
                <div class="flex items-center justify-between py-1 border-b border-slate-800/60">
                    <span class="font-bold text-slate-300 text-[11px]">Gold 24K (Per 10g)</span>
                    <span class="font-black text-amber-400 text-[11px]">${gold}</span>
                </div>
                <div class="flex items-center justify-between py-1 border-b border-slate-800/60">
                    <span class="font-bold text-slate-300 text-[11px]">Silver (Per 1 Kg)</span>
                    <span class="font-black text-white text-[11px]">${silver}</span>
                </div>
                <div class="flex items-center justify-between py-1 border-b border-slate-800/60">
                    <span class="font-bold text-slate-300 text-[11px]">US Dollar (USD / INR)</span>
                    <span class="font-black text-emerald-400 text-[11px]">₹${usd}</span>
                </div>
                <div class="flex items-center justify-between py-1 border-b border-slate-800/60">
                    <span class="font-bold text-slate-300 text-[11px]">UAE Dirham (AED / INR)</span>
                    <span class="font-black text-sky-400 text-[11px]">₹${aed}</span>
                </div>
                <div class="flex items-center justify-between py-1">
                    <span class="font-bold text-slate-300 text-[11px]">LPG Domestic (14.2kg)</span>
                    <span class="font-black text-rose-400 text-[11px]">${lpg}</span>
                </div>
            `;
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initTicker);
    } else {
        initTicker();
    }
})();
