// ========================================================
// ROZGARONE OFFICIAL ADS & SPONSORSHIP CONFIGURATION (v2.0)
// Controlled via RozgarOne Admin Console (/admin.html)
// ========================================================

window.ROZGAR_DEFAULT_ADS = {
    enabled: true,
    slots: {
        top_leaderboard: true,      // Top banner below header (Desktop & Mobile)
        in_feed: true,              // Native card inside job listings
        sidebar: true,              // Desktop sidebar rectangle (300x250)
        slide_drawer: true,         // Creative slide-in corner drawer (from side screen)
        bottom_anchor: true,        // Floating sticky bottom bar with close
        post_top: true,             // Post page top banner (below breadcrumb)
        post_article: true,         // Post page mid-content (below dates/fees)
        post_download: true,        // Post page pre-download banner (above links table)
        interstitial: false         // Transition modal (optional)
    },
    creative: {
        id: 'rozgar_prime_v2',
        title: 'Top SSC, UPSC & Railway Test Series 2026',
        subtitle: '10,000+ Practice MCQs, CBT Mock Tests & Live Classes at RozgarOne Prep Zone',
        imageUrl: 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1200&auto=format&fit=crop&q=80',
        targetUrl: 'https://rozgarone.web.app/prep.html',
        ctaText: 'Start Free Mock Test',
        badge: 'Sponsored Partner',
        brand: 'RozgarOne Academy'
    }
};

// Check if admin has saved custom ads in localStorage, else use default
try {
    const saved = localStorage.getItem('rozgar_custom_ads');
    if (saved) {
        window.ROZGAR_ADS_CONFIG = JSON.parse(saved);
    } else {
        window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
    }
} catch(e) {
    window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
}
