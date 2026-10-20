# -*- coding: utf-8 -*-
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Favicon links
favicon_tags = """    <!-- Favicon & Google Search Result Snippet Icons -->
    <link rel="icon" href="/favicon.ico" sizes="any">
    <link rel="icon" type="image/svg+xml" href="assets/logo-icon.svg">
    <link rel="icon" type="image/png" sizes="48x48" href="assets/favicon-48x48.png">
    <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32x32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="assets/favicon-16x16.png">
    <link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">
    <link rel="manifest" href="manifest.json">

    <!-- Tailwind CSS CDN -->"""

html = html.replace('    <!-- Tailwind CSS CDN -->', favicon_tags, 1)

# 2. Update og:image to the rich 1200x630 banner
html = html.replace(
    '<meta property="og:image" content="https://rozgarone.web.app/assets/hero-banner.jpg">\n    <meta property="og:image:width" content="800">\n    <meta property="og:image:height" content="500">',
    '<meta property="og:image" content="https://rozgarone.web.app/assets/og-image.jpg">\n    <meta property="og:image:width" content="1200">\n    <meta property="og:image:height" content="630">'
)
html = html.replace(
    '<meta name="twitter:image" content="https://rozgarone.web.app/assets/hero-banner.jpg">',
    '<meta name="twitter:image" content="https://rozgarone.web.app/assets/og-image.jpg">'
)

# 3. Update Navbar Logo Icon with official Brand Mark and Typography
old_navbar_icon = """                <!-- Classical Building Logo Icon -->
                <a href="index.html" class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-base sm:text-lg shadow-sm hover:bg-blue-700 transition-colors shrink-0">
                    <svg class="w-6 h-6" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M12 3L2 9v2h20V9L12 3zm0 3.84L16.27 9H7.73L12 6.84zM4 13h3v6H4v-6zm6 0h4v6h-4v-6zm7 0h3v6h-3v-6zM2 20v2h20v-2H2z"/>
                    </svg>
                </a>"""

new_navbar_brand = """                <!-- RozgarOne Official Brand Logo -->
                <a href="index.html" class="flex items-center gap-2 sm:gap-2.5 group shrink-0 py-1" title="RozgarOne — Home">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne Logo" class="w-8 h-8 sm:w-9 sm:h-9 rounded-xl shadow-xs group-hover:scale-105 transition-transform">
                    <div class="flex flex-col">
                        <div class="flex items-center gap-1 leading-none">
                            <span class="text-base sm:text-lg font-black tracking-tight text-slate-900">Rozgar<span class="text-blue-600">One</span></span>
                            <span class="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
                        </div>
                        <span class="text-[9px] font-bold text-slate-400 tracking-wider uppercase leading-tight hidden xs:inline-block">Govt Jobs Portal</span>
                    </div>
                </a>"""

html = html.replace(old_navbar_icon, new_navbar_brand)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated frontend/index.html with brand identity and Google favicon links!")

# Update trending and closing soon pages as well
for fn in ['frontend/trending.html', 'frontend/closing-soon.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        t = f.read()
    
    # Add favicons in head
    if '<link rel="icon"' not in t:
        t = t.replace('<script src="https://cdn.tailwindcss.com"></script>', 
                      '<link rel="icon" href="/favicon.ico" sizes="any">\n    <link rel="icon" type="image/png" sizes="48x48" href="assets/favicon-48x48.png">\n    <link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">\n    <script src="https://cdn.tailwindcss.com"></script>')
    
    # Replace logo in nav
    old_logo_box = '<a href="index.html" class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-lg shadow-sm">'
    new_logo_box = """<a href="index.html" class="flex items-center gap-2 group shrink-0" title="RozgarOne">
                    <img src="assets/favicon-48x48.png" alt="RozgarOne" class="w-9 h-9 rounded-xl shadow-xs">
                    <span class="text-lg font-black tracking-tight text-slate-900 hidden sm:inline">Rozgar<span class="text-blue-600">One</span></span>
                </a>"""
    
    import re
    t = re.sub(r'<a href="index\.html" class="w-10 h-10[^>]*>.*?</a>', new_logo_box, t, count=1, flags=re.DOTALL)
    
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(t)
    print(f"Updated {fn} with favicons and brand logo")
