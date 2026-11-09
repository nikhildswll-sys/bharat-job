import os
import glob
import re
from datetime import datetime, timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
POSTS_DIR = os.path.join(FRONTEND_DIR, "posts")

BASE_URL = "https://rozgarone.online"
CHUNK_SIZE = 2000

STATIC_PAGES = [
    ('/', 1.0, 'daily'),
    ('/private-jobs', 1.0, 'daily'),
    ('/latest-jobs', 0.9, 'daily'),
    ('/admit-card', 0.9, 'daily'),
    ('/results', 0.9, 'daily'),
    ('/answer-key', 0.9, 'daily'),
    ('/admission', 0.9, 'daily'),
    ('/documents', 0.9, 'daily'),
    ('/10th-pass-jobs', 0.9, 'daily'),
    ('/12th-pass-jobs', 0.9, 'daily'),
    ('/graduate-jobs', 0.9, 'daily'),
    ('/banking-jobs', 0.9, 'daily'),
    ('/railway-jobs', 0.9, 'daily'),
    ('/ssc-jobs', 0.9, 'daily'),
    ('/haryana-jobs', 0.9, 'daily'),
    ('/state-jobs', 0.9, 'daily'),
    ('/outsourcing-jobs', 0.9, 'daily'),
    ('/syllabus', 0.9, 'daily'),
    ('/schemes', 0.9, 'daily'),
    ('/prep', 0.9, 'daily'),
    ('/tools', 0.9, 'weekly'),
    ('/trending', 0.9, 'daily'),
    ('/closing-soon', 0.9, 'daily'),
    ('/news', 0.9, 'daily'),
    ('/live-tv', 0.8, 'daily'),
    ('/marketplace', 0.8, 'daily'),
    ('/market', 0.8, 'daily'),
    ('/gold-silver', 0.8, 'daily'),
    ('/fuel', 0.8, 'daily'),
    ('/weather', 0.8, 'daily'),
    ('/widgets', 0.8, 'daily'),
    ('/download-app', 0.8, 'daily'),
    ('/blog', 0.8, 'daily'),
    ('/about', 0.5, 'monthly'),
    ('/contact', 0.5, 'monthly'),
    ('/faq', 0.5, 'monthly'),
    ('/privacy', 0.5, 'monthly'),
    ('/terms', 0.5, 'monthly'),
    ('/disclaimer', 0.5, 'monthly'),
    ('/advertise', 0.5, 'monthly'),
    ('/api', 0.5, 'monthly'),
]

def build_urlset_xml(entries):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    for loc, lastmod, freq, prio in entries:
        lines.append('  <url>')
        lines.append(f'    <loc>{loc}</loc>')
        lines.append(f'    <lastmod>{lastmod}</lastmod>')
        lines.append(f'    <changefreq>{freq}</changefreq>')
        lines.append(f'    <priority>{prio:.1f}</priority>')
        lines.append('  </url>')
    lines.append('</urlset>')
    return '\n'.join(lines)

def build_sitemapindex_xml(sitemaps):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    for loc, lastmod in sitemaps:
        lines.append('  <sitemap>')
        lines.append(f'    <loc>{loc}</loc>')
        lines.append(f'    <lastmod>{lastmod}</lastmod>')
        lines.append('  </sitemap>')
    lines.append('</sitemapindex>')
    return '\n'.join(lines)

def write_both(rel_path, content):
    for base in [FRONTEND_DIR, PUBLIC_DIR]:
        os.makedirs(base, exist_ok=True)
        dest = os.path.join(base, rel_path)
        with open(dest, 'w', encoding='utf-8') as f:
            f.write(content)

def generate_sitemap():
    today = datetime.now().strftime('%Y-%m-%d')
    now = datetime.now()
    two_weeks_ago = now - timedelta(days=14)
    two_months_ago = now - timedelta(days=60)

    # 1. Audit and collect Static/Category Pages
    pages_entries = []
    for path, prio, freq in STATIC_PAGES:
        loc = f"{BASE_URL}{path}" if path != '/' else f"{BASE_URL}/"
        if path == '/':
            fpath = os.path.join(FRONTEND_DIR, "index.html")
        else:
            clean_sub = path.lstrip('/')
            fpath = os.path.join(FRONTEND_DIR, f"{clean_sub}.html")

        if os.path.exists(fpath):
            mtime = datetime.fromtimestamp(os.path.getmtime(fpath)).strftime('%Y-%m-%d')
        else:
            mtime = today

        pages_entries.append((loc, mtime, freq, prio))

    # 2. Audit and collect Valid Published Job Posts (QUALITY FILTER: Active 2025-2027 recruitments only)
    post_files = glob.glob(os.path.join(POSTS_DIR, "*.html"))
    valid_posts = []
    redirect_stubs_count = 0
    noindex_count = 0
    stale_excluded_count = 0

    short_year_regex = re.compile(r'(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(2[0-9])\b', re.I)

    for pf in post_files:
        fname = os.path.basename(pf)
        try:
            with open(pf, 'r', encoding='utf-8', errors='ignore') as f:
                head = f.read(1500)
        except Exception:
            continue

        # Check for client-side redirect stubs
        if 'http-equiv="refresh"' in head or "http-equiv='refresh'" in head or 'http-equiv=refresh' in head:
            redirect_stubs_count += 1
            continue

        # Check for noindex
        if 'name="robots"' in head and 'noindex' in head:
            noindex_count += 1
            continue

        slug = os.path.splitext(fname)[0]

        # Extract title to detect post recruitment year
        m_title = re.search(r'<title[^>]*>(.*?)</title>', head, re.DOTALL)
        title_text = m_title.group(1).strip() if m_title else ''
        main_title = title_text.split('—')[0].split('- RozgarOne')[0].split('|')[0]

        # Extract all 4-digit years and short month-year patterns
        years_found = [int(y) for y in re.findall(r'\b(201\d|202\d)\b', main_title + ' ' + slug)]
        for m in short_year_regex.finditer(slug + ' ' + main_title):
            years_found.append(2000 + int(m.group(1)))

        max_year = max(years_found) if years_found else None

        # QUALITY FILTER: Only index active/current 2025-2027 recruitments.
        # Older 2015-2024 expired notices stay on website for direct URLs, but are excluded from sitemaps to prevent crawl budget exhaustion.
        if max_year is None or max_year < 2025:
            stale_excluded_count += 1
            continue

        loc = f"{BASE_URL}/posts/{slug}"
        mtime_str = today if max_year >= 2026 else "2025-12-01"
        prio = 0.8 if max_year >= 2026 else 0.7
        freq = 'daily' if max_year >= 2026 else 'weekly'

        valid_posts.append({
            'loc': loc,
            'slug': slug,
            'lastmod': mtime_str,
            'freq': freq,
            'prio': prio,
            'year': max_year
        })

    # Sort valid posts by year descending (newest recruitments first)
    valid_posts.sort(key=lambda x: (x['year'], x['slug']), reverse=True)

    # Clean up any lingering old sitemap-posts-*.xml files before generating fresh chunks
    for base in [FRONTEND_DIR, PUBLIC_DIR]:
        for old_sp in glob.glob(os.path.join(base, "sitemap-posts-*.xml")):
            try:
                os.remove(old_sp)
            except Exception:
                pass

    # 3. Partition Posts into Chunks of CHUNK_SIZE
    post_chunks = []
    for i in range(0, len(valid_posts), CHUNK_SIZE):
        post_chunks.append(valid_posts[i:i + CHUNK_SIZE])

    # 4. Generate Sub-Sitemaps
    sub_sitemaps = []

    # A. sitemap-pages.xml
    pages_xml = build_urlset_xml(pages_entries)
    write_both("sitemap-pages.xml", pages_xml)
    sub_sitemaps.append((f"{BASE_URL}/sitemap-pages.xml", today))

    # B. sitemap-posts-1.xml, sitemap-posts-2.xml, ...
    for idx, chunk in enumerate(post_chunks, start=1):
        filename = f"sitemap-posts-{idx}.xml"
        chunk_entries = [(p['loc'], p['lastmod'], p['freq'], p['prio']) for p in chunk]
        chunk_xml = build_urlset_xml(chunk_entries)
        write_both(filename, chunk_xml)
        latest_mod = chunk[0]['lastmod'] if chunk else today
        sub_sitemaps.append((f"{BASE_URL}/{filename}", latest_mod))

    # 4.5. Generate Dedicated Private Jobs Sitemap & RSS
    try:
        import sys
        scripts_path = os.path.join(BASE_DIR, "scripts")
        if scripts_path not in sys.path:
            sys.path.append(scripts_path)
        from generate_private_jobs_xml import generate_all_private_xml
        generate_all_private_xml()
        sub_sitemaps.append((f"{BASE_URL}/sitemap-private-jobs.xml", today))
    except Exception as e:
        print(f"[-] Error generating private jobs sitemap: {e}")

    # 4.6. Generate Dedicated Career Hub & Blog Sitemap
    blog_files = glob.glob(os.path.join(FRONTEND_DIR, "blog", "*.html"))
    blog_entries = [(f"{BASE_URL}/blog", today, "daily", 0.9)]
    for bf in blog_files:
        slug = os.path.splitext(os.path.basename(bf))[0]
        mtime = datetime.fromtimestamp(os.path.getmtime(bf)).strftime('%Y-%m-%d')
        blog_entries.append((f"{BASE_URL}/blog/{slug}", mtime, "weekly", 0.85))

    blog_xml = build_urlset_xml(blog_entries)
    write_both("sitemap-blog.xml", blog_xml)
    sub_sitemaps.append((f"{BASE_URL}/sitemap-blog.xml", today))

    # 5. Generate Master Sitemap Index (sitemap.xml)
    sitemap_index_xml = build_sitemapindex_xml(sub_sitemaps)
    write_both("sitemap.xml", sitemap_index_xml)

    # 6. Generate and Update robots.txt
    robots_text = (
        "User-agent: *\n"
        "Allow: /\n"
        "Allow: /private-jobs\n"
        "Allow: /private-posts/\n"
        "Allow: /companies/\n"
        "Allow: /company/\n"
        "Disallow: /admin.html\n"
        "Disallow: /admin\n"
        "Disallow: /ad_promo.html\n"
        "Disallow: /ad_promo\n"
        "Disallow: /mobile-preview.html\n"
        "Disallow: /mobile-preview\n"
        "Disallow: /404.html\n"
        "Disallow: /404\n\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
        f"Sitemap: {BASE_URL}/sitemap-blog.xml\n"
        f"Sitemap: {BASE_URL}/sitemap-private-jobs.xml\n"
    )
    write_both("robots.txt", robots_text)

    # Verification checks
    bpsc_in_posts = any(p['slug'] == 'bpsc-school-teacher-tre-4-0-2026' for p in valid_posts)
    total_urls = len(pages_entries) + len(valid_posts)

    print("==================================================")
    print(" RozgarOne Automated Dynamic Sitemap Generation ")
    print("==================================================")
    print(f"[*] Eligible Static/Category Pages: {len(pages_entries)}")
    print(f"[*] Total Post Files Scanned: {len(post_files)}")
    print(f"[-] Redirect Stubs Excluded: {redirect_stubs_count}")
    print(f"[-] Noindex Pages Excluded: {noindex_count}")
    print(f"[-] Expired/Stale Posts Excluded (Pre-2025): {stale_excluded_count}")
    print(f"[OK] Valid Published Posts Included: {len(valid_posts)}")
    print(f"[OK] Total URLs Indexed: {total_urls}")
    print(f"[OK] Sub-Sitemaps Created: {len(sub_sitemaps)} (1 pages + {len(post_chunks)} posts chunks)")
    print(f"[OK] BPSC TRE 4.0 in Sitemap: {bpsc_in_posts}")
    print(f"[OK] Written to frontend/ and public/:")
    print(f"     - sitemap.xml (Index)")
    print(f"     - sitemap-pages.xml")
    for idx in range(1, len(post_chunks) + 1):
        print(f"     - sitemap-posts-{idx}.xml")
    print(f"     - robots.txt")
    print("==================================================")

    # Generate fresh RSS feeds for Google Publisher Center and Discover
    try:
        import generate_rss
        generate_rss.generate_rss()
    except Exception as e:
        print(f"[-] Error generating RSS: {e}")

    return {
        'total_pages': len(pages_entries),
        'total_posts': len(valid_posts),
        'total_urls': total_urls,
        'sub_sitemaps_count': len(sub_sitemaps),
        'bpsc_found': bpsc_in_posts
    }

if __name__ == '__main__':
    generate_sitemap()
