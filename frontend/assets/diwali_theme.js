// Immediate Cleanup Script to purge any legacy floating elements from user cache
(function() {
    function purge() {
        var ids = ['diwaliKandilLeft', 'diwaliKandilRight', 'diwaliBottomDiyaLeft', 'diwaliBottomDiyaRight', 'diwaliFairyLights', 'diwaliToran', 'diwaliBurstCanvas', 'diwaliSparkleCanvas'];
        ids.forEach(function(id) {
            var el = document.getElementById(id);
            if (el && el.parentNode) el.parentNode.removeChild(el);
        });
        var junk = document.querySelectorAll('.diwali-ambient-sparkle, .diwali-bulb, .diwali-hanging-kandil, .diwali-floating-diya');
        junk.forEach(function(el) {
            if (el && el.parentNode) el.parentNode.removeChild(el);
        });
    }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', purge);
    } else {
        purge();
    }
})();
