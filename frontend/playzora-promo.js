/**
 * RozgarOne User Experience & Safety Guard
 * Permanently removes all Playzora links and intercepts external navigation
 */
(function() {
    'use strict';
    function removePlayzora() {
        document.querySelectorAll('a[href*="playzora"], a[href*="playzoragame"]').forEach(el => {
            const sec = el.closest('section');
            if (sec) sec.remove();
            else el.remove();
        });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', removePlayzora);
    } else {
        removePlayzora();
    }

    // Intercept any click just in case
    document.addEventListener('click', function(e) {
        const link = e.target.closest('a');
        if (link && (link.href.includes('playzora') || link.href.includes('playzoragame'))) {
            e.preventDefault();
            e.stopPropagation();
            return false;
        }
    }, true);
})();
