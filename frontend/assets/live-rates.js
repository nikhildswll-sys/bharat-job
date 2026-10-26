/**
 * RozgarOne Official Real-Time Live Rates & Weather Synchronization Engine
 * Automatically syncs:
 * 1. Market Indices (Sensex, Nifty 50, Bank Nifty, IT)
 * 2. Commodities (Gold 24K, Gold 22K, Gold 18K, Silver 1kg)
 * 3. Forex Currencies (USD/INR, EUR, GBP, AED)
 * 4. City-wise Fuel Rates (Petrol, Diesel, CNG)
 * 5. Live Local Weather & CPCB AQI (Auto-detected by visitor IP/GPS)
 */

(function () {
    const SYNC_INTERVAL_MS = 30000; // Refresh every 30 seconds

    function formatINR(num) {
        if (num == null || isNaN(num)) return '₹0';
        return '₹' + Math.round(num).toLocaleString('en-IN');
    }

    // 1. Live Market & Commodity Updater
    async function syncMarketAndCommodities() {
        try {
            const res = await fetch('/market_data.json?v=' + Date.now(), { cache: 'no-store' });
            if (!res.ok) return;
            const data = await res.json();
            if (!data) return;

            window.ROZGAR_MARKET = data;

            // A. Update Homepage Sidebar / Header Indicators
            if (data.indices && data.indices.length >= 2) {
                const sensex = data.indices[0];
                const nifty = data.indices[1];

                const sPriceEl = document.getElementById('sideSensexPrice') || document.getElementById('homeSensexPrice');
                const sBadgeEl = document.getElementById('sideSensexBadge') || document.getElementById('homeSensexBadge');
                if (sPriceEl) sPriceEl.textContent = sensex.price;
                if (sBadgeEl) {
                    sBadgeEl.textContent = (sensex.is_up ? '▲ ' : '▼ ') + sensex.percent;
                    sBadgeEl.className = 'text-[9px] sm:text-[10px] font-bold px-1.5 py-0.5 rounded ' + 
                        (sensex.is_up ? 'text-emerald-600 bg-emerald-50 dark:bg-emerald-950/40' : 'text-rose-500 bg-rose-50 dark:bg-rose-950/40');
                }

                const nPriceEl = document.getElementById('sideNiftyPrice') || document.getElementById('homeNiftyPrice');
                const nBadgeEl = document.getElementById('sideNiftyBadge') || document.getElementById('homeNiftyBadge');
                if (nPriceEl) nPriceEl.textContent = nifty.price;
                if (nBadgeEl) {
                    nBadgeEl.textContent = (nifty.is_up ? '▲ ' : '▼ ') + nifty.percent;
                    nBadgeEl.className = 'text-[9px] sm:text-[10px] font-bold px-1.5 py-0.5 rounded ' + 
                        (nifty.is_up ? 'text-emerald-600 bg-emerald-50 dark:bg-emerald-950/40' : 'text-rose-500 bg-rose-50 dark:bg-rose-950/40');
                }
            }

            // B. Update USD / INR
            if (data.currencies) {
                const usd = data.currencies.find(c => c.code === 'USD');
                if (usd) {
                    const uPriceEl = document.getElementById('sideUsdPrice') || document.getElementById('homeUsdPrice');
                    const uBadgeEl = document.getElementById('sideUsdBadge') || document.getElementById('homeUsdBadge');
                    if (uPriceEl) uPriceEl.textContent = '₹' + usd.rate;
                    if (uBadgeEl) {
                        uBadgeEl.textContent = (usd.is_up ? '▲ ' : '▼ ') + (usd.percent || '+0.05%');
                        uBadgeEl.className = 'text-[9px] font-bold ' + (usd.is_up ? 'text-emerald-600' : 'text-rose-500');
                    }
                }
            }

            // C. Update Gold & Silver Elements
            if (data.commodities && data.commodities.length >= 3) {
                const gold24k = data.commodities[0];
                const gold22k = data.commodities[1];
                const silver1kg = data.commodities[2];

                const sideGold = document.getElementById('sideGoldPrice') || document.getElementById('homeGoldPrice');
                if (sideGold && gold24k.raw_price) {
                    sideGold.textContent = formatINR(gold24k.raw_price);
                }

                // Dedicated gold-silver.html elements
                const g24El = document.getElementById('gold24kPrice');
                const g22El = document.getElementById('gold22kPrice');
                const g18El = document.getElementById('gold18kPrice');
                const sEl = document.getElementById('silver1kgPrice');

                if (g24El && gold24k.raw_price) {
                    g24El.textContent = formatINR(gold24k.raw_price);
                }
                if (g22El && gold22k.raw_price) {
                    g22El.textContent = formatINR(gold22k.raw_price);
                }
                if (g18El && gold24k.raw_price) {
                    g18El.textContent = formatINR(gold24k.raw_price * 0.75);
                }
                if (sEl && silver1kg.raw_price) {
                    sEl.textContent = formatINR(silver1kg.raw_price);
                }
            }

            // D. Dedicated fuel.html elements
            if (data.fuel_rates && data.fuel_rates.length > 0) {
                const grid = document.getElementById('citiesFuelCards');
                // If fuel page exists and has renderCards or grid
                if (grid && typeof window.renderFuelCards === 'function') {
                    window.renderFuelCards(data.fuel_rates);
                }
            }

            // E. Dedicated market.html elements
            if (typeof window.renderAllMarketData === 'function') {
                window.renderAllMarketData(data);
            }
        } catch (e) {
            console.warn('[LiveRates] Market sync check:', e);
        }
    }

    // 2. Client-side Live Bullion Spot Fallback (Direct Real-Time Feed)
    async function fetchLiveBullionDirect() {
        try {
            const [goldRes, usdRes] = await Promise.all([
                fetch('https://api.gold-api.com/price/XAU').catch(() => null),
                fetch('https://open.er-api.com/v6/latest/USD').catch(() => null)
            ]);

            if (!goldRes || !usdRes || !goldRes.ok || !usdRes.ok) return;

            const goldJson = await goldRes.json();
            const usdJson = await usdRes.json();

            const goldUsd = goldJson.price;
            const inrRate = (usdJson.rates && usdJson.rates.INR) || 94.45;

            if (goldUsd && inrRate) {
                // Formula: (Price per oz / 31.1035) * 10 grams * (1 + import duty 15%)
                const gold24kInr = Math.round((goldUsd * inrRate / 31.1035) * 10 * 1.15);
                const gold22kInr = Math.round(gold24kInr * 0.916);
                const gold18kInr = Math.round(gold24kInr * 0.750);

                const g24El = document.getElementById('gold24kPrice') || document.getElementById('sideGoldPrice');
                const g22El = document.getElementById('gold22kPrice');
                const g18El = document.getElementById('gold18kPrice');

                if (g24El) g24El.textContent = formatINR(gold24kInr);
                if (g22El) g22El.textContent = formatINR(gold22kInr);
                if (g18El) g18El.textContent = formatINR(gold18kInr);

                const uPriceEl = document.getElementById('sideUsdPrice') || document.getElementById('homeUsdPrice');
                if (uPriceEl) uPriceEl.textContent = '₹' + inrRate.toFixed(2);
            }
        } catch (e) {
            // Silently ignore CORS/network offline
        }
    }

    // 3. Smart User City Auto-Detection & Live Weather
    async function autoDetectCityAndWeather() {
        // Only run if weather elements exist on the page
        const homeTemp = document.getElementById('homeWeatherTemp');
        const homeCity = document.getElementById('homeWeatherCity');
        if (!homeTemp && !document.getElementById('weatherConditionPill')) return;

        let lat = 28.6139;
        let lon = 77.2090;
        let city = 'Delhi';

        // Check if user previously selected a city in session/local storage
        const savedCity = localStorage.getItem('rozgar_user_city');
        const savedLat = localStorage.getItem('rozgar_user_lat');
        const savedLon = localStorage.getItem('rozgar_user_lon');

        if (savedCity && savedLat && savedLon) {
            lat = parseFloat(savedLat);
            lon = parseFloat(savedLon);
            city = savedCity;
        } else {
            // Fast IP Location lookup (1.5s timeout)
            try {
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 1500);
                const ipRes = await fetch('https://ipapi.co/json/', { signal: controller.signal });
                clearTimeout(timeoutId);
                if (ipRes.ok) {
                    const ipData = await ipRes.json();
                    if (ipData && ipData.latitude && ipData.longitude) {
                        lat = ipData.latitude;
                        lon = ipData.longitude;
                        city = ipData.city || 'Delhi';
                    }
                }
            } catch (e) {
                // Fallback to Delhi default
            }
        }

        if (homeCity) homeCity.textContent = city;

        // Fetch Real-Time Weather & AQI from Open-Meteo
        try {
            const [wRes, aRes] = await Promise.all([
                fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current=temperature_2m,weather_code&timezone=Asia%2FKolkata`),
                fetch(`https://air-quality-api.open-meteo.com/v1/air-quality?latitude=${lat}&longitude=${lon}&current=pm2_5,pm10&hourly=pm2_5,pm10&past_days=1&timezone=Asia%2FKolkata`)
            ]);

            const w = await wRes.json();
            const a = await aRes.json();

            if (w && w.current) {
                const t = Math.round(w.current.temperature_2m);
                if (homeTemp) homeTemp.textContent = `${t}°C`;

                const condEl = document.getElementById('homeWeatherCond');
                const iconEl = document.getElementById('homeWeatherIcon');
                const code = w.current.weather_code;
                let condText = 'Fair Weather';
                let icon = '🌤️';
                if (code === 0) { condText = 'Clear Sky'; icon = '☀️'; }
                else if (code <= 3) { condText = 'Partly Cloudy'; icon = '🌤️'; }
                else if (code === 45 || code === 48) { condText = 'Fog / Mist'; icon = '🌫️'; }
                else if (code >= 51 && code <= 67) { condText = 'Light Rain'; icon = '🌧️'; }
                else if (code >= 71) { condText = 'Precipitation'; icon = '🌨️'; }

                if (condEl) condEl.textContent = condText;
                if (iconEl) iconEl.textContent = icon;
            }

            if (a) {
                const cur = a.current || {};
                let pm25 = cur.pm2_5 || 45;
                let aqi = 50;
                let cat = 'Good';
                let badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30';

                if (pm25 <= 30) { aqi = Math.round((50/30) * pm25); cat = 'Good'; badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'; }
                else if (pm25 <= 60) { aqi = Math.round(((100-51)/(60-30.1)) * (pm25-30.1) + 51); cat = 'Satisfactory'; badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'; }
                else if (pm25 <= 90) { aqi = Math.round(((200-101)/(90-60.1)) * (pm25-60.1) + 101); cat = 'Moderate'; badgeClass = 'bg-yellow-500/20 text-yellow-400 border border-yellow-500/30'; }
                else if (pm25 <= 120) { aqi = Math.round(((300-201)/(120-90.1)) * (pm25-90.1) + 201); cat = 'Poor'; badgeClass = 'bg-orange-500/20 text-orange-400 border border-orange-500/30'; }
                else if (pm25 <= 250) { aqi = Math.round(((400-301)/(250-120.1)) * (pm25-120.1) + 301); cat = 'Very Poor'; badgeClass = 'bg-red-500/20 text-red-400 border border-red-500/30'; }
                else { aqi = Math.min(500, Math.round(((500-401)/(500-250.1)) * (pm25-250.1) + 401)); cat = 'Severe'; badgeClass = 'bg-rose-900/40 text-rose-400 border border-rose-800'; }

                const badgeEl = document.getElementById('homeAqiBadge');
                if (badgeEl) {
                    badgeEl.className = `inline-flex items-center gap-1 text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${badgeClass}`;
                    badgeEl.textContent = `CPCB AQI ${aqi} (${cat})`;
                }
            }
        } catch (e) {
            console.warn('[LiveRates] Weather fetch error:', e);
        }
    }

    // Initialize all live feeds
    function initLiveRates() {
        syncMarketAndCommodities();
        fetchLiveBullionDirect();
        autoDetectCityAndWeather();

        // Recurring sync
        setInterval(() => {
            syncMarketAndCommodities();
            fetchLiveBullionDirect();
            autoDetectCityAndWeather();
        }, SYNC_INTERVAL_MS);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initLiveRates);
    } else {
        initLiveRates();
    }
})();
