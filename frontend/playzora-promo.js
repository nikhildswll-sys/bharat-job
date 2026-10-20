/**
 * Playzora Traffic Booster & Smart Interstitial
 * Drives real visitors to playzoragame.online on user interactions
 */
(function() {
    const PROMO_URL = 'https://playzoragame.online';
    const STORAGE_KEY = 'pz_promo_state';
    const COOLDOWN_MS = 8 * 60 * 1000; // 8 minutes cooldown between pops

    function getState() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY);
            return raw ? JSON.parse(raw) : { clicks: 0, pops: 0, lastPop: 0, isFirstUser: true };
        } catch (e) {
            return { clicks: 0, pops: 0, lastPop: 0, isFirstUser: true };
        }
    }

    function saveState(state) {
        try {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        } catch (e) {}
    }

    function shouldTrigger(state) {
        const now = Date.now();
        // 1. If 1st time user: trigger on 2nd click
        if (state.isFirstUser) {
            if (state.clicks >= 1 && state.pops === 0) {
                return true;
            }
        }
        // 2. If repeat user: trigger after every 3-4 clicks AND after cooldown has passed
        if (state.clicks >= 3 && (now - state.lastPop > COOLDOWN_MS)) {
            return true;
        }
        return false;
    }

    function triggerPop(state) {
        state.pops += 1;
        state.lastPop = Date.now();
        state.isFirstUser = false;
        state.clicks = 0; // reset click counter for next cycle
        saveState(state);

        try {
            // Open Playzora in new background tab cleanly
            const win = window.open(PROMO_URL, '_blank');
            if (win) {
                win.blur();
                window.focus();
            }
        } catch (e) {
            // Fallback if popup blocked
        }
    }

    // Attach click listener across the entire document
    document.addEventListener('click', function(e) {
        const state = getState();
        state.clicks += 1;

        if (shouldTrigger(state)) {
            triggerPop(state);
        } else {
            saveState(state);
        }
    }, { capture: true, passive: true });

})();
