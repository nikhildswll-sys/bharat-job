import os
import glob
from datetime import datetime

def generate_sitemap():
    base_url = 'https://rozgarone.web.app'
    today = datetime.now().strftime('%Y-%m-%d')

    urls = [
        (f'{base_url}/', '1.0', 'hourly'),
        (f'{base_url}/market.html', '0.9', 'hourly'),
        (f'{base_url}/gold-silver.html', '0.9', 'hourly'),
        (f'{base_url}/fuel.html', '0.9', 'hourly'),
        (f'{base_url}/weather.html', '0.9', 'hourly'),
        (f'{base_url}/state-jobs.html', '0.9', 'daily'),
        (f'{base_url}/news.html', '0.9', 'hourly'),
        (f'{base_url}/trending.html', '0.9', 'daily'),
        (f'{base_url}/closing-soon.html', '0.9', 'daily'),
        (f'{base_url}/prep.html', '0.8', 'weekly'),
        (f'{base_url}/blog.html', '0.8', 'daily'),
        (f'{base_url}/tools.html', '0.8', 'weekly'),
        (f'{base_url}/api.html', '0.8', 'weekly'),
        (f'{base_url}/faq.html', '0.7', 'monthly'),
        (f'{base_url}/privacy.html', '0.7', 'monthly'),
        (f'{base_url}/terms.html', '0.7', 'monthly'),
        (f'{base_url}/disclaimer.html', '0.7', 'monthly'),
        (f'{base_url}/contact.html', '0.7', 'monthly'),
    ]

    post_files = glob.glob('frontend/posts/*.html')
    print(f'Adding {len(post_files)} job posts to sitemap...')

    for pf in post_files:
        fname = os.path.basename(pf)
        urls.append((f'{base_url}/posts/{fname}', '0.7', 'weekly'))

    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, prio, freq in urls:
        xml.append('  <url>')
        xml.append(f'    <loc>{loc}</loc>')
        xml.append(f'    <lastmod>{today}</lastmod>')
        xml.append(f'    <changefreq>{freq}</changefreq>')
        xml.append(f'    <priority>{prio}</priority>')
        xml.append('  </url>')
    xml.append('</urlset>')

    with open('frontend/sitemap.xml', 'w', encoding='utf-8') as f:
        f.write('\n'.join(xml))

    with open('frontend/robots.txt', 'w', encoding='utf-8') as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: https://rozgarone.web.app/sitemap.xml\n")

    print(f'Generated frontend/sitemap.xml ({os.path.getsize("frontend/sitemap.xml")/1024:.1f} KB) and frontend/robots.txt successfully!')

if __name__ == '__main__':
    generate_sitemap()
