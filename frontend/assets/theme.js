/**
 * RozgarOne - Unified Dark Mode Manager
 * Handles instant anti-flicker theme init, localStorage persistence, Tailwind compatibility, and smooth UI toggling.
 */

// Canonical Domain Redirect (Always serve from official rozgarone.online)
if (window.location.hostname === 'rozgarone.web.app' || window.location.hostname === 'rozgarone.firebaseapp.com') {
    window.location.replace('https://rozgarone.online' + window.location.pathname + window.location.search + window.location.hash);
}

(function () {
    const STORAGE_KEY = 'rozgar_theme';

    // 1. Configure Tailwind for class-based dark mode
    if (window.tailwind) {
        window.tailwind.config = window.tailwind.config || {};
        window.tailwind.config.darkMode = 'class';
    }

    // 2. Get active theme
    function getStoredTheme() {
        try {
            return localStorage.getItem(STORAGE_KEY);
        } catch (e) {
            return null;
        }
    }

    function isDarkPreferred() {
        const stored = getStoredTheme();
        if (stored === 'dark') return true;
        // Default is ALWAYS clean white / light theme when opening website
        return false;
    }

    // 3. Apply theme to <html>
    function applyTheme(isDark) {
        if (isDark) {
            document.documentElement.classList.add('dark');
        } else {
            document.documentElement.classList.remove('dark');
        }
        updateToggleButtons(isDark);
    }

    // 4. Update all toggle button icons & titles on page
    function updateToggleButtons(isDark) {
        const buttons = document.querySelectorAll('[data-theme-toggle], #themeToggleBtn');
        buttons.forEach(btn => {
            btn.setAttribute('title', isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode');
            btn.setAttribute('aria-label', isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode');
        });

        // Update SVGs/Icons
        const suns = document.querySelectorAll('.theme-icon-sun, [data-theme-icon="sun"]');
        const moons = document.querySelectorAll('.theme-icon-moon, [data-theme-icon="moon"]');
        
        suns.forEach(el => {
            if (isDark) {
                el.classList.remove('hidden');
                el.classList.add('inline-block');
            } else {
                el.classList.add('hidden');
                el.classList.remove('inline-block');
            }
        });

        moons.forEach(el => {
            if (isDark) {
                el.classList.add('hidden');
                el.classList.remove('inline-block');
            } else {
                el.classList.remove('hidden');
                el.classList.add('inline-block');
            }
        });
    }

    // 5. Global Toggle function
    
    // 7. Global 'More' Dropdown Toggle Support
    window.toggleNavMore = function (e) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }
        var menu = document.getElementById('moreDropdownMenu');
        var arrow = document.getElementById('moreNavArrowSvg');
        var btn = document.getElementById('moreDropdownBtn');
        if (!menu) return;
        var isClosed = menu.classList.contains('hidden');
        if (isClosed) {
            menu.classList.remove('hidden');
            if (arrow) arrow.classList.add('rotate-180');
            if (btn) btn.setAttribute('aria-expanded', 'true');
        } else {
            menu.classList.add('hidden');
            if (arrow) arrow.classList.remove('rotate-180');
            if (btn) btn.setAttribute('aria-expanded', 'false');
        }
    };

    
    // Outside click & Escape support for 'More' dropdown
    document.addEventListener('click', function(e) {
        var container = document.getElementById('moreDropdownContainer');
        var menu = document.getElementById('moreDropdownMenu');
        var arrow = document.getElementById('moreNavArrowSvg');
        var btn = document.getElementById('moreDropdownBtn');
        if (menu && !menu.classList.contains('hidden')) {
            if (!container || !container.contains(e.target)) {
                menu.classList.add('hidden');
                if (arrow) arrow.classList.remove('rotate-180');
                if (btn) btn.setAttribute('aria-expanded', 'false');
            }
        }
    });

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            var menu = document.getElementById('moreDropdownMenu');
            var arrow = document.getElementById('moreNavArrowSvg');
            var btn = document.getElementById('moreDropdownBtn');
            if (menu && !menu.classList.contains('hidden')) {
                menu.classList.add('hidden');
                if (arrow) arrow.classList.remove('rotate-180');
                if (btn) btn.setAttribute('aria-expanded', 'false');
            }
        }
    });

    window.toggleTheme = function () {
        const currentlyDark = document.documentElement.classList.contains('dark');
        const nextIsDark = !currentlyDark;
        
        try {
            localStorage.setItem(STORAGE_KEY, nextIsDark ? 'dark' : 'light');
        } catch (e) {}

        applyTheme(nextIsDark);
    };

    // 6. Listen for system preference changes (if user hasn't explicitly set a preference)
    // System listener disabled: Default stays white unless user explicitly clicks toggle
    if (window.matchMedia) {
        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function (e) {
            // Respect default white theme unless user manually toggled
            if (getStoredTheme() === 'dark') {
                applyTheme(true);
            }
        });
    }

    // Run on initial load immediately
    const startDark = isDarkPreferred();
    applyTheme(startDark);

    // Run again when DOM is ready to ensure button icons reflect state
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function () {
            updateToggleButtons(document.documentElement.classList.contains('dark'));
        });
    } else {
        updateToggleButtons(startDark);
    }
})();

// Auto-load RozgarOne AI Assistant Widget
(function() {
    if (!document.getElementById('rozgarAiScript')) {
        const s = document.createElement('script');
        s.id = 'rozgarAiScript';
        s.src = '/assets/ai-chat.js';
        s.defer = true;
        document.head.appendChild(s);
    }
})();
