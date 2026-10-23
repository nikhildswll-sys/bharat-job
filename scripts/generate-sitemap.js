/**
 * RozgarOne Sitemap & Robots.txt Generator
 * Generates XML sitemap compliant with http://www.sitemaps.org/schemas/sitemap/0.9
 * Outputs to both public/ and frontend/ directories for Firebase Hosting and build pipelines.
 */

const fs = require('fs');
const path = require('path');

const BASE_URL = 'https://rozgarone.web.app';
const TODAY = new Date().toISOString().split('T')[0];

const CORE_ROUTES = [
    { loc: `${BASE_URL}/`, priority: '1.0', changefreq: 'daily' },
    { loc: `${BASE_URL}/prep`, priority: '0.9', changefreq: 'daily' },
    { loc: `${BASE_URL}/news`, priority: '0.9', changefreq: 'daily' },
    { loc: `${BASE_URL}/tools`, priority: '0.9', changefreq: 'weekly' },
    { loc: `${BASE_URL}/market`, priority: '0.8', changefreq: 'daily' },
    { loc: `${BASE_URL}/state-jobs`, priority: '0.8', changefreq: 'daily' },
    { loc: `${BASE_URL}/trending`, priority: '0.8', changefreq: 'daily' },
    { loc: `${BASE_URL}/closing-soon`, priority: '0.8', changefreq: 'daily' },
    { loc: `${BASE_URL}/gold-silver`, priority: '0.7', changefreq: 'daily' },
    { loc: `${BASE_URL}/fuel`, priority: '0.7', changefreq: 'daily' },
    { loc: `${BASE_URL}/weather`, priority: '0.7', changefreq: 'daily' },
    { loc: `${BASE_URL}/blog`, priority: '0.7', changefreq: 'daily' },
    { loc: `${BASE_URL}/advertise`, priority: '0.6', changefreq: 'monthly' },
    { loc: `${BASE_URL}/faq`, priority: '0.5', changefreq: 'monthly' },
    { loc: `${BASE_URL}/privacy`, priority: '0.4', changefreq: 'monthly' },
    { loc: `${BASE_URL}/terms`, priority: '0.4', changefreq: 'monthly' },
    { loc: `${BASE_URL}/disclaimer`, priority: '0.4', changefreq: 'monthly' },
    { loc: `${BASE_URL}/contact`, priority: '0.4', changefreq: 'monthly' }
];

function generateSitemap() {
    const urls = [...CORE_ROUTES];
    const postsDir = path.resolve(__dirname, '..', 'frontend', 'posts');

    if (fs.existsSync(postsDir)) {
        const files = fs.readdirSync(postsDir);
        let postCount = 0;

        for (const file of files) {
            if (!file.endsWith('.html')) continue;
            // Clean slug without .html (Firebase Hosting cleanUrls)
            const slug = file.replace(/\.html$/, '');
            urls.push({
                loc: `${BASE_URL}/posts/${slug}`,
                priority: '0.7',
                changefreq: 'weekly'
            });
            postCount++;
        }
        console.log(`Discovered ${postCount} active post pages in frontend/posts/`);
    }

    const xmlLines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ];

    for (const u of urls) {
        xmlLines.push('  <url>');
        xmlLines.push(`    <loc>${u.loc}</loc>`);
        xmlLines.push(`    <lastmod>${TODAY}</lastmod>`);
        xmlLines.push(`    <changefreq>${u.changefreq}</changefreq>`);
        xmlLines.push(`    <priority>${u.priority}</priority>`);
        xmlLines.push('  </url>');
    }
    xmlLines.push('</urlset>');

    const sitemapContent = xmlLines.join('\n');
    const robotsContent = `User-agent: *
Allow: /

Sitemap: https://rozgarone.web.app/sitemap.xml
`;

    // Ensure target directories exist
    const projectRoot = path.resolve(__dirname, '..');
    const publicDir = path.join(projectRoot, 'public');
    const frontendDir = path.join(projectRoot, 'frontend');

    if (!fs.existsSync(publicDir)) {
        fs.mkdirSync(publicDir, { recursive: true });
    }

    // Write to public/
    fs.writeFileSync(path.join(publicDir, 'sitemap.xml'), sitemapContent, 'utf-8');
    fs.writeFileSync(path.join(publicDir, 'robots.txt'), robotsContent, 'utf-8');
    console.log(`Generated public/sitemap.xml and public/robots.txt successfully.`);

    // Write to frontend/ (Firebase hosting root)
    fs.writeFileSync(path.join(frontendDir, 'sitemap.xml'), sitemapContent, 'utf-8');
    fs.writeFileSync(path.join(frontendDir, 'robots.txt'), robotsContent, 'utf-8');
    console.log(`Generated frontend/sitemap.xml and frontend/robots.txt successfully.`);
    console.log(`Total URLs in sitemap: ${urls.length}`);
}

generateSitemap();
