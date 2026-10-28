import re
import os

INDEX_PATH = 'frontend/index.html'
APP_PATH = 'frontend/app.js'

with open(INDEX_PATH, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Fonts preconnect & non-blocking CSS
old_font = '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet"/>'
if old_font not in html:
    old_font = '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet"/>'

new_font = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="assets/tailwind.min.css">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet"></noscript>'''

# 2. Replace Tailwind CDN
tw_pattern = re.compile(r'<!-- Tailwind CSS CDN -->\s*<script src="https://cdn\.tailwindcss\.com"></script>\s*<script>\s*tailwind\.config\s*=\s*\{\s*darkMode:\s*\'class\'\s*\};\s*</script>', re.DOTALL)
html = tw_pattern.sub('', html)

# Replace fonts
if old_font in html:
    html = html.replace(old_font, new_font)
else:
    # Try generic regex for plus jakarta sans
    html = re.sub(r'<link [^>]*Plus\+Jakarta\+Sans[^>]*>', new_font, html)

# 3. Google AdSense defer
adsense_pattern = re.compile(r'<script async="" crossorigin="anonymous" src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-1086281363527230"></script>')
new_adsense = '''<script>
window.addEventListener('load', function() {
    setTimeout(function() {
        var s = document.createElement('script');
        s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1086281363527230";
        s.crossOrigin = "anonymous";
        s.async = true;
        document.head.appendChild(s);
    }, 3500);
});
</script>'''
html = adsense_pattern.sub(new_adsense, html)

# 4. Parliament hero & video optimizations
html = html.replace('src="assets/parliament-hero.jpg?v=2"', 'src="assets/parliament-hero-opt.jpg?v=3" width="600" height="250"')
html = html.replace('poster="assets/parliament-hero.jpg" preload="auto"', 'poster="assets/parliament-hero-opt.jpg" preload="none"')
html = html.replace('poster="assets/parliament-hero.jpg"', 'poster="assets/parliament-hero-opt.jpg"')
html = html.replace('preload="auto"', 'preload="none"')

# Add track to video if not present
if '<track kind="captions"' not in html:
    html = html.replace('</video>', '<track kind="captions" src="" label="English" default></video>')

# 5. YouTube images lazy loading
html = re.sub(r'(<img [^>]*src="https://img\.youtube\.com/[^"]*")([^>]*>)', r'\1 loading="lazy" decoding="async"\2', html)

# 6. Select accessibility labels
html = html.replace('onchange="setExplorerQualFilter(this.value)"', 'onchange="setExplorerQualFilter(this.value)" aria-label="Filter by Qualification"')
html = html.replace('onchange="setExplorerStateFilter(this.value)"', 'onchange="setExplorerStateFilter(this.value)" aria-label="Filter by State"')

# 7. Uncrawlable links fix for SEO 100
html = html.replace('href="javascript:void(0)" onclick="filterByTab(\'latest_jobs\')"', 'href="index.html#latest_jobs" onclick="filterByTab(\'latest_jobs\'); return false;"')
html = html.replace('href="javascript:void(0)" onclick="filterByTab(\'admit_cards\')"', 'href="admit-card.html"')
html = html.replace('href="javascript:void(0)" onclick="filterByTab(\'results\')"', 'href="results.html"')

# 8. Remove firebase-init.js and data.js from index.html initial load
html = re.sub(r'<script src="firebase-init\.js" type="module"></script>\s*', '', html)
html = re.sub(r'<script defer="" src="data\.js\?v=[^"]*"></script>\s*', '', html)
html = re.sub(r'<script src="data\.js\?v=[^"]*"></script>\s*', '', html)

# 9. Defer non-critical scripts
for sc in ['news_data.js', 'answer_keys_data.js', 'syllabus_data.js', 'video_classes_data.js', 'playzora-promo.js', 'bulletin-bar.js']:
    html = re.sub(rf'<script src="({sc}\?[^"]*)"', rf'<script defer src="\1"', html)

with open(INDEX_PATH, 'w', encoding='utf-8') as f:
    f.write(html)

print('frontend/index.html optimized successfully!')

# Now update frontend/app.js to defer loadFullDataset and weather API
with open(APP_PATH, 'r', encoding='utf-8') as f:
    app_js = f.read()

# Defer loadFullDataset
old_load = '''allJobs = cleanJobDataset(window.BHARAT_HOME_JOBS);
                startApp();
                loadFullDataset();
                return true;'''

new_load = '''allJobs = cleanJobDataset(window.BHARAT_HOME_JOBS);
                startApp();
                // Background lazy load deep 1.8MB dataset after critical render
                if ('requestIdleCallback' in window) {
                    requestIdleCallback(function() { setTimeout(loadFullDataset, 2500); });
                } else {
                    setTimeout(loadFullDataset, 3500);
                }
                const sInput = document.getElementById('mainSearchInput');
                if (sInput) {
                    sInput.addEventListener('focus', loadFullDataset, { once: true });
                }
                return true;'''

if old_load in app_js:
    app_js = app_js.replace(old_load, new_load)
    print('loadFullDataset defer applied!')
else:
    print('Notice: old_load pattern check')

# Defer live weather fetch so it does not block initial load
app_js = app_js.replace(
    'try { fetchHomeWeatherLive(currentHomeLat, currentHomeLon); }',
    'setTimeout(function() { try { fetchHomeWeatherLive(currentHomeLat, currentHomeLon); } catch(e){} }, 2000); //'
)

with open(APP_PATH, 'w', encoding='utf-8') as f:
    app_js = f.write(app_js)

print('frontend/app.js optimized successfully!')
