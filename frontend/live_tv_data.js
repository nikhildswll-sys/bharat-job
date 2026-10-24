/**
 * RozgarOne Official 24x7 Live TV, News, Study Radio & Sports Channels
 * Ultra HD streams with instant in-browser cinema player
 */

window.ROZGAR_LIVE_TV = {
    categories: [
        { id: "news", name: "📰 Live News Channels", badge: "24x7 HINDI & NATIONAL" },
        { id: "study_music", name: "🎧 Study & Focus Music", badge: "24x7 LOFI & DEEP WORK" },
        { id: "entertainment", name: "🎭 24x7 Entertainment", badge: "MUSIC & COMEDY" },
        { id: "sports", name: "🏏 Live Sports & Cricket", badge: "MATCH UPDATES & ANALYSIS" }
    ],

    channels: [
        // ==========================================
        // 1. LIVE NEWS CHANNELS
        // ==========================================
        {
            id: "aaj-tak",
            category: "news",
            name: "Aaj Tak LIVE TV",
            logo: "https://upload.wikimedia.org/wikipedia/commons/2/28/Aaj_tak_logo.png",
            videoId: "Nq2wYlWFucg",
            fallbackId: "eLrPiGikPvM",
            tag: "24x7 LIVE NEWS",
            tagColor: "red",
            description: "Sabse Tez — National breaking news, political debates, prime time bulletins and live updates."
        },
        {
            id: "ndtv-india",
            category: "news",
            name: "NDTV India LIVE",
            logo: "https://upload.wikimedia.org/wikipedia/commons/c/c5/NDTV_India_logo.png",
            videoId: "MN8p-Vrn6G0",
            fallbackId: "CQSJGYd6myg",
            tag: "24x7 LIVE NEWS",
            tagColor: "red",
            description: "Khabar wahi jo sach ho — In-depth national journalism, ground reports, and governance debates."
        },
        {
            id: "zee-news",
            category: "news",
            name: "Zee News LIVE",
            logo: "https://upload.wikimedia.org/wikipedia/commons/e/eb/Zee_News_logo.png",
            videoId: "FkwtmaSJh3k",
            fallbackId: "FkwtmaSJh3k",
            tag: "24x7 LIVE NEWS",
            tagColor: "red",
            description: "Bharat Ka Bharosa — Non-stop breaking news, special investigations, and national headlines."
        },
        {
            id: "abp-news",
            category: "news",
            name: "ABP News LIVE",
            logo: "https://upload.wikimedia.org/wikipedia/commons/d/da/ABP_News_Logo.png",
            videoId: "nyd-xznCpJc",
            fallbackId: "MZH-xvfgpI4",
            tag: "24x7 LIVE NEWS",
            tagColor: "red",
            description: "Aapko Rakhe Aage — Fast-paced 100 big headlines, political rallies, and ground reporting."
        },
        {
            id: "india-tv",
            category: "news",
            name: "India TV LIVE",
            logo: "https://upload.wikimedia.org/wikipedia/commons/6/6a/India_TV_logo.png",
            videoId: "YIkoXVyVOSI",
            fallbackId: "d82T8sGGL0k",
            tag: "24x7 LIVE NEWS",
            tagColor: "red",
            description: "Aap Ki Adalat and Haqiqat Kya Hai — High-impact national reporting and live debates."
        },
        {
            id: "dd-news",
            category: "news",
            name: "DD News Official LIVE",
            logo: "https://upload.wikimedia.org/wikipedia/commons/4/4b/DD_News_Logo.png",
            videoId: "qD6GkaU2lD0",
            fallbackId: "qD6GkaU2lD0",
            tag: "OFFICIAL GOVT NEWS",
            tagColor: "blue",
            description: "Prasar Bharati official 24x7 stream — Verified government policy decisions, cabinet notices and employment bulletins."
        },

        // ==========================================
        // 2. STUDY & FOCUS MUSIC (24x7 LIVE LOFI)
        // ==========================================
        {
            id: "lofi-girl",
            category: "study_music",
            name: "Lofi Girl — Beats to Relax/Study to",
            logo: "https://images.unsplash.com/photo-1518495973542-4542c06a5843?w=100&auto=format&fit=crop&q=80",
            videoId: "rFZHOHl-L8A",
            fallbackId: "jfKfPfyJRdk",
            tag: "STUDY LOFI 24x7",
            tagColor: "purple",
            description: "The world's #1 continuous lo-fi hip hop radio for deep revision, reading, and exam preparation."
        },
        {
            id: "chillhop-music",
            category: "study_music",
            name: "Chillhop Radio — Jazzy Study Beats",
            logo: "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=100&auto=format&fit=crop&q=80",
            videoId: "7NOSDKb0HlU",
            fallbackId: "7NOSDKb0HlU",
            tag: "CALM JAZZHOP",
            tagColor: "purple",
            description: "Warm, mellow instrumental beats to maintain study flow and concentration without distracting vocals."
        },
        {
            id: "hyperfocus-office",
            category: "study_music",
            name: "Hyperfocus 24/7 — Deep Work & Coding Radio",
            logo: "https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=100&auto=format&fit=crop&q=80",
            videoId: "YOF0AEY1G1U",
            fallbackId: "YOF0AEY1G1U",
            tag: "DEEP FOCUS 24x7",
            tagColor: "indigo",
            description: "Minimalist ambient and electronic soundscapes engineered to trigger effortless deep focus and marathon study sessions."
        },
        {
            id: "synthwave-chill",
            category: "study_music",
            name: "Lofi Boy — Synthwave Chill Study Radio",
            logo: "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=100&auto=format&fit=crop&q=80",
            videoId: "4xDzrJKXOOY",
            fallbackId: "4xDzrJKXOOY",
            tag: "RETRO CHILLWAVE",
            tagColor: "pink",
            description: "Atmospheric retro synth vibes for late night competitive exam revisions and syllabus coverage."
        },

        // ==========================================
        // 3. 24x7 LIVE ENTERTAINMENT & MUSIC
        // ==========================================
        {
            id: "tseries-hits",
            category: "entertainment",
            name: "T-Series Station — Forever Bollywood Hits",
            logo: "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=100&auto=format&fit=crop&q=80",
            videoId: "aIXV_HoK608",
            fallbackId: "aIXV_HoK608",
            tag: "BOLLYWOOD HITS 24x7",
            tagColor: "amber",
            description: "Non-stop blockbuster Bollywood songs, melody tracks and chartbusters stream 24 hours a day."
        },
        {
            id: "arijit-singh-radio",
            category: "entertainment",
            name: "Arijit Singh Station — All Time Melodies",
            logo: "https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=100&auto=format&fit=crop&q=80",
            videoId: "PaRtmWgVUys",
            fallbackId: "PaRtmWgVUys",
            tag: "MELODY RADIO 24x7",
            tagColor: "amber",
            description: "Continuous peaceful melodies, acoustic hits, and romantic soundtracks by Arijit Singh."
        },
        {
            id: "shemaroo-retro",
            category: "entertainment",
            name: "Shemaroo Filmi Gaane — Golden Retro Classics",
            logo: "https://images.unsplash.com/photo-1465847899084-d164df4dedc6?w=100&auto=format&fit=crop&q=80",
            videoId: "10jp_K9-H7Y",
            fallbackId: "10jp_K9-H7Y",
            tag: "EVERGREEN RETRO",
            tagColor: "amber",
            description: "Evergreen classic Hindi songs from Kishore Kumar, Lata Mangeshkar, Mohd Rafi, and RD Burman."
        },
        {
            id: "comedy-live",
            category: "entertainment",
            name: "Comedy Factory 24x7 — Hindi Standup & Laughter",
            logo: "https://images.unsplash.com/photo-1585699324551-f6c309eedeca?w=100&auto=format&fit=crop&q=80",
            videoId: "m6oW2X4kH1w",
            fallbackId: "m6oW2X4kH1w",
            tag: "NON-STOP COMEDY",
            tagColor: "emerald",
            description: "Break the study stress with back-to-back clean Hindi stand-up comedy specials and viral laughter clips."
        },

        // ==========================================
        // 4. LIVE SPORTS CHANNELS & CRICKET DESK
        // ==========================================
        {
            id: "sports-tak",
            category: "sports",
            name: "Sports Tak LIVE",
            logo: "https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?w=100&auto=format&fit=crop&q=80",
            videoId: "mDQBudRtpUs",
            fallbackId: "mDQBudRtpUs",
            tag: "LIVE CRICKET DESK",
            tagColor: "emerald",
            description: "Live ball-by-ball analysis, India match discussions, player interviews, and breaking sports news."
        },
        {
            id: "talksport-live",
            category: "sports",
            name: "talkSPORT 24/7 International Sports Live",
            logo: "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?w=100&auto=format&fit=crop&q=80",
            videoId: "uLWEssCrXYc",
            fallbackId: "uLWEssCrXYc",
            tag: "GLOBAL SPORTS 24x7",
            tagColor: "blue",
            description: "Round-the-clock live sports commentary, football, olympics and major global sporting tournaments."
        },
        {
            id: "cricket-match-score",
            category: "sports",
            name: "Live Cricket Score & Commentary Desk",
            logo: "https://images.unsplash.com/photo-1531415074968-036ba1b575da?w=100&auto=format&fit=crop&q=80",
            videoId: "UIoIsYM9g3w",
            fallbackId: "FuFeBXyPyGs",
            tag: "LIVE MATCH STREAM",
            tagColor: "emerald",
            description: "Live interactive cricket commentary, pitch reports, stats, and real-time score updates."
        }
    ]
};
