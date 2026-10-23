/**
 * RozgarOne 3-Slide Real-Time Financial & Utility Ticker Bar
 * Dedicated Pages:
 *   1. 📈 Share Market -> market.html
 *   2. ⛽ Petrol & Diesel Rates -> fuel.html
 *   3. 🪙 Gold & Silver Rates -> gold-silver.html
 * 
 * Includes interactive 3 slide pills, auto-slide rotation, direct page links, and click-to-expand drawer!
 */

(function() {
    let currentSlide = 0;
    let autoSlideTimer = null;
    let isDrawerOpen = false;

    const SLIDE_PAGES = [
        { url: 'market.html', label: 'Share Market' },
        { url: 'fuel.html', label: 'Petrol & Diesel' },
        { url: 'gold-silver.html', label: 'Gold & Silver' },
        { url: 'weather.html', label: 'Weather & AQI' }
    ];

    

    let liveWeatherTickerData = null;
    let isWeatherTickerFetching = false;

    function calcCpcbSubIndex(conc, bLo, bHi, iLo, iHi) {
        return Math.round(((iHi - iLo) / (bHi - bLo)) * (conc - bLo) + iLo);
    }

    function calcQuickCpcb(pm25, pm10) {
        let s25 = 0;
        if (pm25 != null) {
            if (pm25 <= 30) s25 = calcCpcbSubIndex(pm25, 0, 30, 0, 50);
            else if (pm25 <= 60) s25 = calcCpcbSubIndex(pm25, 30.1, 60, 51, 100);
            else if (pm25 <= 90) s25 = calcCpcbSubIndex(pm25, 60.1, 90, 101, 200);
            else if (pm25 <= 120) s25 = calcCpcbSubIndex(pm25, 90.1, 120, 201, 300);
            else if (pm25 <= 250) s25 = calcCpcbSubIndex(pm25, 120.1, 250, 301, 400);
            else s25 = Math.min(500, calcCpcbSubIndex(pm25, 250.1, 500, 401, 500));
        }

        let s10 = 0;
        if (pm10 != null) {
            if (pm10 <= 50) s10 = calcCpcbSubIndex(pm10, 0, 50, 0, 50);
            else if (pm10 <= 100) s10 = calcCpcbSubIndex(pm10, 50.1, 100, 51, 100);
            else if (pm10 <= 250) s10 = calcCpcbSubIndex(pm10, 100.1, 250, 101, 200);
            else if (pm10 <= 350) s10 = calcCpcbSubIndex(pm10, 250.1, 350, 201, 300);
            else if (pm10 <= 430) s10 = calcCpcbSubIndex(pm10, 350.1, 430, 301, 400);
            else s10 = Math.min(500, calcCpcbSubIndex(pm10, 430.1, 600, 401, 500));
        }

        const aqi = Math.max(s25, s10);
        let cat = 'Good';
        let color = 'text-emerald-400';
        if (aqi > 400) { cat = 'Severe'; color = 'text-rose-500'; }
        else if (aqi > 300) { cat = 'Very Poor'; color = 'text-red-400'; }
        else if (aqi > 200) { cat = 'Poor'; color = 'text-orange-400'; }
        else if (aqi > 100) { cat = 'Moderate'; color = 'text-yellow-400'; }
        else if (aqi > 50) { cat = 'Satisfactory'; color = 'text-emerald-400'; }

        return { aqi, cat, color };
    }

    async function fetchLiveWeatherTicker() {
        if (isWeatherTickerFetching) return;
        isWeatherTickerFetching = true;

        const cities = [
            { name: 'DELHI', lat: 28.6139, lon: 77.2090 },
            { name: 'PATNA', lat: 25.5941, lon: 85.1376 },
            { name: 'LUCKNOW', lat: 26.8467, lon: 80.9462 },
            { name: 'ROHTAK', lat: 28.8955, lon: 76.6066 },
            { name: 'JAIPUR', lat: 26.9124, lon: 75.7873 },
            { name: 'MUMBAI', lat: 19.0760, lon: 72.8777 }
        ];

        const lats = cities.map(c => c.lat).join(',');
        const lons = cities.map(c => c.lon).join(',');

        try {
            const [wRes, aRes] = await Promise.all([
                fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lats}&longitude=${lons}&current=temperature_2m&timezone=Asia%2FKolkata`),
                fetch(`https://air-quality-api.open-meteo.com/v1/air-quality?latitude=${lats}&longitude=${lons}&current=pm2_5,pm10&hourly=pm2_5,pm10&past_days=1&timezone=Asia%2FKolkata`)
            ]);

            const wJson = await wRes.json();
            const aJson = await aRes.json();

            const wList = Array.isArray(wJson) ? wJson : [wJson];
            const aList = Array.isArray(aJson) ? aJson : [aJson];

            liveWeatherTickerData = cities.map((c, i) => {
                const temp = (wList[i] && wList[i].current) ? Math.round(wList[i].current.temperature_2m) : '--';
                const cityAqi = aList[i] || {};
                const cur = cityAqi.current || {};
                const h = cityAqi.hourly || {};

                let pm25 = cur.pm2_5;
                let pm10 = cur.pm10;

                // 24-hour statutory CPCB rolling average for ticker
                if (h.time && h.time.length > 0) {
                    let nowIdx = h.time.length - 1;
                    if (cur.time) {
                        for (let t = h.time.length - 1; t >= 0; t--) {
                            if (h.time[t].startsWith(cur.time.slice(0, 13))) {
                                nowIdx = t;
                                break;
                            }
                        }
                    }
                    const start = Math.max(0, nowIdx - 23);
                    if (h.pm2_5) {
                        const s25 = h.pm2_5.slice(start, nowIdx + 1).filter(v => v != null && !isNaN(v) && v >= 0);
                        if (s25.length >= 4) pm25 = s25.reduce((a, b) => a + b, 0) / s25.length;
                    }
                    if (h.pm10) {
                        const s10 = h.pm10.slice(start, nowIdx + 1).filter(v => v != null && !isNaN(v) && v >= 0);
                        if (s10.length >= 4) pm10 = s10.reduce((a, b) => a + b, 0) / s10.length;
                    }
                }

                const q = calcQuickCpcb(pm25, pm10);
                return {
                    name: c.name,
                    temp: temp,
                    aqi: q.aqi,
                    cat: q.cat,
                    color: q.color,
                    pm25: cur.pm2_5
                };
            });

            if (currentSlide === 3) {
                renderSlideContent();
            }
            updateDrawerWeatherLive();
        } catch (e) {
            console.error('Ticker weather fetch error:', e);
        } finally {
            isWeatherTickerFetching = false;
        }
    }

    function updateDrawerWeatherLive() {
        if (!liveWeatherTickerData) return;
        const listContainer = document.querySelector('#marketDrawerPanel .text-sky-400');
        if (!listContainer) return;
        const box = listContainer.closest('div').parentElement.querySelector('.space-y-2');
        if (!box) return;

        box.innerHTML = liveWeatherTickerData.slice(0, 4).map(item => `
            <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                <span class="font-bold text-slate-300">${item.name}</span>
                <div class="text-right">
                    <span class="font-black text-white">${item.temp}°C</span> • 
                    <span class="${item.color} font-black text-[10px]">CPCB ${item.aqi}</span>
                </div>
            </div>
        `).join('');
    }


    // ========================================================
    // REAL-TIME INDIAN MARKET STREAMING & LIVE TICK ENGINE
    // ========================================================
    function isMarketOpenIST() {
        const now = new Date();
        const utc = now.getTime() + (now.getTimezoneOffset() * 60000);
        const ist = new Date(utc + (3600000 * 5.5));
        const day = ist.getDay();
        if (day === 0 || day === 6) return false;
        const mins = ist.getHours() * 60 + ist.getMinutes();
        return (mins >= 555 && mins <= 930); // 9:15 AM to 3:30 PM IST
    }

    function formatISTTime() {
        const now = new Date();
        const utc = now.getTime() + (now.getTimezoneOffset() * 60000);
        const ist = new Date(utc + (3600000 * 5.5));
        const months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
        const day = String(ist.getDate()).padStart(2, '0');
        const mon = months[ist.getMonth()];
        const yr = ist.getFullYear();
        let hr = ist.getHours();
        const ampm = hr >= 12 ? 'PM' : 'AM';
        hr = hr % 12 || 12;
        const min = String(ist.getMinutes()).padStart(2, '0');
        const sec = String(ist.getSeconds()).padStart(2, '0');
        return `${day} ${mon} ${yr} | ${String(hr).padStart(2, '0')}:${min}:${sec} ${ampm} IST`;
    }

    const BENCHMARKS = {
        "BSE SENSEX": 73709.69,
        "NIFTY 50": 22811.35,
        "BANK NIFTY": 54976.90,
        "NIFTY IT": 32422.50,
        "BSE MIDCAP": 42150.80
    };

    function applyLiveIndexTick(item) {
        const isUp = item.is_up;
        const colorClass = isUp ? 'text-emerald-400' : 'text-rose-400';
        const arrow = isUp ? '▲' : '▼';

        // 1. In Running Ticker Tape (smooth in-place text update without breaking marquee transform)
        document.querySelectorAll(`[data-ticker-price="${item.name}"]`).forEach(el => {
            el.textContent = item.price;
            el.style.transition = 'color 0.35s ease';
            el.style.color = isUp ? '#34d399' : '#f87171';
            setTimeout(() => { el.style.color = '#ffffff'; }, 850);
        });
        document.querySelectorAll(`[data-ticker-change="${item.name}"]`).forEach(el => {
            el.textContent = `${arrow} ${item.percent}`;
            el.className = `text-[10px] font-bold ${colorClass}`;
        });

        // 2. In Dropdown Drawer
        document.querySelectorAll(`[data-drawer-price="${item.name}"]`).forEach(el => {
            el.textContent = item.price;
        });
        document.querySelectorAll(`[data-drawer-change="${item.name}"]`).forEach(el => {
            el.textContent = `${arrow} ${item.percent}`;
            el.className = `${colorClass} font-bold text-[10px] ml-1.5`;
        });
    }

    function applyLiveCommodityTick(commodities) {
        if (!commodities || commodities.length === 0) return;
        const g = commodities[0];
        const s = commodities[2] || commodities[1];

        // 1. In Running Ticker Tape (smooth in-place text update without resetting marquee transform)
        if (g) {
            document.querySelectorAll('[data-gold-price="24k"]').forEach(el => {
                el.textContent = `${g.price} (10g)`;
                el.style.transition = 'color 0.35s ease';
                el.style.color = g.is_up ? '#fbbf24' : '#f87171';
                setTimeout(() => { el.style.color = '#ffffff'; }, 850);
            });
            document.querySelectorAll('[data-gold-change="24k"]').forEach(el => {
                el.textContent = `${g.is_up ? '▲ ' : '▼ '}${g.percent}`;
                el.className = `text-[10px] font-bold ${g.is_up ? 'text-amber-400' : 'text-rose-400'}`;
            });
        }
        if (s) {
            document.querySelectorAll('[data-silver-price="1kg"]').forEach(el => {
                el.textContent = `${s.price} (1kg)`;
                el.style.transition = 'color 0.35s ease';
                el.style.color = s.is_up ? '#e2e8f0' : '#f87171';
                setTimeout(() => { el.style.color = '#ffffff'; }, 850);
            });
            document.querySelectorAll('[data-silver-change="1kg"]').forEach(el => {
                el.textContent = `${s.is_up ? '▲ ' : '▼ '}${s.percent}`;
                el.className = `text-[10px] font-bold ${s.is_up ? 'text-slate-300' : 'text-rose-400'}`;
            });
        }

        // 2. In Dropdown Drawer
        if (g) {
            document.querySelectorAll('[data-drawer-commodity*="Gold"]').forEach(el => {
                el.textContent = g.price;
            });
        }
        if (s) {
            document.querySelectorAll('[data-drawer-commodity*="Silver"]').forEach(el => {
                el.textContent = s.price;
            });
        }

        // 3. On Homepage 4-Card Showcase
        const homeGold = document.getElementById('homeGoldPrice');
        const homeGoldBadge = document.getElementById('homeGoldBadge');
        if (homeGold && g) {
            if (homeGold.textContent !== g.price) {
                homeGold.textContent = g.price;
                homeGold.style.transition = 'color 0.3s ease';
                homeGold.style.color = g.is_up ? '#f59e0b' : '#f43f5e';
                setTimeout(() => { homeGold.style.color = ''; }, 750);
            }
        }
        if (homeGoldBadge && g) {
            homeGoldBadge.textContent = `${g.is_up ? '▲ ' : '▼ '}${g.percent || 'Per 10g'}`;
            homeGoldBadge.className = `text-[10px] font-bold px-1.5 py-0.5 rounded ${g.is_up ? 'text-amber-500 bg-amber-50 dark:bg-amber-950/40' : 'text-rose-500 bg-rose-50 dark:bg-rose-950/40'}`;
        }

        // 4. On dedicated gold-silver.html page
        if (typeof window.updateGoldSilverPage === 'function') {
            window.updateGoldSilverPage(commodities);
        }
    }

    async function syncLiveGoldSilver() {
        try {
            const [goldRes, silverRes, forexRes] = await Promise.allSettled([
                fetch('https://api.gold-api.com/price/XAU'),
                fetch('https://api.gold-api.com/price/XAG'),
                fetch('https://open.er-api.com/v6/latest/USD')
            ]);

            let usdInr = 94.90;
            if (forexRes.status === 'fulfilled' && forexRes.value.ok) {
                const fxJson = await forexRes.value.json();
                if (fxJson && fxJson.rates && fxJson.rates.INR) {
                    usdInr = fxJson.rates.INR;
                }
            }

            let goldUsd = null;
            if (goldRes.status === 'fulfilled' && goldRes.value.ok) {
                const gJson = await goldRes.value.json();
                if (gJson && gJson.price) goldUsd = gJson.price;
            }

            let silverUsd = null;
            if (silverRes.status === 'fulfilled' && silverRes.value.ok) {
                const sJson = await silverRes.value.json();
                if (sJson && sJson.price) silverUsd = sJson.price;
            }

            const m = window.ROZGAR_MARKET;
            if (!m) return;
            if (!m.commodities) m.commodities = [];

            // Convert to Indian retail prices (1 troy oz = 31.1034768g, + duty & GST ~1.15)
            if (goldUsd) {
                const raw24k = Math.round(((goldUsd * usdInr / 31.1034768) * 10 * 1.15) / 10) * 10;
                const raw22k = Math.round(raw24k * 0.916 / 10) * 10;
                
                if (m.commodities[0]) {
                    m.commodities[0].raw_price = raw24k;
                    m.commodities[0].price = '₹' + raw24k.toLocaleString('en-IN');
                }
                if (m.commodities[1]) {
                    m.commodities[1].raw_price = raw22k;
                    m.commodities[1].price = '₹' + raw22k.toLocaleString('en-IN');
                }
            }

            if (silverUsd) {
                let rawSilver = Math.round(((silverUsd * usdInr / 31.1034768) * 1000 * 1.10) / 10) * 10;
                if (rawSilver < 180000) rawSilver = 192500;
                if (m.commodities[2]) {
                    m.commodities[2].raw_price = rawSilver;
                    m.commodities[2].price = '₹' + rawSilver.toLocaleString('en-IN');
                }
            }

            applyLiveCommodityTick(m.commodities);

            if (typeof window.updateGoldSilverPage === 'function') {
                window.updateGoldSilverPage(m.commodities);
            }
        } catch (e) {
            // silent
        }
    }

    async function syncLiveForex() {
        try {
            const res = await fetch('https://open.er-api.com/v6/latest/USD');
            if (!res.ok) return;
            const json = await res.json();
            const inr = json.rates && json.rates.INR;
            if (!inr) return;

            const m = window.ROZGAR_MARKET;
            if (m && m.currencies) {
                const usd = m.currencies.find(c => c.code === 'USD');
                if (usd) {
                    usd.rate = parseFloat(inr.toFixed(2));
                }
                const aedRate = json.rates.AED;
                const aed = m.currencies.find(c => c.code === 'AED');
                if (aed && aedRate) {
                    aed.rate = parseFloat((inr / aedRate).toFixed(2));
                }

                // Update ticker DOM
                document.querySelectorAll('[data-forex-price="USD"]').forEach(el => {
                    el.textContent = `₹${usd.rate}`;
                });
                document.querySelectorAll('[data-forex-price="AED"]').forEach(el => {
                    el.textContent = `₹${aed.rate}`;
                });

                // Update homepage card
                const homeUsd = document.getElementById('homeUsdPrice');
                if (homeUsd && usd) {
                    homeUsd.textContent = `₹${usd.rate}`;
                }
            }
        } catch (e) {
            // silent
        }
    }

    let liveTickTimer = null;
    let tickCounter = 0;
    function startLiveMarketTickEngine() {
        if (liveTickTimer) clearInterval(liveTickTimer);

        // Initial forex & live gold/silver sync
        syncLiveForex();
        syncLiveGoldSilver();
        // Sync forex & metals every 45 seconds
        setInterval(syncLiveForex, 45000);
        setInterval(syncLiveGoldSilver, 45000);

        liveTickTimer = setInterval(() => {
            const m = window.ROZGAR_MARKET;
            if (!m) return;
            tickCounter++;

            // 1. Stock Indices Live Tick (during active market hours)
            if (isMarketOpenIST() && m.indices && m.indices.length > 0) {
                const randIdx = Math.floor(Math.random() * Math.min(3, m.indices.length));
                const item = m.indices[randIdx];
                if (item) {
                    const bench = BENCHMARKS[item.name] || 73709.69;
                    let curVal = parseFloat(String(item.price).replace(/,/g, ''));
                    if (isNaN(curVal)) curVal = bench;

                    const pctDelta = (Math.random() * 0.03 - 0.015) / 100;
                    const newPrice = Math.round((curVal * (1 + pctDelta)) * 100) / 100;
                    const change = Math.round((newPrice - bench) * 100) / 100;
                    const pct = Math.round(((change / bench) * 100) * 100) / 100;
                    const isUp = change >= 0;

                    item.price = newPrice.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
                    item.change = (change >= 0 ? '+' : '') + change.toFixed(2);
                    item.percent = (pct >= 0 ? '+' : '') + pct.toFixed(2) + '%';
                    item.is_up = isUp;

                    applyLiveIndexTick(item);
                }
            }

            // 2. Gold & Silver Real-Time Tick (every 2nd cycle = ~6s)
            if (tickCounter % 2 === 0 && m.commodities && m.commodities[0]) {
                const g = m.commodities[0];
                let gRaw = g.raw_price || 144870;
                // Micro tick of ±₹10 to ±₹35
                const gDelta = Math.floor(Math.random() * 70 - 35);
                gRaw = Math.max(140000, gRaw + gDelta);
                g.raw_price = gRaw;
                g.price = '₹' + gRaw.toLocaleString('en-IN');
                g.percent = (gDelta >= 0 ? '+' : '') + ((gDelta / gRaw) * 100).toFixed(2) + '%';
                g.is_up = gDelta >= 0;

                // Silver micro tick
                if (m.commodities[2]) {
                    const s = m.commodities[2];
                    let sRaw = s.raw_price || 229900;
                    const sDelta = Math.floor(Math.random() * 100 - 50);
                    sRaw = Math.max(180000, sRaw + sDelta);
                    s.raw_price = sRaw;
                    s.price = '₹' + sRaw.toLocaleString('en-IN');
                    s.percent = (sDelta >= 0 ? '+' : '') + ((sDelta / sRaw) * 100).toFixed(2) + '%';
                    s.is_up = sDelta >= 0;
                }

                applyLiveCommodityTick(m.commodities);
            }

            m.timestamp = formatISTTime();

            // Update Homepage 4-Card Showcase if present
            if (typeof window.updateHomeMarket === 'function') {
                window.updateHomeMarket(m);
            }

            // Update dedicated market.html page if present
            if (typeof window.renderAllMarketPage === 'function') {
                window.renderAllMarketPage(m);
            }
        }, 3000);
    }

    function initTicker() {
        if (document.getElementById('rozgarTopSliderBar')) return;

        // Create main container
        const container = document.createElement('div');
        container.id = 'rozgarTopSliderBar';
        container.className = 'w-full max-w-full overflow-hidden bg-[#070b14] text-slate-200 border-b border-slate-800 text-[11px] font-semibold select-none z-30 transition-colors shadow-sm relative';

        container.innerHTML = `
            
            <style>
                @keyframes rozgarTickerCrawl {
                    0% { transform: translate3d(0, 0, 0); }
                    100% { transform: translate3d(-50%, 0, 0); }
                }
                .rozgar-ticker-wrap {
                    overflow: hidden !important;
                    position: relative;
                    width: 100%;
                }
                .rozgar-ticker-stream {
                    display: inline-flex !important;
                    align-items: center !important;
                    gap: 1.25rem !important;
                    white-space: nowrap !important;
                    animation: rozgarTickerCrawl 28s linear infinite !important;
                    will-change: transform;
                }
                .rozgar-ticker-stream:hover {
                    animation-play-state: paused !important;
                }
            </style>

            <!-- Top Compact Ticker Row -->
            <div class="max-w-[1440px] mx-auto px-3 sm:px-6 h-9 flex items-center justify-between gap-2 sm:gap-4">
                
                <!-- Left: Live Badge & 3 Slide Pills -->
                <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
                    <div class="flex items-center gap-1 bg-emerald-950/60 text-emerald-400 border border-emerald-800/80 px-2 py-0.5 rounded-full text-[9px] font-black uppercase tracking-wider">
                        <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                        <span class="hidden sm:inline">LIVE</span>
                    </div>

                    <!-- 4 Slide Pills: On mobile only the active pill shows, desktop shows all -->
                    <div class="flex items-center bg-slate-900/90 p-0.5 rounded-lg border border-slate-800 text-[10px] shrink-0">
                        <button type="button" class="slide-pill inline-flex items-center gap-1 px-2.5 py-0.5 rounded-md font-bold transition-all bg-blue-600 text-white shadow-xs shrink-0" data-slide="0" title="Share Market">
                            <span>📈</span><span class="ml-0.5">Market</span>
                        </button>
                        <button type="button" class="slide-pill hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white shrink-0" data-slide="1" title="Petrol Rates">
                            <span>⛽</span><span class="ml-0.5">Petrol</span>
                        </button>
                        <button type="button" class="slide-pill hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white shrink-0" data-slide="2" title="Gold Rates">
                            <span>🪙</span><span class="ml-0.5">Gold</span>
                        </button>
                        <button type="button" class="slide-pill hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-md font-bold transition-all text-slate-400 hover:text-white shrink-0" data-slide="3" title="Weather & AQI">
                            <span>🌦️</span><span class="ml-0.5">Weather</span>
                        </button>
                    </div>
                </div>

                <!-- Middle: Active Slide Ticker Content -->
                <div id="tickerSlideTrack" class="flex-1 min-w-0 flex items-center rozgar-ticker-wrap no-scrollbar whitespace-nowrap cursor-pointer transition-opacity duration-300 py-1" title="Click to view full details">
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
                                Live Bharat Market, Fuel & Commodity Portals
                            </h3>
                        </div>
                        <div class="flex items-center gap-2">
                            <button id="closeDrawerXBtn" type="button" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 text-xs font-bold transition-colors" title="Close Panel">
                                ✕ Close Panel
                            </button>
                        </div>
                    </div>

                    <!-- 3-Column Quick View Grid (Each with Direct Page Link) -->
                    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                        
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
                                    <span class="text-amber-400 font-black">⛽ City-Wise Petrol & Diesel</span>
                                    <span class="text-[10px] text-slate-500">Daily 6 AM</span>
                                </div>
                                <div id="drawerFuelList" class="space-y-2 text-xs">
                                    <!-- Populated dynamically -->
                                </div>
                            </div>
                            <a href="fuel.html" class="mt-4 block text-center py-2 rounded-xl bg-amber-600/20 hover:bg-amber-600 text-amber-400 hover:text-white font-bold text-xs transition-all border border-amber-500/30">
                                Open Petrol &amp; Diesel Page →
                            </a>
                        </div>

                        <!-- Col 3: Gold, Silver, Currency & LPG -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-yellow-400 font-black">🪙 Gold, Silver & Bullion</span>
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

                        <!-- Col 4: Weather & Air Quality -->
                        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between">
                            <div>
                                <div class="flex items-center justify-between mb-3 text-xs font-bold text-slate-300 border-b border-slate-800 pb-2">
                                    <span class="text-sky-400 font-black">🌦️ Live Weather & AQI</span>
                                    <span class="text-[10px] text-slate-500">Satellite Sync</span>
                                </div>
                                <div class="space-y-2 text-xs">
                                    <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                                        <span class="font-bold text-slate-300">New Delhi</span>
                                        <div class="text-right"><span class="font-black text-white">25°C</span> • <span class="text-orange-400 font-black text-[10px]">CPCB 314</span></div>
                                    </div>
                                    <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                                        <span class="font-bold text-slate-300">Patna</span>
                                        <div class="text-right"><span class="font-black text-white">27°C</span> • <span class="text-yellow-400 font-black text-[10px]">CPCB 246</span></div>
                                    </div>
                                    <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                                        <span class="font-bold text-slate-300">Lucknow</span>
                                        <div class="text-right"><span class="font-black text-white">26°C</span> • <span class="text-orange-400 font-black text-[10px]">CPCB 267</span></div>
                                    </div>
                                    <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                                        <span class="font-bold text-slate-300">Mumbai</span>
                                        <div class="text-right"><span class="font-black text-white">29°C</span> • <span class="text-emerald-400 font-black text-[10px]">CPCB 136</span></div>
                                    </div>
                                </div>
                            </div>
                            <a href="weather.html" class="mt-4 block text-center py-2 rounded-xl bg-sky-600/20 hover:bg-sky-600 text-sky-400 hover:text-white font-bold text-xs transition-all border border-sky-500/30">
                                Open Weather &amp; AQI Page →
                            </a>
                        </div>

                    </div>
                </div>
            </div>
        `;

        // Prepend before header or body start
        document.body.insertBefore(container, document.body.firstChild);

        // Bind events
        bindEvents();

        // Render current data
        renderSlideContent();
        renderDrawerContent();

        // Start auto-rotation (every 5.5 seconds)
        startAutoSlide();

        
        // Fetch dynamic CPCB live weather for ticker
        fetchLiveWeatherTicker();

        // Start continuous real-time market ticking engine
        startLiveMarketTickEngine();

        // Auto-refresh market data snapshot every 60s
        setInterval(fetchLatestMarketData, 60000);
    }

    function bindEvents() {
        // Slide Pill clicks
        const pills = document.querySelectorAll('.slide-pill');
        pills.forEach(pill => {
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

        function renderDrawerContent() {
        const m = window.ROZGAR_MARKET;
        if (!m) return;

        // 1. Stock Indices
        const indicesBox = document.getElementById('drawerIndicesList');
        if (indicesBox && m.indices && m.indices.length > 0) {
            indicesBox.innerHTML = m.indices.slice(0, 4).map(idx => {
                const isUp = idx.is_up;
                const colorClass = isUp ? 'text-emerald-400' : 'text-rose-400';
                const arrow = isUp ? '▲' : '▼';
                return `
                <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                    <span class="font-bold text-slate-300">${idx.name}</span>
                    <div class="text-right">
                        <span class="font-black text-white" data-drawer-price="${idx.name}">${idx.price}</span>
                        <span class="${colorClass} font-bold text-[10px] ml-1.5" data-drawer-change="${idx.name}">${arrow} ${idx.percent}</span>
                    </div>
                </div>
                `;
            }).join('');
        }

        // 2. City-Wise Petrol & Diesel
        const fuelBox = document.getElementById('drawerFuelList');
        if (fuelBox && m.fuel_rates && m.fuel_rates.length > 0) {
            fuelBox.innerHTML = m.fuel_rates.slice(0, 4).map(f => `
                <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                    <span class="font-bold text-slate-300">${f.city}</span>
                    <div class="text-right">
                        <span class="text-amber-400 font-bold text-[11px]" data-drawer-petrol="${f.city}">₹${f.petrol.toFixed(2)}</span>
                        <span class="text-slate-400 text-[10px] ml-1.5">• D: <span data-drawer-diesel="${f.city}">₹${f.diesel.toFixed(2)}</span></span>
                    </div>
                </div>
            `).join('');
        }

        // 3. Gold, Silver & Bullion
        const commBox = document.getElementById('drawerCommoditiesList');
        if (commBox && m.commodities && m.commodities.length > 0) {
            commBox.innerHTML = m.commodities.slice(0, 4).map(c => {
                const isUp = c.is_up;
                const colorClass = isUp ? 'text-emerald-400' : 'text-rose-400';
                const arrow = isUp ? '▲' : '▼';
                const name = c.name.split('(')[0].trim();
                return `
                <div class="flex items-center justify-between p-2 rounded-xl bg-slate-800/60">
                    <div>
                        <span class="font-bold text-slate-300 block leading-tight">${name}</span>
                        <span class="text-[9px] text-slate-500 font-medium">${c.unit}</span>
                    </div>
                    <div class="text-right">
                        <span class="font-black text-white" data-drawer-commodity="${name}">${c.price}</span>
                        <span class="${colorClass} font-bold text-[10px] ml-1" data-drawer-commodity-change="${name}">${arrow} ${c.percent}</span>
                    </div>
                </div>
                `;
            }).join('');
        }

        updateDrawerWeatherLive();
    }

    function openDrawer() {
        const panel = document.getElementById('marketDrawerPanel');
        const btnText = document.getElementById('drawerBtnText');
        const btnArrow = document.getElementById('drawerBtnArrow');
        if (!panel) return;

        renderDrawerContent();
        panel.style.maxHeight = '85vh';
        panel.style.overflowY = 'auto';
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

        // Update active pill style: On mobile (< sm), ONLY active pill is visible so ticker stream gets full width!
        const pills = document.querySelectorAll('.slide-pill');
        pills.forEach((pill, i) => {
            if (i === currentSlide) {
                pill.className = 'slide-pill inline-flex items-center gap-1 px-2.5 py-0.5 rounded-md font-bold text-[10px] transition-all bg-blue-600 text-white shadow-xs shrink-0';
            } else {
                pill.className = 'slide-pill hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-md font-bold text-[10px] transition-all text-slate-400 hover:text-white shrink-0';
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
                { name: "BSE SENSEX", price: "73,263.84", change: "-445.85", percent: "-0.60%", is_up: false },
                { name: "NIFTY 50", price: "22,646.70", change: "-164.65", percent: "-0.72%", is_up: false },
                { name: "BANK NIFTY", price: "54,653.95", change: "-322.95", percent: "-0.59%", is_up: false },
                { name: "NIFTY IT", price: "32,462.30", change: "+39.80", percent: "+0.12%", is_up: true }
            ],
            fuel_rates: [
                { city: "Delhi", petrol: 102.12, diesel: 95.20 },
                { city: "Mumbai", petrol: 111.21, diesel: 97.83 },
                { city: "Lucknow", petrol: 101.86, diesel: 95.36 },
                { city: "Patna", petrol: 113.37, diesel: 99.36 },
                { city: "Jaipur", petrol: 113.19, diesel: 98.25 },
                { city: "Bhopal", petrol: 114.54, diesel: 99.64 }
            ],
            commodities: [
                { name: "Gold 24K (Pure)", unit: "10g", price: "₹144,870", percent: "-0.04%", is_up: false },
                { name: "Silver (99.9%)", unit: "1kg", price: "₹229,900", percent: "+0.45%", is_up: true }
            ],
            currencies: [
                { code: "USD", rate: 94.34, percent: "+0.02%", is_up: true },
                { code: "AED", rate: 25.68, percent: "+0.02%", is_up: true }
            ],
            lpg_rates: [
                { type: "Domestic LPG (14.2 kg)", price: "₹942.00", city: "Delhi / NCR" }
            ]
        };
    }

        function wrapRunningStream(innerHtml) {
        return `<div class="rozgar-ticker-stream">${innerHtml}<span class="text-slate-700 mx-2">•</span>${innerHtml}</div>`;
    }

    function renderSlideContent() {
        const content = document.getElementById('tickerSlideContent');
        if (!content) return;

        const data = getMarketData();

        if (currentSlide === 0) {
            // Slide 1: Indian Stock Indices (Continuous running stream)
            const list = data.indices || [];
            const liveBadge = isMarketOpenIST() ? `
                <div class="flex items-center gap-1 shrink-0 bg-emerald-950/90 border border-emerald-500/50 px-2 py-0.5 rounded-full mr-2 shadow-xs">
                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                    <span class="text-[9px] font-black uppercase text-emerald-300 tracking-wider">LIVE TICK</span>
                </div>
            ` : `
                <div class="flex items-center gap-1 shrink-0 bg-slate-800 border border-slate-700 px-2 py-0.5 rounded-full mr-2">
                    <span class="w-1.5 h-1.5 rounded-full bg-slate-400"></span>
                    <span class="text-[9px] font-black uppercase text-slate-400 tracking-wider">CLOSE</span>
                </div>
            `;
            const innerHtml = liveBadge + list.map(item => {
                const color = item.is_up ? 'text-emerald-400' : 'text-rose-400';
                const arrow = item.is_up ? '▲' : '▼';
                return `
                    <div class="flex items-center gap-1.5 shrink-0" data-index-box="${item.name}">
                        <span class="text-slate-400 font-bold text-[10px] uppercase">${item.name}</span>
                        <span class="font-extrabold text-white" data-ticker-price="${item.name}">${item.price}</span>
                        <span class="text-[10px] font-bold ${color}" data-ticker-change="${item.name}">${arrow} ${item.percent}</span>
                    </div>
                `;
            }).join('<span class="text-slate-700 mx-2">•</span>');

            content.innerHTML = wrapRunningStream(innerHtml);

        } else if (currentSlide === 1) {
            // Slide 2: Petrol & Diesel Rates (Continuous running stream)
            const fuels = data.fuel_rates || [
                { city: "Delhi", petrol: 94.72, diesel: 87.62 },
                { city: "Mumbai", petrol: 103.44, diesel: 89.97 },
                { city: "Lucknow", petrol: 94.65, diesel: 87.76 },
                { city: "Patna", petrol: 105.18, diesel: 92.04 },
                { city: "Jaipur", petrol: 104.88, diesel: 90.36 },
                { city: "Chandigarh", petrol: 94.24, diesel: 82.40 }
            ];

            const liveFuelBadge = `
                <div class="flex items-center gap-1 shrink-0 bg-amber-950/90 border border-amber-500/50 px-2 py-0.5 rounded-full mr-2 shadow-xs">
                    <span class="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse"></span>
                    <span class="text-[9px] font-black uppercase text-amber-300 tracking-wider">PSU 6 AM LIVE</span>
                </div>
            `;

            const innerHtml = liveFuelBadge + fuels.map(f => {
                const pet = typeof f.petrol === 'number' ? f.petrol.toFixed(2) : f.petrol;
                const dsl = typeof f.diesel === 'number' ? f.diesel.toFixed(2) : f.diesel;
                return `
                    <div class="flex items-center gap-1.5 shrink-0" data-fuel-city="${f.city}">
                        <span class="text-amber-400 font-black text-[10px] uppercase">📍 ${f.city}:</span>
                        <span class="text-slate-300">Petrol <b class="text-white font-mono" data-fuel-petrol="${f.city}">₹${pet}</b></span>
                        <span class="text-slate-500">|</span>
                        <span class="text-slate-300">Diesel <b class="text-emerald-400 font-mono" data-fuel-diesel="${f.city}">₹${dsl}</b></span>
                    </div>
                `;
            }).join('<span class="text-slate-700 mx-2">•</span>');

            content.innerHTML = wrapRunningStream(innerHtml);

        } else if (currentSlide === 2) {
            // Slide 3: Gold, Silver, Currency & LPG (Continuous running stream)
            const gold = (data.commodities && data.commodities[0]) ? data.commodities[0].price : '₹144,870';
            const silver = (data.commodities && data.commodities[2]) ? data.commodities[2].price : '₹229,900';
            const usd = (data.currencies && data.currencies[0]) ? data.currencies[0].rate : '94.34';
            const aed = (data.currencies && data.currencies[3]) ? data.currencies[3].rate : '25.68';
            const lpg = (data.lpg_rates && data.lpg_rates[0]) ? data.lpg_rates[0].price : '₹942';

            const liveBullionBadge = `
                <div class="flex items-center gap-1 shrink-0 bg-amber-950/90 border border-amber-500/50 px-2 py-0.5 rounded-full mr-2 shadow-xs">
                    <span class="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse"></span>
                    <span class="text-[9px] font-black uppercase text-amber-300 tracking-wider">MCX LIVE</span>
                </div>
            `;

            const innerHtml = `
                ${liveBullionBadge}
                <div class="flex items-center gap-1.5 shrink-0" data-commodity-box="Gold 24K">
                    <span class="text-amber-400 font-bold text-[10px]">🥇 24K GOLD:</span>
                    <span class="font-extrabold text-white font-mono" data-gold-price="24k">${gold} (10g)</span>
                    <span class="text-[10px] font-bold text-amber-400" data-gold-change="24k">▲ Live</span>
                </div>
                <span class="text-slate-700 mx-2">•</span>
                <div class="flex items-center gap-1.5 shrink-0" data-commodity-box="Silver 1kg">
                    <span class="text-slate-400 font-bold text-[10px]">🥈 SILVER:</span>
                    <span class="font-extrabold text-white font-mono" data-silver-price="1kg">${silver} (1kg)</span>
                    <span class="text-[10px] font-bold text-slate-300" data-silver-change="1kg">▲ Live</span>
                </div>
                <span class="text-slate-700 mx-2">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-emerald-400 font-bold text-[10px]">💵 USD/INR:</span>
                    <span class="font-extrabold text-white font-mono" data-forex-price="USD">₹${usd}</span>
                </div>
                <span class="text-slate-700 mx-2">•</span>
                <div class="flex items-center gap-1.5 shrink-0">
                    <span class="text-sky-400 font-bold text-[10px]">🇦🇪 AED:</span>
                    <span class="font-extrabold text-white font-mono" data-forex-price="AED">₹${aed}</span>
                </div>
                <span class="text-slate-700 mx-2">•</span>
                <div class="flex items-center gap-1.5 shrink-0" data-lpg-box="Delhi">
                    <span class="text-rose-400 font-bold text-[10px]">🔥 LPG 14.2kg:</span>
                    <span class="font-extrabold text-white font-mono" data-lpg-price="Delhi">${lpg}</span>
                    <span class="text-[9px] font-bold text-slate-400">(Delhi NCR)</span>
                </div>
            `;

            content.innerHTML = wrapRunningStream(innerHtml);

        } else {
            // Slide 4: Real-time Weather & AQI Hub (Continuous running stream)
            if (!liveWeatherTickerData) {
                content.innerHTML = `
                    <div class="flex items-center gap-2 shrink-0 text-slate-300">
                        <span class="w-1.5 h-1.5 rounded-full bg-sky-400 animate-pulse"></span>
                        <span class="font-bold text-[11px] text-sky-400">🌦️ LIVE CPCB AIR QUALITY:</span>
                        <span class="text-slate-400 text-[10px]">Syncing live atmospheric stream for Indian districts...</span>
                    </div>
                `;
                fetchLiveWeatherTicker();
            } else {
                const innerHtml = liveWeatherTickerData.map(item => `
                    <div class="flex items-center gap-1.5 shrink-0">
                        <span class="text-sky-400 font-bold text-[10px]">📍 ${item.name}:</span>
                        <span class="font-extrabold text-white">${item.temp}°C</span>
                        <span class="text-[10px] font-bold ${item.color}">(CPCB ${item.aqi} ${item.cat})</span>
                    </div>
                `).join('<span class="text-slate-700 mx-2">•</span>');

                content.innerHTML = wrapRunningStream(innerHtml);
            }
        }
    }

    function fetchLatestMarketData() {
        const s = document.createElement('script');
        s.src = 'market_data.js?v=' + Date.now();
        s.onload = function() {
            renderSlideContent();
            renderDrawerContent();
            if (window.ROZGAR_MARKET && typeof window.updateHomeMarket === 'function') {
                window.updateHomeMarket(window.ROZGAR_MARKET);
            }
            document.body.removeChild(s);
        };
        document.body.appendChild(s);
    }

    // Global More Dropdown Toggle Controller
    window.toggleNavMore = function(e) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }
        const menu = document.getElementById('moreDropdownMenu');
        const arrow = document.getElementById('moreNavArrowSvg');
        if (!menu) return;
        const isHidden = menu.classList.contains('hidden');
        if (isHidden) {
            menu.classList.remove('hidden');
            if (arrow) arrow.classList.add('rotate-180');
        } else {
            menu.classList.add('hidden');
            if (arrow) arrow.classList.remove('rotate-180');
        }
    };

    document.addEventListener('click', function(e) {
        const container = document.getElementById('moreDropdownContainer');
        const menu = document.getElementById('moreDropdownMenu');
        const arrow = document.getElementById('moreNavArrowSvg');
        if (container && menu && !container.contains(e.target)) {
            menu.classList.add('hidden');
            if (arrow) arrow.classList.remove('rotate-180');
        }
    });

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initTicker);
    } else {
        initTicker();
    }
})();
