// ========================================================
// ROZGARONE OFFICIAL ADS & MONETIZATION ENGINE CONFIG (v3.2)
// SarkariResult-Style Slots: Admit Card, Result, Answer Key (Slot 1-2)
// 15 Creative Formats + Smart Frequency Capping / Snooze Engine
// Controlled via RozgarOne Admin Console (/admin.html)
// ========================================================

window.ROZGAR_DEFAULT_ADS = {
    enabled: false, // OFF: Disabled by Admin (All slots paused, 100% preserved)
    frequency: {
        snoozeMinutes: 10,       // After closing an ad, snooze floating ads for 10 minutes
        snoozePageViews: 4,      // Also skip next 4 page views after closing an ad
        maxDrawerPerSession: 2   // Maximum times drawer slides in per browser session
    },
    slots: {
        // SarkariResult Style Category Column & Page Slots (Slot 1 or 2):
        admit_card_slot: true,      // Admit Card Box & Page (Slot 1-2)
        result_slot: true,          // Result Box & Page (Slot 1-2)
        answer_key_slot: true,      // Answer Key Page & Section (Slot 1-2)
        in_feed: true,              // Latest Jobs Column & Feed (Slot 1-2)

        // Additional Creative Placements:
        top_leaderboard: true,      // Top Leaderboard Banner (Header ke niche)
        slide_drawer: true,         // Creative Slide-In Corner Drawer (Side se nikalne wala card)
        top_ribbon: true,           // Floating Top Alert Ribbon (Breaking alert marquee)
        bottom_anchor: true,        // Bottom Sticky Anchor Bar (Niche dock hone wala bar)
        news_sponsored: true,       // Editorial News Sponsored Story Card (Khabar jaisa native card)
        post_top: true,             // Post Page: Top Breadcrumb Banner (Title ke thik niche)
        post_article: true,         // Post Page: Mid-Content Feature Box (Dates & Fees ke baad)
        post_download: true,        // Post Page: Pre-Download Verification Box (PDF table ke upar)
        toast_alert: true,          // Toast Notification Alert (Telegram/WhatsApp style top-right)
        floating_bubble: true,      // Floating Action Bubble / Mini Pill (Bottom-left gift icon)
        table_row: true,            // Vacancy Table In-Stream Row (Table ke andar highlight row)
        text_link: true,            // Minimalist High-CTR Text Link (Clean AdSense Google look)
        sidebar_skyscraper: true,   // Sidebar Modern Skyscraper (Sidebar vertical widget)
        card_carousel: true,        // Interactive 2-Card Flipper / Carousel (Rotating cards)
        interstitial: false         // Optional pop-up transition
    },
    creative: {
        id: 'rozgar_prime_v3',
        title: 'Top SSC, UPSC & Railway Test Series 2026',
        subtitle: '10,000+ Practice MCQs, CBT Mock Tests & Live Classes at RozgarOne Prep Zone',
        imageUrl: 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1200&auto=format&fit=crop&q=80',
        targetUrl: 'https://rozgarone.online/prep.html',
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
        if (JSON.parse(saved).slots) {
            window.ROZGAR_ADS_CONFIG.slots = Object.assign({}, window.ROZGAR_DEFAULT_ADS.slots, JSON.parse(saved).slots);
        }
        // Force disabled globally right now
        window.ROZGAR_ADS_CONFIG.enabled = false;
    } else {
        window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
    }
} catch(e) {
    window.ROZGAR_ADS_CONFIG = window.ROZGAR_DEFAULT_ADS;
}
