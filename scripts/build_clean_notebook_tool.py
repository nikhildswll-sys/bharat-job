import os

base_dir = r"D:\bharat-job"
right_b64_path = os.path.join(base_dir, "frontend", "assets", "notebook", "rozgarone_notebook_blank.b64")
left_b64_path = os.path.join(base_dir, "frontend", "assets", "notebook", "rozgarone_notebook_left.b64")

with open(right_b64_path, "r", encoding="utf-8") as f:
    right_b64 = f.read().strip()

with open(left_b64_path, "r", encoding="utf-8") as f:
    left_b64 = f.read().strip()

print(f"Loaded Right B64 ({len(right_b64)} chars) and Left B64 ({len(left_b64)} chars)")

html_content = r'''<!DOCTYPE html>
<html lang="hi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RozgarOne Text to Handwriting Converter Online — Real Notebook Handwriting Generator (Free PDF & JPG)</title>
    
    <!-- Comprehensive SEO Meta Tags -->
    <meta name="description" content="Convert text to 100% realistic human handwriting online on official RozgarOne ruled register notebook. Free tool with open notebook left-right spread, 18 authentic handwriting fonts, ballpen ink textures, and instant high-res multi-page PDF & JPG export.">
    <meta name="keywords" content="text to handwriting, real human handwriting generator, text to handwriting online, convert text to assignment handwriting, rozgarone text to handwriting, handwriting font generator, ruled notebook handwriting, open register handwriting tool">
    <meta name="author" content="RozgarOne">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <link rel="canonical" href="https://rozgarone.online/text-to-handwriting">

    <!-- Favicons & Touch Icons -->
    <link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png">
    <link rel="apple-touch-icon" sizes="512x512" href="/assets/logo-icon-512.png">

    <!-- Open Graph (Social Sharing) -->
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="RozgarOne">
    <meta property="og:title" content="RozgarOne Text to Handwriting Converter Online — Free Real Notebook Tool">
    <meta property="og:description" content="Convert text into 100% realistic human handwriting on authentic RozgarOne ruled register page. Free multi-page PDF & JPG export.">
    <meta property="og:url" content="https://rozgarone.online/text-to-handwriting">
    <meta property="og:image" content="https://rozgarone.online/assets/logo-icon-512.png">
    <meta property="og:locale" content="en_IN">

    <!-- Twitter Card Meta Tags -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@rozgarone">
    <meta name="twitter:title" content="RozgarOne Text to Handwriting Converter Online — Free Real Notebook Tool">
    <meta name="twitter:description" content="Convert text into 100% realistic human handwriting on authentic RozgarOne ruled register page. Free multi-page PDF & JPG export.">
    <meta name="twitter:image" content="https://rozgarone.online/assets/logo-icon-512.png">

    <!-- Structured Data (JSON-LD) for Google Search Rich Results -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "WebApplication",
          "@id": "https://rozgarone.online/text-to-handwriting#app",
          "name": "RozgarOne Text to Handwriting Converter",
          "url": "https://rozgarone.online/text-to-handwriting",
          "description": "Convert text to 100% realistic human handwriting on official RozgarOne notebook page with dual spread and multi-page PDF export.",
          "applicationCategory": "EducationalApplication",
          "operatingSystem": "All",
          "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "INR"
          },
          "publisher": {
            "@type": "Organization",
            "name": "RozgarOne",
            "url": "https://rozgarone.online/",
            "logo": "https://rozgarone.online/assets/logo-icon-512.png"
          }
        },
        {
          "@type": "BreadcrumbList",
          "@id": "https://rozgarone.online/text-to-handwriting#breadcrumb",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "name": "Home",
              "item": "https://rozgarone.online/"
            },
            {
              "@type": "ListItem",
              "position": 2,
              "name": "Tools",
              "item": "https://rozgarone.online/tools"
            },
            {
              "@type": "ListItem",
              "position": 3,
              "name": "Text to Handwriting",
              "item": "https://rozgarone.online/text-to-handwriting"
            }
          ]
        },
        {
          "@type": "FAQPage",
          "@id": "https://rozgarone.online/text-to-handwriting#faq",
          "mainEntity": [
            {
              "@type": "Question",
              "name": "How to convert text to realistic handwriting online?",
              "acceptedAnswer": {
                 "@type": "Answer",
                 "text": "Simply paste or type your notes into the RozgarOne Text to Handwriting studio. The tool automatically aligns text to the blue ruled lines on an authentic scanned notebook page with natural ballpen ink pressure, tilt, and paper textures."
              }
            },
            {
              "@type": "Question",
              "name": "Can I download multi-page handwritten notes as PDF?",
              "acceptedAnswer": {
                 "@type": "Answer",
                 "text": "Yes! When text exceeds 28 lines, it automatically creates multiple notebook pages (Left & Right register spreads). Click 'Export Complete PDF' to download all pages in a single high-resolution A4 PDF document."
              }
            },
            {
              "@type": "Question",
              "name": "Is RozgarOne Text to Handwriting tool completely free?",
              "acceptedAnswer": {
                 "@type": "Answer",
                 "text": "Yes, 100% free with unlimited page generation, no login required, and instant JPG/PDF downloads."
              }
            }
          ]
        }
      ]
    }
    </script>

    <!-- Google Handwriting Fonts (3 Bundles) -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    
    <!-- Bundle 1: Authentic Student Handwritings -->
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;600;700&family=Handlee&family=Itim&family=Delius&family=Kalam:wght@400;700&family=Mali:wght@400;600&family=Pangolin&display=swap" rel="stylesheet">
    
    <!-- Bundle 2: Running Cursive & Fountain Pen Styles -->
    <link href="https://fonts.googleapis.com/css2?family=Cedarville+Cursive&family=Reenie+Beanie&family=La+Belle+Aurore&family=Homemade+Apple&family=Marck+Script&family=Covered+By+Your+Grace&display=swap" rel="stylesheet">
    
    <!-- Bundle 3: Topper & Clean Notes Handwritings + Base UI Font -->
    <link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&family=Shadows+Into+Light&family=Indie+Flower&family=Nanum+Pen+Script&family=Neucha&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Tailwind CSS & FontAwesome -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <!-- jsPDF for multi-page PDF generation -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>

    <style>
        :root {
            --brand-primary: #e11d48;
            --brand-accent: #f59e0b;
        }

        body {
            font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
            background: #070a12;
            background-image: 
                radial-gradient(at 15% 15%, rgba(225, 29, 72, 0.05) 0px, transparent 50%),
                radial-gradient(at 85% 85%, rgba(56, 189, 248, 0.04) 0px, transparent 50%);
            color: #f1f5f9;
        }

        /* Glassmorphism Panels */
        .glass-panel {
            background: rgba(15, 23, 42, 0.75);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            box-shadow: 0 10px 30px -5px rgba(0, 0, 0, 0.5);
        }

        .glass-card {
            background: rgba(30, 41, 59, 0.5);
            border: 1px solid rgba(255, 255, 255, 0.06);
            backdrop-filter: blur(12px);
        }

        /* Realistic Wooden Study Table Workspace with Top Ambient Lamp Glow */
        .desk-workspace {
            background: 
                radial-gradient(ellipse 70% 45% at 50% 12%, rgba(251, 191, 36, 0.08) 0%, rgba(15, 23, 42, 0.94) 70%, #060911 100%),
                linear-gradient(180deg, #111827 0%, #080c16 100%);
            border: 1px solid rgba(255, 255, 255, 0.07);
            box-shadow: inset 0 0 80px rgba(0, 0, 0, 0.85);
        }

        /* 3D Real Open Register Drop Shadows & Center Crease */
        .left-page-shadow {
            box-shadow: -22px 25px 55px -12px rgba(0, 0, 0, 0.9),
                        inset -8px 0 16px -4px rgba(0, 0, 0, 0.35),
                        0 0 0 1px rgba(0, 0, 0, 0.2);
            border-right: 1px solid rgba(0, 0, 0, 0.25);
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }

        .right-page-shadow {
            box-shadow: 22px 25px 55px -12px rgba(0, 0, 0, 0.9),
                        inset 8px 0 16px -4px rgba(0, 0, 0, 0.35),
                        0 0 0 1px rgba(0, 0, 0, 0.2);
            border-left: 1px solid rgba(0, 0, 0, 0.25);
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }

        .single-page-shadow {
            box-shadow: 0 25px 60px -12px rgba(0, 0, 0, 0.95),
                        0 0 0 1px rgba(255, 255, 255, 0.08);
        }

        /* Custom Range Slider */
        input[type="range"] {
            -webkit-appearance: none;
            appearance: none;
            background: #1e293b;
            height: 6px;
            border-radius: 9999px;
            outline: none;
        }
        input[type="range"]::-webkit-slider-thumb {
            -webkit-appearance: none;
            appearance: none;
            width: 16px;
            height: 16px;
            border-radius: 50%;
            background: #e11d48;
            cursor: pointer;
            box-shadow: 0 0 10px rgba(225, 29, 72, 0.5);
            border: 2px solid #ffffff;
            transition: transform 0.15s ease;
        }
        input[type="range"]::-webkit-slider-thumb:hover {
            transform: scale(1.15);
        }

        /* Scrollbars */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: #0b0f19; }
        ::-webkit-scrollbar-thumb { background: #334155; border-radius: 9999px; }
        ::-webkit-scrollbar-thumb:hover { background: #475569; }

        /* Animation */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(4px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .animate-fade-in {
            animation: fadeIn 0.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        /* Ink Swatch Ring */
        .ink-swatch {
            position: relative;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }
        .ink-swatch:hover {
            transform: translateY(-2px);
        }
        .ink-swatch.active {
            transform: scale(1.05);
            box-shadow: 0 0 0 2px #ffffff, 0 0 15px rgba(225, 29, 72, 0.5);
        }
    </style>
</head>
<body class="min-h-screen flex flex-col antialiased">

    <!-- Invisible DOM Preloader for 18 Google Fonts -->
    <div style="position: absolute; left: -9999px; top: -9999px; visibility: hidden; opacity: 0; pointer-events: none;" aria-hidden="true">
        <span style="font-family: 'Caveat';">preload</span>
        <span style="font-family: 'Handlee';">preload</span>
        <span style="font-family: 'Itim';">preload</span>
        <span style="font-family: 'Delius';">preload</span>
        <span style="font-family: 'Kalam';">preload</span>
        <span style="font-family: 'Mali';">preload</span>
        <span style="font-family: 'Pangolin';">preload</span>
        <span style="font-family: 'Cedarville Cursive';">preload</span>
        <span style="font-family: 'Reenie Beanie';">preload</span>
        <span style="font-family: 'La Belle Aurore';">preload</span>
        <span style="font-family: 'Homemade Apple';">preload</span>
        <span style="font-family: 'Marck Script';">preload</span>
        <span style="font-family: 'Covered By Your Grace';">preload</span>
        <span style="font-family: 'Patrick Hand';">preload</span>
        <span style="font-family: 'Shadows Into Light';">preload</span>
        <span style="font-family: 'Indie Flower';">preload</span>
        <span style="font-family: 'Nanum Pen Script';">preload</span>
        <span style="font-family: 'Neucha';">preload</span>
    </div>

    <!-- Top Navigation Header -->
    <header class="bg-slate-900/90 border-b border-slate-800/80 backdrop-blur-xl sticky top-0 z-50 px-4 py-2.5 sm:px-6">
        <div class="max-w-[1920px] mx-auto flex flex-wrap items-center justify-between gap-3">
            
            <!-- Logo & Brand Badge (Real RozgarOne Logo Linking Home) -->
            <a href="/" class="flex items-center gap-3 group transition" title="Go to RozgarOne Homepage">
                <img src="/assets/favicon-48x48.png" srcset="/assets/logo-icon-512.png 2x" alt="RozgarOne Official Logo" class="w-10 h-10 rounded-xl shadow-md group-hover:scale-105 transition-transform bg-white/5 p-1 border border-white/10 object-contain">
                <div>
                    <div class="flex items-center gap-2">
                        <span class="font-black text-lg tracking-tight text-white flex items-center">
                            Rozgar<span class="text-blue-500">One</span>
                        </span>
                        <span class="text-[10px] font-bold bg-gradient-to-r from-rose-500/20 to-amber-500/20 text-rose-300 border border-rose-500/30 px-2 py-0.5 rounded-full uppercase tracking-wider flex items-center gap-1">
                            <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                            Official AI Tool
                        </span>
                    </div>
                    <p class="text-[11px] text-slate-400">Authentic Human Handwriting on Official RozgarOne Notebook Spread</p>
                </div>
            </a>

            <!-- Central View Switcher -->
            <div class="flex items-center bg-slate-950/90 p-1 rounded-xl border border-slate-800 shadow-inner">
                <button id="viewDualBtn" onclick="switchViewMode('dual')" class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 bg-gradient-to-r from-rose-600 to-rose-500 text-white shadow-md shadow-rose-600/30">
                    <i class="fas fa-book-open"></i>
                    <span>Dual Open Register (Left + Right)</span>
                </button>
                <button id="viewSingleBtn" onclick="switchViewMode('single')" class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white">
                    <i class="fas fa-search-plus"></i>
                    <span>Single Page Zoom</span>
                </button>
            </div>

            <!-- Export & Action Toolbar -->
            <div class="flex items-center gap-2">
                <a href="/tools" class="text-xs bg-slate-800/80 hover:bg-slate-700 text-slate-300 border border-slate-700/80 px-3 py-1.5 rounded-xl font-bold transition flex items-center gap-1.5 hover:text-white">
                    <i class="fas fa-tools text-amber-400"></i>
                    <span class="hidden sm:inline">All Tools</span>
                </a>
                <button onclick="downloadCurrentSpreadImage()" class="text-xs bg-slate-800/90 hover:bg-slate-700 text-slate-200 border border-slate-700/80 px-3.5 py-1.5 rounded-xl font-bold transition flex items-center gap-1.5 shadow-sm hover:border-slate-600">
                    <i class="fas fa-file-image text-emerald-400"></i>
                    <span>Download JPG</span>
                </button>
                <button onclick="downloadAllPagesPDF()" class="text-xs bg-gradient-to-r from-rose-600 to-red-600 hover:from-rose-500 hover:to-red-500 text-white px-4 py-1.5 rounded-xl font-bold transition flex items-center gap-1.5 shadow-md shadow-rose-600/30 border border-rose-500/40">
                    <i class="fas fa-file-pdf"></i>
                    <span>Export Complete PDF</span>
                </button>
            </div>
        </div>
    </header>

    <!-- Main Workspace Layout -->
    <main class="max-w-[1920px] w-full mx-auto p-3 sm:p-5 flex-1 grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        
        <!-- Left Side Control Studio (Tabbed Modern Sidebar - 4 Columns) -->
        <div class="lg:col-span-4 flex flex-col space-y-4">
            
            <!-- Tab Navigation Header -->
            <div class="glass-panel rounded-2xl p-1.5 flex items-center justify-between gap-1">
                <button id="tabBtnNotes" onclick="switchControlTab('notes')" class="flex-1 py-2 px-2.5 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 bg-gradient-to-r from-rose-600 to-rose-500 text-white shadow-md">
                    <i class="fas fa-pen-fancy"></i>
                    <span>Notes Text</span>
                </button>
                <button id="tabBtnPen" onclick="switchControlTab('pen')" class="flex-1 py-2 px-2.5 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 text-slate-400 hover:text-white">
                    <i class="fas fa-paint-brush"></i>
                    <span>Font & Ink</span>
                </button>
                <button id="tabBtnSetup" onclick="switchControlTab('setup')" class="flex-1 py-2 px-2.5 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 text-slate-400 hover:text-white">
                    <i class="fas fa-sliders-h"></i>
                    <span>Page Setup</span>
                </button>
            </div>

            <!-- TAB 1: NOTES & STUDY CONTENT -->
            <div id="tabContentNotes" class="glass-panel rounded-2xl p-4 space-y-3.5 animate-fade-in">
                
                <div class="flex items-center justify-between">
                    <div class="flex items-center gap-2">
                        <span class="w-2 h-2 rounded-full bg-rose-500"></span>
                        <h3 class="text-xs font-bold text-white uppercase tracking-wider">Enter Notes / Study Text</h3>
                    </div>
                    <span id="charCountBadge" class="text-[10px] font-semibold text-slate-400 bg-slate-800/80 px-2 py-0.5 rounded-full border border-slate-700/60">0 Words • 0 Lines</span>
                </div>

                <!-- Quick Preset Buttons -->
                <div class="flex items-center gap-1.5 flex-wrap">
                    <button onclick="loadSampleText('two_page')" class="text-[10px] bg-sky-600/20 hover:bg-sky-600/40 text-sky-300 border border-sky-500/30 px-2.5 py-1 rounded-lg font-bold transition flex items-center gap-1">
                        <i class="fas fa-book-open"></i> 2-Page Spread
                    </button>
                    <button onclick="loadSampleText('four_page')" class="text-[10px] bg-indigo-600/20 hover:bg-indigo-600/40 text-indigo-300 border border-indigo-500/30 px-2.5 py-1 rounded-lg font-bold transition flex items-center gap-1">
                        <i class="fas fa-file-contract"></i> 4-Page (Palta Test)
                    </button>
                    <button onclick="loadSampleText('sample_photo')" class="text-[10px] bg-rose-600/20 hover:bg-rose-600/40 text-rose-300 border border-rose-500/30 px-2.5 py-1 rounded-lg font-bold transition flex items-center gap-1">
                        <i class="fas fa-camera"></i> 1-Page Photo
                    </button>
                    <button onclick="clearText()" class="text-[10px] text-rose-400 hover:text-rose-300 px-2 py-1 rounded-lg font-bold transition ml-auto flex items-center gap-1">
                        <i class="fas fa-trash-alt"></i> Clear
                    </button>
                </div>

                <!-- Textarea -->
                <div class="relative">
                    <textarea id="handwritingTextInput" rows="12" class="w-full bg-slate-950/70 border border-slate-800 rounded-xl p-3.5 text-xs sm:text-sm text-slate-100 placeholder-slate-500 focus:outline-none focus:border-rose-500 focus:ring-1 focus:ring-rose-500/50 leading-relaxed font-mono transition resize-y shadow-inner" placeholder="Yahan apna notes text likhein ya paste karein...&#10;&#10;• Heading ke liye # lagayein&#10;• Text automatically lines par clamp hoga&#10;• Left page bharne par right page par aage badhega"></textarea>
                </div>

                <!-- Text Options -->
                <div class="flex items-center justify-between text-[11px] text-slate-400 pt-1 border-t border-slate-800/60">
                    <label class="flex items-center gap-2 cursor-pointer hover:text-slate-300">
                        <input type="checkbox" id="cleanMarkdownCheck" checked class="w-3.5 h-3.5 accent-rose-500 rounded">
                        <span>Auto-Clean Markdown (**bold**, *italic*, emojis)</span>
                    </label>
                    <span class="text-[10px] text-slate-500">28 lines / page</span>
                </div>
            </div>

            <!-- TAB 2: FONT & INK CONTROLS -->
            <div id="tabContentPen" class="glass-panel rounded-2xl p-4 space-y-4 hidden animate-fade-in">
                
                <!-- Font Selection -->
                <div class="space-y-1.5">
                    <label class="text-xs font-bold text-slate-300 flex items-center justify-between">
                        <span class="flex items-center gap-1.5">
                            <i class="fas fa-signature text-rose-500"></i> Handwriting Font Style
                        </span>
                        <span class="text-[10px] font-semibold text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">100% Real Human</span>
                    </label>
                    <select id="handwritingFontSelect" class="w-full bg-slate-950/80 border border-slate-800 rounded-xl px-3 py-2.5 text-xs text-white focus:outline-none focus:border-rose-500 font-medium cursor-pointer shadow-sm">
                        <optgroup label="⭐ Top Authentic Human Handwritings (Matches Photo)">
                            <option value="Caveat" selected>1. Caveat — Natural Cursive Tilt (Matches User Sample Photo)</option>
                            <option value="Handlee">2. Handlee — Neat Student Ballpen Writing</option>
                            <option value="Itim">3. Itim — Clear Rounded Human Handwriting</option>
                            <option value="Delius">4. Delius — School Teacher & Student Plain Hand</option>
                            <option value="Kalam">5. Kalam — Hindi & English Competitive Exam Notes</option>
                            <option value="Mali">6. Mali — Modern Indian Student Running Hand</option>
                            <option value="Pangolin">7. Pangolin — Smooth Gel Pen Flow</option>
                        </optgroup>
                        <optgroup label="✍️ Running Cursive & Freehand">
                            <option value="Cedarville Cursive">8. Cedarville Cursive — Pure Running Cursive</option>
                            <option value="Reenie Beanie">9. Reenie Beanie — Quick Lecture Rough Notes</option>
                            <option value="La Belle Aurore">10. La Belle Aurore — Slanted Elegant Cursive</option>
                            <option value="Homemade Apple">11. Homemade Apple — Classic Fountain Pen</option>
                            <option value="Marck Script">12. Marck Script — Smooth Signature Flow</option>
                            <option value="Covered By Your Grace">13. Covered By Your Grace — Casual Ballpen</option>
                        </optgroup>
                        <optgroup label="📝 Clean Topper & Print Hand">
                            <option value="Patrick Hand">14. Patrick Hand — Neat Exam Topper Writing</option>
                            <option value="Shadows Into Light">15. Shadows Into Light — Thin Ballpen Quick Scribble</option>
                            <option value="Indie Flower">16. Indie Flower — Clean Cheerful Notebook Notes</option>
                            <option value="Nanum Pen Script">17. Nanum Pen Script — Fine Nib Ballpoint</option>
                            <option value="Neucha">18. Neucha — Rounded Marker Style</option>
                        </optgroup>
                    </select>
                </div>

                <!-- Ink Color Swatches -->
                <div class="space-y-2">
                    <label class="text-xs font-bold text-slate-300 flex items-center justify-between">
                        <span class="flex items-center gap-1.5">
                            <i class="fas fa-tint text-rose-500"></i> Pen Ink Color & Pressure
                        </span>
                        <span id="activeInkLabel" class="text-[10px] font-bold text-sky-400">Royal Blue Ballpen</span>
                    </label>
                    
                    <div class="grid grid-cols-4 gap-2">
                        <!-- Royal Blue -->
                        <button type="button" onclick="setInkColor('#1a3a8a', 'Royal Blue Ballpen', this)" class="ink-swatch active flex flex-col items-center gap-1.5 p-2 rounded-xl bg-slate-950/70 border border-slate-800">
                            <span class="w-5 h-5 rounded-full bg-[#1a3a8a] shadow-md shadow-[#1a3a8a]/40 border border-white/20"></span>
                            <span class="text-[10px] font-bold text-slate-300">Royal Blue</span>
                        </button>
                        
                        <!-- Dark Navy -->
                        <button type="button" onclick="setInkColor('#0f224a', 'Dark Navy Gel', this)" class="ink-swatch flex flex-col items-center gap-1.5 p-2 rounded-xl bg-slate-950/70 border border-slate-800">
                            <span class="w-5 h-5 rounded-full bg-[#0f224a] shadow-md shadow-[#0f224a]/40 border border-white/20"></span>
                            <span class="text-[10px] font-bold text-slate-400">Dark Navy</span>
                        </button>
                        
                        <!-- Gel Black -->
                        <button type="button" onclick="setInkColor('#1a1d20', 'Reynolds Gel Black', this)" class="ink-swatch flex flex-col items-center gap-1.5 p-2 rounded-xl bg-slate-950/70 border border-slate-800">
                            <span class="w-5 h-5 rounded-full bg-[#1a1d20] shadow-md shadow-black/40 border border-white/20"></span>
                            <span class="text-[10px] font-bold text-slate-400">Gel Black</span>
                        </button>
                        
                        <!-- Exam Red -->
                        <button type="button" onclick="setInkColor('#9c1c1c', 'Teacher Red Checking', this)" class="ink-swatch flex flex-col items-center gap-1.5 p-2 rounded-xl bg-slate-950/70 border border-slate-800">
                            <span class="w-5 h-5 rounded-full bg-[#9c1c1c] shadow-md shadow-[#9c1c1c]/40 border border-white/20"></span>
                            <span class="text-[10px] font-bold text-slate-400">Exam Red</span>
                        </button>
                    </div>
                </div>

                <!-- Sliders Grid -->
                <div class="space-y-3 pt-2 border-t border-slate-800/60">
                    
                    <!-- Font Size & Letter Spacing -->
                    <div class="grid grid-cols-2 gap-3">
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Font Size</span>
                                <span id="fontSizeVal" class="text-rose-400 font-mono">24px</span>
                            </div>
                            <input id="fontSizeSlider" type="range" min="18" max="28" value="24" class="w-full">
                        </div>
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Letter Spacing</span>
                                <span id="letterSpacingVal" class="text-rose-400 font-mono">0.5px</span>
                            </div>
                            <input id="letterSpacingSlider" type="range" min="0" max="2.0" step="0.1" value="0.5" class="w-full">
                        </div>
                    </div>

                    <!-- Slant & Jitter -->
                    <div class="grid grid-cols-2 gap-3">
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Handwriting Slant</span>
                                <span id="slantVal" class="text-rose-400 font-mono">-3°</span>
                            </div>
                            <input id="slantSlider" type="range" min="-8" max="8" value="-3" class="w-full">
                        </div>
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Human Wobble</span>
                                <span id="jitterVal" class="text-rose-400 font-mono">Natural</span>
                            </div>
                            <input id="jitterSlider" type="range" min="0" max="4" value="2" class="w-full">
                        </div>
                    </div>

                    <!-- Baseline Offset & Word Spacing -->
                    <div class="grid grid-cols-2 gap-3">
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Line Align Offset</span>
                                <span id="baselineOffsetVal" class="text-rose-400 font-mono">-3px</span>
                            </div>
                            <input id="baselineOffsetSlider" type="range" min="-10" max="10" value="-3" class="w-full">
                        </div>
                        <div class="space-y-1">
                            <div class="flex justify-between text-[11px] font-semibold text-slate-300">
                                <span>Word Spacing</span>
                                <span id="wordSpacingVal" class="text-rose-400 font-mono">6px</span>
                            </div>
                            <input id="wordSpacingSlider" type="range" min="2" max="15" value="6" class="w-full">
                        </div>
                    </div>
                </div>

                <!-- Pen Ink Effects -->
                <div class="pt-2 border-t border-slate-800/60">
                    <label class="flex items-center gap-2 cursor-pointer text-[11px] text-slate-300 hover:text-white">
                        <input type="checkbox" id="penTextureCheck" checked class="w-3.5 h-3.5 accent-rose-500 rounded">
                        <span>Real Ballpen Pressure & Micro Ink Texture</span>
                    </label>
                </div>
            </div>

            <!-- TAB 3: PAGE SETUP & HEADER -->
            <div id="tabContentSetup" class="glass-panel rounded-2xl p-4 space-y-4 hidden animate-fade-in">
                
                <div class="flex items-center gap-2 pb-1 border-b border-slate-800/60">
                    <span class="w-2 h-2 rounded-full bg-rose-500"></span>
                    <h3 class="text-xs font-bold text-white uppercase tracking-wider">Notebook Header Details</h3>
                </div>

                <div class="grid grid-cols-2 gap-3">
                    <div class="space-y-1.5">
                        <label class="text-[11px] font-semibold text-slate-400">Starting Page No.</label>
                        <input id="pageNumberInput" type="number" min="1" max="999" value="1" class="w-full bg-slate-950/80 border border-slate-800 rounded-xl px-3 py-2 text-xs text-white font-mono focus:outline-none focus:border-rose-500">
                    </div>
                    <div class="space-y-1.5">
                        <div class="flex items-center justify-between">
                            <label class="text-[11px] font-semibold text-slate-400">Date Box</label>
                            <button type="button" onclick="setTodayDate()" class="text-[9px] text-rose-400 hover:underline font-bold">Today</button>
                        </div>
                        <input id="pageDateInput" type="text" value="10/11/2026" class="w-full bg-slate-950/80 border border-slate-800 rounded-xl px-3 py-2 text-xs text-white font-mono focus:outline-none focus:border-rose-500">
                    </div>
                </div>

                <!-- Layout Mode -->
                <div class="space-y-2 pt-2 border-t border-slate-800/60">
                    <label class="text-xs font-bold text-slate-300">Spread Layout Mode</label>
                    <div class="grid grid-cols-2 gap-2 text-xs font-semibold">
                        <button type="button" onclick="switchViewMode('dual')" class="p-2.5 rounded-xl border border-rose-500/40 bg-rose-500/10 text-rose-300 flex items-center justify-center gap-1.5">
                            <i class="fas fa-book-open"></i> Dual Register
                        </button>
                        <button type="button" onclick="switchViewMode('single')" class="p-2.5 rounded-xl border border-slate-800 bg-slate-950/60 text-slate-400 hover:text-white flex items-center justify-center gap-1.5">
                            <i class="fas fa-file-alt"></i> Single Page
                        </button>
                    </div>
                </div>

                <div class="bg-slate-950/60 rounded-xl p-3 border border-slate-800 text-[11px] text-slate-400 space-y-1">
                    <p class="font-bold text-slate-300">ℹ️ Spread Pagination Rules:</p>
                    <p>• Left Page: Pages 01, 03, 05... (Spine on right)</p>
                    <p>• Right Page: Pages 02, 04, 06... (Spine on left)</p>
                    <p>• Text automatically overflows across spreads.</p>
                </div>
            </div>

            <!-- Page Quick Summary Badge -->
            <div class="glass-card rounded-2xl p-3 flex items-center justify-between text-xs font-bold text-slate-300">
                <span class="flex items-center gap-2">
                    <i class="fas fa-layer-group text-rose-500"></i>
                    <span id="pageCountBadge">Total 2 Pages Generated</span>
                </span>
                <span class="text-[11px] text-slate-500">Spread 1 / 1</span>
            </div>
        </div>

        <!-- Right Side: Authentic Study Desk Workspace (8 Columns) -->
        <div class="lg:col-span-8 flex flex-col items-center space-y-3">
            
            <!-- Spread Navigation & Status Bar -->
            <div class="w-full glass-panel rounded-2xl px-4 py-2.5 flex flex-wrap items-center justify-between gap-3 shadow-lg">
                
                <!-- Active Spread Indicator -->
                <div class="flex items-center gap-2.5">
                    <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
                    <span id="activeSpreadLabel" class="text-xs font-bold text-white tracking-wide">
                        Open Register: Left Page (Page 01) & Right Page (Page 02)
                    </span>
                </div>

                <!-- Spread Navigation Controls (Palta Buttons) -->
                <div class="flex items-center gap-2">
                    <button id="prevSpreadBtn" onclick="prevSpread()" class="px-3.5 py-1.5 rounded-xl bg-slate-800/90 hover:bg-slate-700 text-xs font-bold text-slate-200 disabled:opacity-30 disabled:cursor-not-allowed transition flex items-center gap-1.5 shadow border border-slate-700/80">
                        <i class="fas fa-chevron-left text-rose-400"></i>
                        <span>Pichla Page (Palta)</span>
                    </button>
                    
                    <span id="spreadIndicator" class="text-xs font-mono font-extrabold text-white bg-slate-950 px-3 py-1 rounded-lg border border-slate-800 shadow-inner">
                        Pages 01 & 02
                    </span>
                    
                    <button id="nextSpreadBtn" onclick="nextSpread()" class="px-3.5 py-1.5 rounded-xl bg-slate-800/90 hover:bg-slate-700 text-xs font-bold text-slate-200 disabled:opacity-30 disabled:cursor-not-allowed transition flex items-center gap-1.5 shadow border border-slate-700/80">
                        <span>Agla Page (Palta)</span>
                        <i class="fas fa-chevron-right text-rose-400"></i>
                    </button>
                </div>
            </div>

            <!-- Workspace / Desk Container -->
            <div class="w-full desk-workspace rounded-3xl p-3 sm:p-6 flex justify-center items-center overflow-x-auto min-h-[660px]">
                
                <!-- DUAL OPEN REGISTER VIEW (Left Page on Left & Right Page on Right) -->
                <div id="dualViewContainer" class="flex items-center justify-center gap-0 max-w-full">
                    
                    <!-- Left Page Container (Spine on Right, Outer Edge on Left) -->
                    <div class="flex flex-col items-center">
                        <div class="w-full flex items-center justify-between text-[11px] font-bold text-slate-400 px-3 pb-1.5">
                            <span class="flex items-center gap-1.5 text-sky-400">
                                <i class="fas fa-file-alt"></i>
                                <span id="leftPageTitle">Left Page (Page 01)</span>
                            </span>
                            <button onclick="downloadSingleCanvas('left')" class="text-[10px] text-slate-400 hover:text-white transition flex items-center gap-1 bg-slate-800/60 px-2 py-0.5 rounded border border-slate-700/60">
                                <i class="fas fa-download text-sky-400"></i> Save JPG
                            </button>
                        </div>
                        <canvas id="leftNotebookCanvas" width="768" height="1024" class="left-page-shadow rounded-l-md bg-white block w-auto max-h-[76vh] max-w-[48vw] object-contain cursor-pointer" onclick="openPageModal('left')" title="Click to view full high-resolution"></canvas>
                    </div>

                    <!-- Right Page Container (Spine on Left, Outer Edge on Right) -->
                    <div class="flex flex-col items-center">
                        <div class="w-full flex items-center justify-between text-[11px] font-bold text-slate-400 px-3 pb-1.5">
                            <span class="flex items-center gap-1.5 text-emerald-400">
                                <i class="fas fa-file-alt"></i>
                                <span id="rightPageTitle">Right Page (Page 02)</span>
                            </span>
                            <button onclick="downloadSingleCanvas('right')" class="text-[10px] text-slate-400 hover:text-white transition flex items-center gap-1 bg-slate-800/60 px-2 py-0.5 rounded border border-slate-700/60">
                                <i class="fas fa-download text-emerald-400"></i> Save JPG
                            </button>
                        </div>
                        <canvas id="rightNotebookCanvas" width="768" height="1024" class="right-page-shadow rounded-r-md bg-white block w-auto max-h-[76vh] max-w-[48vw] object-contain cursor-pointer" onclick="openPageModal('right')" title="Click to view full high-resolution"></canvas>
                    </div>
                </div>

                <!-- SINGLE PAGE VIEW (Full Focus) -->
                <div id="singleViewContainer" class="hidden flex-col items-center">
                    <div class="w-full flex items-center justify-between text-[11px] font-bold text-slate-400 px-2 pb-1.5">
                        <span id="singlePageTitle" class="text-rose-400 font-bold">Page 01 Focus</span>
                        <button onclick="downloadSingleCanvas('single')" class="text-[10px] text-slate-400 hover:text-white transition flex items-center gap-1 bg-slate-800/60 px-2 py-0.5 rounded border border-slate-700/60">
                            <i class="fas fa-download text-rose-400"></i> Save JPG
                        </button>
                    </div>
                    <canvas id="singleNotebookCanvas" width="768" height="1024" class="single-page-shadow rounded-md bg-white block w-auto max-h-[78vh] max-w-[90vw] object-contain cursor-pointer" onclick="openPageModal('single')" title="Click to view full high-resolution"></canvas>
                </div>
            </div>

            <!-- Bottom Pages Navigation Strip -->
            <div class="w-full glass-panel rounded-2xl p-3 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-lg">
                <div class="flex items-center gap-2 text-xs font-bold text-slate-400">
                    <i class="fas fa-th-list text-rose-500"></i>
                    <span>All Pages in Register:</span>
                </div>
                
                <div id="pagesStripContainer" class="flex items-center gap-1.5 overflow-x-auto py-1 max-w-full">
                    <!-- Dynamic Page Buttons inserted via JS -->
                </div>

                <div class="text-[11px] text-slate-500 font-mono hidden md:block">
                    Use Arrow Keys (← / →) to flip pages
                </div>
            </div>
        </div>
    </main>

    <!-- Full Resolution Inspect Modal -->
    <div id="pageModal" class="fixed inset-0 z-50 bg-black/90 backdrop-blur-md hidden flex items-center justify-center p-4">
        <div class="relative max-w-4xl w-full max-h-[92vh] flex flex-col items-center">
            <button onclick="closePageModal()" class="absolute -top-10 right-0 text-white/80 hover:text-white text-xl p-2 font-bold">
                <i class="fas fa-times"></i> Close
            </button>
            <img id="modalImage" class="max-h-[85vh] max-w-full rounded-lg shadow-2xl object-contain bg-white">
        </div>
    </div>

    <!-- Toast Notification Banner -->
    <div id="toastNotification" class="fixed bottom-6 right-6 z-50 transform translate-y-20 opacity-0 transition-all duration-300 pointer-events-none">
        <div class="glass-panel px-4 py-3 rounded-2xl border border-rose-500/40 shadow-2xl shadow-rose-600/30 flex items-center gap-3 text-xs font-bold text-white">
            <span class="w-2.5 h-2.5 rounded-full bg-rose-500 animate-ping"></span>
            <span id="toastMessage">Success</span>
        </div>
    </div>

    <!-- MAIN JAVASCRIPT ENGINE -->
    <script>
        // --- 1. Embedded Authentic Scans Base64 ---
        const BLANK_RIGHT_BASE64 = "data:image/jpeg;base64,''' + right_b64 + r'''";
        const BLANK_LEFT_BASE64 = "data:image/jpeg;base64,''' + left_b64 + r'''";

        // Preload Images
        let rightBgImage = new Image();
        let leftBgImage = new Image();
        let imagesReady = 0;

        function checkImagesLoaded() {
            imagesReady++;
            if (imagesReady >= 2) {
                renderAllPages();
            }
        }
        rightBgImage.onload = checkImagesLoaded;
        rightBgImage.src = BLANK_RIGHT_BASE64;
        leftBgImage.onload = checkImagesLoaded;
        leftBgImage.src = BLANK_LEFT_BASE64;

        // --- 2. Notebook Geometry & Ruling Measurements ---
        const NOTEBOOK_TITLE_Y = 160;
        const NOTEBOOK_LINES = [
            188, 215, 243, 270, 297, 325, 352, 380, 407, 434,
            462, 489, 517, 544, 571, 599, 626, 654, 681, 708,
            736, 763, 791, 818, 845, 873, 900, 928, 944
        ]; // Exactly 28 ruled lines + 1 title line = 29 lines per page

        // --- 3. State Management ---
        let currentInkColor = '#1a3a8a';
        let viewMode = 'dual'; // 'dual' (Default: Left + Right) or 'single'
        let currentSpreadIdx = 0; // 0: Pages 1 & 2; 1: Pages 3 & 4
        let currentSinglePageIdx = 0;
        let generatedPages = [];

        // Elements
        const textInput = document.getElementById('handwritingTextInput');
        const fontSelect = document.getElementById('handwritingFontSelect');
        const fontSizeSlider = document.getElementById('fontSizeSlider');
        const letterSpacingSlider = document.getElementById('letterSpacingSlider');
        const slantSlider = document.getElementById('slantSlider');
        const jitterSlider = document.getElementById('jitterSlider');
        const baselineOffsetSlider = document.getElementById('baselineOffsetSlider');
        const wordSpacingSlider = document.getElementById('wordSpacingSlider');
        const pageNumberInput = document.getElementById('pageNumberInput');
        const pageDateInput = document.getElementById('pageDateInput');
        const penTextureCheck = document.getElementById('penTextureCheck');
        const cleanMarkdownCheck = document.getElementById('cleanMarkdownCheck');

        // Sample Texts
        const samplePhotoText = "# IBPS RRB PO Preparation Plan\n\nMy target is to crack IBPS RRB PO in 2028. For this, I will follow a proper study plan. I will focus on Quantitative Aptitude, Reasoning, English and General Awareness. I will practice daily, solve previous year papers and take mock tests. I will also read newspaper regularly to stay updated with current affairs.";

        const sampleTwoPageText = "# IBPS RRB PO Preparation Plan\n\nMy target is to crack IBPS RRB PO in 2028. For this, I will follow a proper study plan. I will focus on Quantitative Aptitude, Reasoning, English and General Awareness. I will practice daily, solve previous year papers and take mock tests. I will also read newspaper regularly to stay updated with current affairs.\n\n# Daily Study Schedule & Timetable\n\n1. Morning 06:00 AM - 08:00 AM: The Hindu Editorial Analysis & Current Affairs notes.\n2. Morning 08:30 AM - 11:30 AM: Quantitative Aptitude (Number Series, Quadratic, Simplification & DI).\n3. Afternoon 01:00 PM - 03:30 PM: Reasoning Ability (Puzzles, Seating Arrangement & Syllogism).\n4. Evening 04:30 PM - 06:30 PM: English Grammar Rules & Sectional Practice.\n5. Night 08:00 PM - 10:00 PM: Full-length Mock Test & In-depth Error Analysis.\n\n# Strategy for Quantitative Aptitude\n- Master Speed Maths tricks (cubes, squares up to 50, tables up to 30).\n- Practice minimum 5 DI sets daily (Bar graph, Pie chart, Caselet).\n- Focus heavily on Arithmetic topics: Profit & Loss, Time & Work, SI-CI.\n\n# Strategy for Reasoning Ability\n- Solve 4 high-level variable puzzles every single day.\n- Develop 100% accuracy in Blood Relation and Direction Sense.\n- Work on fast scanning technique during the 45-minute prelims exam!";

        const sampleFourPageText = "# IBPS RRB PO Preparation Plan\n\nMy target is to crack IBPS RRB PO in 2028. For this, I will follow a proper study plan. I will focus on Quantitative Aptitude, Reasoning, English and General Awareness. I will practice daily, solve previous year papers and take mock tests. I will also read newspaper regularly to stay updated with current affairs.\n\n# Daily Study Schedule & Timetable\n\n1. Morning 06:00 AM - 08:00 AM: The Hindu Editorial Analysis & Current Affairs notes.\n2. Morning 08:30 AM - 11:30 AM: Quantitative Aptitude (Number Series, Quadratic, Simplification & DI).\n3. Afternoon 01:00 PM - 03:30 PM: Reasoning Ability (Puzzles, Seating Arrangement & Syllogism).\n4. Evening 04:30 PM - 06:30 PM: English Grammar Rules & Sectional Practice.\n5. Night 08:00 PM - 10:00 PM: Full-length Mock Test & In-depth Error Analysis.\n\n# Strategy for Quantitative Aptitude\n- Master Speed Maths tricks (cubes, squares up to 50, tables up to 30).\n- Practice minimum 5 DI sets daily (Bar graph, Pie chart, Caselet).\n- Focus heavily on Arithmetic topics: Profit & Loss, Time & Work, SI-CI.\n\n# Strategy for Reasoning Ability\n- Solve 4 high-level variable puzzles every single day.\n- Develop 100% accuracy in Blood Relation and Direction Sense.\n- Work on fast scanning technique during the 45-minute prelims exam!\n\n# General & Banking Awareness Blueprint\n- Daily RBI Notifications, monetary policy rates and bank mergers.\n- Monthly Current Affairs PDF revision (minimum 3 revisions before exam).\n- Banking terms: CRR, SLR, Repo, Reverse Repo, MSF, Basel-III norms.\n- Government welfare schemes, budget allocations and international summits.\n\n# Mock Test & Final Revision Strategy\n- Attempt 2 full-length prelims mocks every Saturday and Sunday.\n- In-depth mock analysis: Identify silly mistakes, skipped topics and accuracy rate.\n- Maintain separate mistake register for formula revision and vocabulary.\n- Target 65+ marks in Prelims with 95% accuracy to secure final selection!";

        textInput.value = samplePhotoText;

        // --- 4. Tab Navigation in Sidebar ---
        function switchControlTab(tab) {
            const tabs = ['notes', 'pen', 'setup'];
            tabs.forEach(t => {
                const btn = document.getElementById('tabBtn' + t.charAt(0).toUpperCase() + t.slice(1));
                const content = document.getElementById('tabContent' + t.charAt(0).toUpperCase() + t.slice(1));
                if (t === tab) {
                    btn.className = 'flex-1 py-2 px-2.5 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 bg-gradient-to-r from-rose-600 to-rose-500 text-white shadow-md';
                    content.classList.remove('hidden');
                } else {
                    btn.className = 'flex-1 py-2 px-2.5 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 text-slate-400 hover:text-white';
                    content.classList.add('hidden');
                }
            });
        }

        function showToast(msg) {
            const t = document.getElementById('toastNotification');
            const m = document.getElementById('toastMessage');
            m.innerText = msg;
            t.classList.remove('translate-y-20', 'opacity-0');
            setTimeout(() => {
                t.classList.add('translate-y-20', 'opacity-0');
            }, 2500);
        }

        // --- 5. Font & Ink Listeners ---
        fontSelect.addEventListener('change', async function() {
            const fontName = fontSelect.value;
            showToast('Loading font: ' + fontName + '...');
            if (document.fonts) {
                try {
                    await document.fonts.load("24px '" + fontName + "'");
                } catch(e) {}
            }
            renderAllPages();
            showToast('Font ' + fontName + ' ready!');
        });

        function updateIndicators() {
            document.getElementById('fontSizeVal').innerText = fontSizeSlider.value + 'px';
            document.getElementById('letterSpacingVal').innerText = letterSpacingSlider.value + 'px';
            document.getElementById('slantVal').innerText = slantSlider.value + '°';
            const jVal = parseInt(jitterSlider.value);
            document.getElementById('jitterVal').innerText = jVal === 0 ? 'None' : (jVal <= 2 ? 'Natural' : 'Wobbly');
            document.getElementById('baselineOffsetVal').innerText = baselineOffsetSlider.value + 'px';
            document.getElementById('wordSpacingVal').innerText = wordSpacingSlider.value + 'px';

            const txt = textInput.value;
            const words = txt.trim() ? txt.trim().split(/\s+/).length : 0;
            const lines = txt.split('\n').length;
            document.getElementById('charCountBadge').innerText = words + ' Words • ' + lines + ' Lines';
        }

        [fontSizeSlider, letterSpacingSlider, slantSlider, jitterSlider, baselineOffsetSlider, wordSpacingSlider].forEach(slider => {
            slider.addEventListener('input', () => {
                updateIndicators();
                renderAllPages();
            });
        });

        textInput.addEventListener('input', () => {
            updateIndicators();
            renderAllPages();
        });

        pageNumberInput.addEventListener('input', renderAllPages);
        pageDateInput.addEventListener('input', renderAllPages);
        penTextureCheck.addEventListener('change', renderAllPages);
        cleanMarkdownCheck.addEventListener('change', renderAllPages);

        function setInkColor(color, label, elem) {
            currentInkColor = color;
            document.getElementById('activeInkLabel').innerText = label;
            document.querySelectorAll('.ink-swatch').forEach(btn => btn.classList.remove('active'));
            if (elem) elem.classList.add('active');
            renderAllPages();
            showToast(label + ' Selected');
        }

        function setTodayDate() {
            const now = new Date();
            const d = String(now.getDate()).padStart(2, '0');
            const m = String(now.getMonth() + 1).padStart(2, '0');
            const y = now.getFullYear();
            pageDateInput.value = d + '/' + m + '/' + y;
            renderAllPages();
            showToast('Date updated to today: ' + pageDateInput.value);
        }

        function switchViewMode(mode) {
            viewMode = mode;
            const dualBtn = document.getElementById('viewDualBtn');
            const singleBtn = document.getElementById('viewSingleBtn');
            const dualContainer = document.getElementById('dualViewContainer');
            const singleContainer = document.getElementById('singleViewContainer');

            if (mode === 'dual') {
                dualBtn.className = 'px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 bg-gradient-to-r from-rose-600 to-rose-500 text-white shadow-md shadow-rose-600/30';
                singleBtn.className = 'px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white';
                dualContainer.classList.remove('hidden');
                singleContainer.classList.add('hidden');
                renderDualSpread();
            } else {
                singleBtn.className = 'px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 bg-gradient-to-r from-rose-600 to-rose-500 text-white shadow-md shadow-rose-600/30';
                dualBtn.className = 'px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white';
                dualContainer.classList.add('hidden');
                singleContainer.classList.remove('hidden');
                renderSinglePage();
            }
            renderPagesStrip();
        }

        function loadSampleText(type) {
            if (type === 'sample_photo') {
                textInput.value = samplePhotoText;
                fontSelect.value = 'Caveat';
                fontSizeSlider.value = 24;
                letterSpacingSlider.value = 0.5;
                wordSpacingSlider.value = 6;
                slantSlider.value = -3;
                baselineOffsetSlider.value = -3;
                showToast('1-Page Photo Sample Loaded');
            } else if (type === 'two_page') {
                textInput.value = samplePhotoText;
                showToast('2-Page Spread Sample Loaded');
            } else if (type === 'four_page') {
                textInput.value = sampleFourPageText;
                showToast('4-Page Palta Notes Loaded');
            }
            updateIndicators();
            renderAllPages();
        }

        function clearText() {
            textInput.value = '';
            updateIndicators();
            renderAllPages();
            showToast('Text Cleared');
        }

        function pseudoRandom(seed) {
            const x = Math.sin(seed++) * 10000;
            return x - Math.floor(x);
        }

        function measureRenderedWidth(str, ctx, letterSpacing, wordSpacing) {
            let width = 0;
            for (let i = 0; i < str.length; i++) {
                const ch = str[i];
                width += ctx.measureText(ch).width;
                if (ch === ' ') {
                    width += wordSpacing;
                } else {
                    width += letterSpacing;
                }
            }
            return width;
        }

        function cleanHandwritingText(text) {
            if (!cleanMarkdownCheck.checked) return text;
            return text
                .replace(/\*\*(.*?)\*\*/g, '$1')
                .replace(/\*(.*?)\*/g, '$1')
                .replace(/__(.*?)__/g, '$1')
                .replace(/_(.*?)_/g, '$1')
                .replace(/[\u{1F600}-\u{1F64F}\u{1F300}-\u{1F5FF}\u{1F680}-\u{1F6FF}\u{1F700}-\u{1F77F}\u{1F780}-\u{1F7FF}\u{1F800}-\u{1F8FF}\u{1F900}-\u{1F9FF}\u{1FA00}-\u{1FA6F}\u{1FA70}-\u{1FAFF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}]/gu, '');
        }

        // --- 6. Robust Text Pagination Engine (29 lines per page) ---
        function paginateText(rawText, ctx, fontSize, fontName, letterSpacing, wordSpacing) {
            const lines = cleanHandwritingText(rawText).split('\n');
            const maxLineWidth = 535; // Clamped inside ruled paper borders
            const pages = [];
            let currentPageLines = [];

            ctx.font = fontSize + "px '" + fontName + "', cursive, sans-serif";

            for (let i = 0; i < lines.length; i++) {
                const rawLine = lines[i];

                if (rawLine.trim() === '') {
                    currentPageLines.push({ text: '', isHeading: false });
                    if (currentPageLines.length >= 29) {
                        pages.push(currentPageLines);
                        currentPageLines = [];
                    }
                    continue;
                }

                const isHeading = rawLine.startsWith('#');
                const cleanLine = isHeading ? rawLine.replace(/^#+\s*/, '') : rawLine;
                const activeFontSize = isHeading ? (fontSize + 2) : fontSize;
                ctx.font = (isHeading ? 'bold ' : '') + activeFontSize + "px '" + fontName + "', cursive, sans-serif";

                const words = cleanLine.split(' ');
                let currentLineStr = '';

                for (let w = 0; w < words.length; w++) {
                    const word = words[w];
                    const testLine = currentLineStr ? (currentLineStr + ' ' + word) : word;
                    const testWidth = measureRenderedWidth(testLine, ctx, letterSpacing, wordSpacing);

                    if (testWidth <= maxLineWidth) {
                        currentLineStr = testLine;
                    } else {
                        if (currentLineStr) {
                            currentPageLines.push({ text: currentLineStr, isHeading: isHeading });
                            if (currentPageLines.length >= 29) {
                                pages.push(currentPageLines);
                                currentPageLines = [];
                            }
                        }
                        currentLineStr = word;
                    }
                }

                if (currentLineStr) {
                    currentPageLines.push({ text: currentLineStr, isHeading: isHeading });
                    if (currentPageLines.length >= 29) {
                        pages.push(currentPageLines);
                        currentPageLines = [];
                    }
                }
            }

            if (currentPageLines.length > 0 || pages.length === 0) {
                pages.push(currentPageLines);
            }

            return pages;
        }

        // --- 7. Page Canvas Renderer ---
        function renderPageToCanvas(pageData, targetCanvas) {
            const ctx = targetCanvas.getContext('2d');
            const width = targetCanvas.width;
            const height = targetCanvas.height;
            const isLeftPage = pageData.side === 'left';

            // Draw genuine authentic scan: Left page has spine on right; Right page has spine on left
            const bgImg = isLeftPage ? leftBgImage : rightBgImage;
            if (bgImg && bgImg.complete && bgImg.naturalWidth > 0) {
                ctx.drawImage(bgImg, 0, 0, width, height);
            } else {
                ctx.fillStyle = '#ffffff';
                ctx.fillRect(0, 0, width, height);
            }

            const fontName = fontSelect.value;
            const baseFontSize = parseInt(fontSizeSlider.value);
            const letterSpacing = parseFloat(letterSpacingSlider.value);
            const wordSpacing = parseFloat(wordSpacingSlider.value);
            const slantAngle = (parseInt(slantSlider.value) * Math.PI) / 180;
            const jitterLevel = parseInt(jitterSlider.value);
            const baselineOffset = parseInt(baselineOffsetSlider.value);
            const maxAllowedX = isLeftPage ? 665 : 680;

            // Page Number & Date in Header Box
            const pageNo = pageData.pageNumber;
            const pageDate = pageDateInput.value.trim();

            ctx.save();
            ctx.font = "600 18px '" + fontName + "', cursive, sans-serif";
            ctx.fillStyle = currentInkColor;
            ctx.globalAlpha = 0.92;

            if (pageNo) {
                ctx.fillText(pageNo, 630, 60);
            }
            if (pageDate) {
                ctx.fillText(pageDate, 622, 90);
            }
            ctx.restore();

            // Render Notes Lines
            const lines = pageData.lines || [];
            let seed = (parseInt(pageData.pageIndex) || 0) * 1000 + 101;

            for (let l = 0; l < lines.length; l++) {
                if (l >= NOTEBOOK_LINES.length) break;

                const lineObj = lines[l];
                if (!lineObj || !lineObj.text) continue;

                const textLine = lineObj.text;
                const isHeading = lineObj.isHeading;
                const activeFontSize = isHeading ? (baseFontSize + 3) : baseFontSize;

                ctx.font = (isHeading ? '600 ' : '') + activeFontSize + "px '" + fontName + "', cursive, sans-serif";

                const lineBlueY = NOTEBOOK_LINES[l];
                const yJitter = (jitterLevel * 0.5) * (pseudoRandom(seed++) - 0.5);
                const drawY = lineBlueY + baselineOffset + yJitter;

                let drawX = 120 + ((pseudoRandom(seed++) - 0.5) * jitterLevel);

                // If heading, center it horizontally between left margin (x=120) and maxAllowedX
                if (isHeading) {
                    const headingWidth = measureRenderedWidth(textLine, ctx, letterSpacing, wordSpacing);
                    const writableCenter = (120 + maxAllowedX) / 2;
                    drawX = Math.max(120, writableCenter - (headingWidth / 2));
                }

                const actualStartX = drawX;

                ctx.save();
                ctx.fillStyle = currentInkColor;
                ctx.transform(1, 0, Math.tan(slantAngle), 1, 0, 0);

                if (penTextureCheck.checked) {
                    ctx.shadowColor = currentInkColor;
                    ctx.shadowBlur = 0.4;
                }

                for (let c = 0; c < textLine.length; c++) {
                    const ch = textLine[c];
                    if (drawX > maxAllowedX) break;

                    const chWidth = ctx.measureText(ch).width;
                    const charYJitter = (jitterLevel * 0.3) * (pseudoRandom(seed++) - 0.5);
                    const charAlpha = 0.88 + (pseudoRandom(seed++) * 0.12);

                    ctx.globalAlpha = isHeading ? 0.98 : charAlpha;
                    ctx.fillText(ch, drawX, drawY + charYJitter);

                    if (ch === ' ') {
                        drawX += chWidth + wordSpacing;
                    } else {
                        drawX += chWidth + letterSpacing;
                    }
                }

                // Heading Double Underline matching user photo!
                if (isHeading) {
                    const headingWidth = measureRenderedWidth(textLine, ctx, letterSpacing, wordSpacing);
                    const startU = Math.max(115, actualStartX - 8);
                    const endU = Math.min(actualStartX + headingWidth + 8, maxAllowedX);

                    ctx.lineWidth = 1.3;
                    ctx.strokeStyle = currentInkColor;
                    ctx.globalAlpha = 0.88;

                    // First underline
                    ctx.beginPath();
                    ctx.moveTo(startU, drawY + 4);
                    ctx.lineTo(endU, drawY + 4);
                    ctx.stroke();

                    // Second underline
                    ctx.beginPath();
                    ctx.moveTo(startU, drawY + 8);
                    ctx.lineTo(endU, drawY + 8);
                    ctx.stroke();
                }

                ctx.restore();
            }
        }

        // --- 8. Render All Pages & Manage Spreads ---
        function renderAllPages() {
            const fontName = fontSelect.value;
            const baseFontSize = parseInt(fontSizeSlider.value);
            const letterSpacing = parseFloat(letterSpacingSlider.value);
            const wordSpacing = parseFloat(wordSpacingSlider.value);
            const startingNum = parseInt(pageNumberInput.value) || 1;

            const measureCanvas = document.createElement('canvas');
            measureCanvas.width = 768;
            measureCanvas.height = 1024;
            const mCtx = measureCanvas.getContext('2d');

            const text = textInput.value;
            const paginatedLines = paginateText(text, mCtx, baseFontSize, fontName, letterSpacing, wordSpacing);

            generatedPages = [];
            for (let p = 0; p < paginatedLines.length; p++) {
                const pNum = startingNum + p;
                const formattedNum = pNum < 10 ? '0' + pNum : '' + pNum;
                const side = (p % 2 === 0) ? 'left' : 'right';

                generatedPages.push({
                    pageIndex: p,
                    pageNumber: formattedNum,
                    side: side,
                    lines: paginatedLines[p]
                });
            }

            // Ensure even number of pages for open register view
            if (generatedPages.length % 2 !== 0) {
                const nextNum = startingNum + generatedPages.length;
                generatedPages.push({
                    pageIndex: generatedPages.length,
                    pageNumber: nextNum < 10 ? '0' + nextNum : '' + nextNum,
                    side: 'right',
                    lines: []
                });
            }

            const totalPages = generatedPages.length;
            document.getElementById('pageCountBadge').innerText = 'Total ' + totalPages + ' Pages Generated';

            if (viewMode === 'dual') {
                renderDualSpread();
            } else {
                renderSinglePage();
            }

            renderPagesStrip();
        }

        // --- 9. Dual Spread Renderer ---
        function renderDualSpread() {
            const totalSpreads = Math.max(1, Math.ceil(generatedPages.length / 2));
            if (currentSpreadIdx >= totalSpreads) currentSpreadIdx = totalSpreads - 1;
            if (currentSpreadIdx < 0) currentSpreadIdx = 0;

            const leftIdx = currentSpreadIdx * 2;
            const rightIdx = leftIdx + 1;

            const leftPage = generatedPages[leftIdx] || { pageIndex: leftIdx, pageNumber: '01', side: 'left', lines: [] };
            const rightPage = generatedPages[rightIdx] || { pageIndex: rightIdx, pageNumber: '02', side: 'right', lines: [] };

            const leftCanvas = document.getElementById('leftNotebookCanvas');
            const rightCanvas = document.getElementById('rightNotebookCanvas');

            renderPageToCanvas(leftPage, leftCanvas);
            renderPageToCanvas(rightPage, rightCanvas);

            document.getElementById('leftPageTitle').innerText = 'Left Page (Page ' + leftPage.pageNumber + ')';
            document.getElementById('rightPageTitle').innerText = 'Right Page (Page ' + rightPage.pageNumber + ')';

            document.getElementById('activeSpreadLabel').innerText = 'Open Register: Spread ' + (currentSpreadIdx + 1) + ' — Left Page (Page ' + leftPage.pageNumber + ') & Right Page (Page ' + rightPage.pageNumber + ')';
            document.getElementById('spreadIndicator').innerText = 'Pages ' + leftPage.pageNumber + ' & ' + rightPage.pageNumber;

            document.getElementById('prevSpreadBtn').disabled = (currentSpreadIdx === 0);
            document.getElementById('nextSpreadBtn').disabled = (currentSpreadIdx >= totalSpreads - 1);
        }

        // --- 10. Single Page Renderer ---
        function renderSinglePage() {
            const totalPages = Math.max(1, generatedPages.length);
            if (currentSinglePageIdx >= totalPages) currentSinglePageIdx = totalPages - 1;
            if (currentSinglePageIdx < 0) currentSinglePageIdx = 0;

            const pageData = generatedPages[currentSinglePageIdx] || { pageIndex: currentSinglePageIdx, pageNumber: '01', side: 'left', lines: [] };
            const singleCanvas = document.getElementById('singleNotebookCanvas');

            renderPageToCanvas(pageData, singleCanvas);

            document.getElementById('singlePageTitle').innerText = 'Page ' + pageData.pageNumber + ' (' + (pageData.side === 'left' ? 'Left Page' : 'Right Page') + ' Focus)';
            document.getElementById('activeSpreadLabel').innerText = 'Viewing Page ' + pageData.pageNumber + ' of ' + totalPages;
            document.getElementById('spreadIndicator').innerText = 'Page ' + pageData.pageNumber + ' / ' + totalPages;

            document.getElementById('prevSpreadBtn').disabled = (currentSinglePageIdx === 0);
            document.getElementById('nextSpreadBtn').disabled = (currentSinglePageIdx >= totalPages - 1);
        }

        // --- 11. Pages Carousel Strip ---
        function renderPagesStrip() {
            const stripContainer = document.getElementById('pagesStripContainer');
            stripContainer.innerHTML = '';

            for (let i = 0; i < generatedPages.length; i++) {
                const p = generatedPages[i];
                const btn = document.createElement('button');
                const isLeft = (p.side === 'left');
                const active = (viewMode === 'dual' && Math.floor(i / 2) === currentSpreadIdx) || (viewMode === 'single' && currentSinglePageIdx === i);

                btn.className = 'px-3 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 border whitespace-nowrap ' + 
                    (active ? 'bg-gradient-to-r from-rose-600 to-rose-500 text-white border-rose-500 shadow-md shadow-rose-600/30' : 'bg-slate-900/90 text-slate-400 border-slate-800 hover:text-white hover:border-slate-700');

                btn.innerHTML = '<span class="w-2 h-2 rounded-full ' + (isLeft ? 'bg-sky-400' : 'bg-emerald-400') + '"></span>' +
                                '<span>Page ' + p.pageNumber + ' (' + (isLeft ? 'Left' : 'Right') + ')</span>';

                btn.onclick = function() {
                    if (viewMode === 'dual') {
                        currentSpreadIdx = Math.floor(i / 2);
                        renderDualSpread();
                    } else {
                        currentSinglePageIdx = i;
                        renderSinglePage();
                    }
                    renderPagesStrip();
                    showToast('Switched to Page ' + p.pageNumber);
                };

                stripContainer.appendChild(btn);
            }
        }

        // --- 12. Flip Navigation ---
        function prevSpread() {
            if (viewMode === 'dual') {
                if (currentSpreadIdx > 0) {
                    currentSpreadIdx--;
                    renderDualSpread();
                    renderPagesStrip();
                    showToast('Spread Palta: Pages ' + (currentSpreadIdx*2+1) + ' & ' + (currentSpreadIdx*2+2));
                }
            } else {
                if (currentSinglePageIdx > 0) {
                    currentSinglePageIdx--;
                    renderSinglePage();
                    renderPagesStrip();
                }
            }
        }

        function nextSpread() {
            if (viewMode === 'dual') {
                const totalSpreads = Math.ceil(generatedPages.length / 2);
                if (currentSpreadIdx < totalSpreads - 1) {
                    currentSpreadIdx++;
                    renderDualSpread();
                    renderPagesStrip();
                    showToast('Spread Palta: Pages ' + (currentSpreadIdx*2+1) + ' & ' + (currentSpreadIdx*2+2));
                }
            } else {
                if (currentSinglePageIdx < generatedPages.length - 1) {
                    currentSinglePageIdx++;
                    renderSinglePage();
                    renderPagesStrip();
                }
            }
        }

        // --- 13. Download & Export ---
        function downloadSingleCanvas(which) {
            let canvas = null;
            let name = 'RozgarOne_Notebook_Page';
            if (which === 'left') {
                canvas = document.getElementById('leftNotebookCanvas');
                const pageNo = generatedPages[currentSpreadIdx * 2]?.pageNumber || '01';
                name = 'RozgarOne_Page_' + pageNo + '_Left';
            } else if (which === 'right') {
                canvas = document.getElementById('rightNotebookCanvas');
                const pageNo = generatedPages[currentSpreadIdx * 2 + 1]?.pageNumber || '02';
                name = 'RozgarOne_Page_' + pageNo + '_Right';
            } else {
                canvas = document.getElementById('singleNotebookCanvas');
                const pageNo = generatedPages[currentSinglePageIdx]?.pageNumber || '01';
                name = 'RozgarOne_Page_' + pageNo;
            }

            const link = document.createElement('a');
            link.download = name + '.jpg';
            link.href = canvas.toDataURL('image/jpeg', 0.95);
            link.click();
            showToast('✓ ' + name + '.jpg Downloaded!');
        }

        function downloadCurrentSpreadImage() {
            const leftCanvas = document.getElementById('leftNotebookCanvas');
            const rightCanvas = document.getElementById('rightNotebookCanvas');

            const spreadCanvas = document.createElement('canvas');
            spreadCanvas.width = 1536; // 768 * 2
            spreadCanvas.height = 1024;
            const sCtx = spreadCanvas.getContext('2d');

            sCtx.drawImage(leftCanvas, 0, 0);
            sCtx.drawImage(rightCanvas, 768, 0);

            const leftPageNo = generatedPages[currentSpreadIdx * 2]?.pageNumber || '01';
            const rightPageNo = generatedPages[currentSpreadIdx * 2 + 1]?.pageNumber || '02';

            const link = document.createElement('a');
            link.download = 'RozgarOne_Register_Pages_' + leftPageNo + '_' + rightPageNo + '.jpg';
            link.href = spreadCanvas.toDataURL('image/jpeg', 0.95);
            link.click();
            showToast('✓ Full Open Register Spread Downloaded!');
        }

        async function downloadAllPagesPDF() {
            showToast('⏳ Generating High-Res Multi-page PDF...');
            const { jsPDF } = window.jspdf;
            const pdf = new jsPDF({
                orientation: 'portrait',
                unit: 'mm',
                format: 'a4'
            });

            const tempCanvas = document.createElement('canvas');
            tempCanvas.width = 768;
            tempCanvas.height = 1024;

            for (let i = 0; i < generatedPages.length; i++) {
                if (i > 0) pdf.addPage('a4', 'portrait');

                const pageData = generatedPages[i];
                renderPageToCanvas(pageData, tempCanvas);

                const imgData = tempCanvas.toDataURL('image/jpeg', 0.92);
                pdf.addImage(imgData, 'JPEG', 0, 0, 210, 297);
            }

            pdf.save('RozgarOne_Handwritten_Notes_Complete.pdf');
            showToast('✓ RozgarOne Complete PDF Saved Successfully!');
        }

        // --- 14. Full-Res Modal View ---
        function openPageModal(which) {
            let canvas = null;
            if (which === 'left') canvas = document.getElementById('leftNotebookCanvas');
            else if (which === 'right') canvas = document.getElementById('rightNotebookCanvas');
            else canvas = document.getElementById('singleNotebookCanvas');

            const modal = document.getElementById('pageModal');
            const modalImg = document.getElementById('modalImage');
            modalImg.src = canvas.toDataURL('image/jpeg', 0.98);
            modal.classList.remove('hidden');
        }

        function closePageModal() {
            document.getElementById('pageModal').classList.add('hidden');
        }

        // --- 15. Keyboard Navigation ---
        document.addEventListener('keydown', function(e) {
            if (e.target.tagName === 'TEXTAREA' || e.target.tagName === 'INPUT') return;
            if (e.key === 'ArrowLeft') prevSpread();
            else if (e.key === 'ArrowRight') nextSpread();
            else if (e.key === 'Escape') closePageModal();
        });

        // Initialize
        updateIndicators();
        renderAllPages();
    </script>
</body>
</html>
'''

output_path = os.path.join(base_dir, "frontend", "text-to-handwriting.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"[SUCCESS] Ultra-Modern UI Built at: {output_path} ({len(html_content)} bytes)")
