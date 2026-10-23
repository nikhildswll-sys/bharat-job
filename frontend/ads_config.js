// ========================================================
// ROZGARONE OFFICIAL ADS & MONETIZATION ENGINE CONFIG (v3.0)
// 15 Creative Formats + Smart Frequency Capping / Snooze Engine
// Controlled via RozgarOne Admin Console (/admin.html)
// ========================================================

window.ROZGAR_DEFAULT_ADS = {
    enabled: true,
    frequency: {
        snoozeMinutes: 10,       // After closing an ad, snooze floating ads for 10 minutes
        snoozePageViews: 4,      // Also skip next 4 page views after closing an ad
        maxDrawerPerSession: 2   // Maximum times drawer slides in per browser session
    },
    slots: {
        // 15 Creative Formats:
        top_leaderboard: true,      // 1. Top Leaderboard Banner (Header ke niche)
        slide_drawer: true,         // 2. Creative Slide-In Corner Drawer (Side se nikalne wala card)
        top_ribbon: true,           // 3. Floating Top Alert Ribbon (Breaking alert marquee)
        bottom_anchor: true,        // 4. Bottom Sticky Anchor Bar (Niche dock hone wala bar)
        in_feed: true,              // 5. In-Feed Native Job Match Card (List me job jaisa dikhne wala)
        news_sponsored: true,       // 6. Editorial News Sponsored Story Card (Khabar jaisa native card)
        post_top: true,             // 7. Post Page: Top Breadcrumb Banner (Title ke thik niche)
        post_article: true,         // 8. Post Page: Mid-Content Feature Box (Dates & Fees ke baad)
        post_download: true,        // 9. Post Page: Pre-Download Verification Box (PDF table ke upar)
        toast_alert: true,          // 10. Toast Notification Alert (Telegram/WhatsApp style top-right)
        floating_bubble: true,      // 11. Floating Action Bubble / Mini Pill (Bottom-left gift icon)
        table_row: true,            // 12. Vacancy Table In-Stream Row (Table ke andar highlight row)
        text_link: true,            // 13. Minimalist High-CTR Text Link (Clean AdSense Google look)
        sidebar_skyscraper: true,   // 14. Sidebar Modern Skyscraper (Sidebar vertical widget)
        card_carousel: true,        // 15. Interactive 2-Card Flipper / Carousel (Rotating cards)
        interstitial: false         // Optional pop-up transition
    },
    creative: {
        id: 'rozgar_prime_v3',
        title: 'Top SSC, UPSC & Railway Test Series 2026',
        subtitle: '10,000+ Practice MCQs, CBT Mock Tests & Live Classes at RozgarOne Prep Zone',
        imageUrl: 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1200&auto=format&fit=crop&q=80',
        targetUrl: 'https://rozgarone.web.app/prep.html',
        ctaText: 'Start Free Mock Test',
        badge: 'Sponsored Partner',
        brand: 'RozgarOne Academy',
        // Secondary creative for multi-card / carousel rotation
        secondaryTitle: 'Verified Government Exam Study Notes 2026',
        secondarySubtitle: 'Download Free PDF Guides, Previous 10-Year Solved Papers & GK Capsules',
        secondaryCta: 'Download Free PDF'
    }
};

// Check if admin has saved custom ads in localStorage, else use default
try {
    const saved = localStorage.getItem('rozgar_custom_ads');
    if (saved) {
        window.ROZGAR_ADS_CONFIG = Object.assign({}, window.ROZGAR_DEFAULT_ADS, JSON.parse(saved));
        // Deep merge slots so new 15 slots exist even if an older config was saved in localStorage
        if (JSON.parse(saved).slots) {
            window.ROZGAR_ADS_CONFIG.slots = Object.assign({}, window.ROZGAR_DEFAULT_ADS.slots, JSON.parse(saved).slots);
        }
    } else {
        window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
    }
} catch(e) {
    window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
}
