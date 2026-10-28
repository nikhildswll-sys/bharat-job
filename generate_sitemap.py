import os
import glob
from datetime import datetime

def generate_sitemap():
    base_url = 'https://rozgarone.online'
    today = datetime.now().strftime('%Y-%m-%d')

    urls = [
        (f'{base_url}/', '1.0', 'daily'),
        (f'{base_url}/prep', '0.9', 'daily'),
        (f'{base_url}/news', '0.9', 'daily'),
        (f'{base_url}/tools', '0.9', 'weekly'),
        (f'{base_url}/market', '0.8', 'daily'),
        (f'{base_url}/state-jobs', '0.8', 'daily'),
        (f'{base_url}/trending', '0.8', 'daily'),
        (f'{base_url}/closing-soon', '0.8', 'daily'),
        (f'{base_url}/gold-silver', '0.7', 'daily'),
        (f'{base_url}/fuel', '0.7', 'daily'),
        (f'{base_url}/weather', '0.7', 'daily'),
        (f'{base_url}/blog', '0.7', 'daily'),
        (f'{base_url}/advertise', '0.6', 'monthly'),
        (f'{base_url}/faq', '0.5', 'monthly'),
        (f'{base_url}/privacy', '0.4', 'monthly'),
        (f'{base_url}/terms', '0.4', 'monthly'),
        (f'{base_url}/disclaimer', '0.4', 'monthly'),
        (f'{base_url}/contact', '0.4', 'monthly'),
    ]

    post_files = glob.glob('frontend/posts/*.html')
    print(f'Adding {len(post_files)} job posts to sitemap...')

    for pf in post_files:
        fname = os.path.basename(pf)
        slug = fname[:-5] if fname.endswith('.html') else fname
        urls.append((f'{base_url}/posts/{slug}', '0.7', 'weekly'))

    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, prio, freq in urls:
        xml.append('  <url>')
        xml.append(f'    <loc>{loc}</loc>')
        xml.append(f'    <lastmod>{today}</lastmod>')
        xml.append(f'    <changefreq>{freq}</changefreq>')
        xml.append(f'    <priority>{prio}</priority>')
        xml.append('  </url>')
    xml.append('</urlset>')

    sitemap_text = '\n'.join(xml)
    robots_text = "User-agent: *\nAllow: /\n\nSitemap: https://rozgarone.online/sitemap.xml\nSitemap: https://rozgarone.online/stories-sitemap.xml\n"

    # Write to frontend/
    with open('frontend/sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(sitemap_text)
    with open('frontend/robots.txt', 'w', encoding='utf-8') as f:
        f.write(robots_text)

    # Write to public/
    os.makedirs('public', exist_ok=True)
    with open('public/sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(sitemap_text)
    with open('public/robots.txt', 'w', encoding='utf-8') as f:
        f.write(robots_text)

    print(f'Generated sitemap.xml and robots.txt in frontend/ and public/ successfully!')

if __name__ == '__main__':
    generate_sitemap()
