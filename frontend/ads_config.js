// ========================================================
// ROZGARONE OFFICIAL ADS & SPONSORSHIP CONFIGURATION
// Controlled via RozgarOne Admin Console (/admin.html)
// ========================================================

window.ROZGAR_DEFAULT_ADS = {
    enabled: true,
    slots: {
        top_leaderboard: true,      // Top banner below header
        in_feed: true,              // In-feed native card between jobs
        sidebar: true,              // Sidebar rectangular 300x250
        bottom_anchor: true,        // Floating bottom anchor bar (mobile & desktop)
        post_article: true,         // Inside post pages between dates & vacancy
        interstitial: false         // Fullscreen page-transition modal (disabled by default)
    },
    creative: {
        id: 'rozgar_prime_ad',
        title: 'Top SSC, UPSC & Railway Test Series 2026',
        subtitle: '10,000+ Practice MCQs, CBT Mock Tests & Live Classes at RozgarOne Prep Zone',
        imageUrl: 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1200&auto=format&fit=crop&q=80',
        targetUrl: 'https://rozgarone.web.app/prep.html',
        ctaText: 'Start Free Mock Test',
        badge: 'Sponsored',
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
