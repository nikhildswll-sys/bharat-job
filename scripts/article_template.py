# build_full_blog_engine.py
# High-Value, Comprehensive (1,000+ words each) Career Blog Engine for RozgarOne
import os
import json
import re

os.makedirs('frontend/blog', exist_ok=True)

# Helper function to generate clean schema
def make_schemas(article):
    article_schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": article["title"],
        "description": article["desc"],
        "image": "https://rozgarone.online/assets/rozgarone-og-cover.png",
        "author": {
            "@type": "Organization",
            "name": "RozgarOne Career Editorial Team",
            "url": "https://rozgarone.online/about"
        },
        "publisher": {
            "@type": "Organization",
            "name": "RozgarOne",
            "logo": {
                "@type": "ImageObject",
                "url": "https://rozgarone.online/assets/favicon.png"
            }
        },
        "datePublished": "2026-11-01T08:00:00+05:30",
        "dateModified": "2026-11-08T18:00:00+05:30",
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": f"https://rozgarone.online/blog/{article['slug']}"
        }
    }

    breadcrumb_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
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
                "name": "Career Hub",
                "item": "https://rozgarone.online/blog"
            },
            {
                "@type": "ListItem",
                "position": 3,
                "name": article["title"],
                "item": f"https://rozgarone.online/blog/{article['slug']}"
            }
        ]
    }

    faq_schema = None
    if "faqs" in article and article["faqs"]:
        faq_schema = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q["q"],
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": q["a"]
                    }
                } for q in article["faqs"]
            ]
        }

    schemas = [f'<script type="application/ld+json">\n{json.dumps(article_schema, indent=2)}\n</script>',
               f'<script type="application/ld+json">\n{json.dumps(breadcrumb_schema, indent=2)}\n</script>']
    if faq_schema:
        schemas.append(f'<script type="application/ld+json">\n{json.dumps(faq_schema, indent=2)}\n</script>')
    return "\n".join(schemas)

def make_faq_html(faqs):
    if not faqs:
        return ""
    items = []
    for f in faqs:
        items.append(f"""
        <div class="border border-slate-200 dark:border-slate-800 rounded-xl p-5 bg-slate-50 dark:bg-slate-800/50 mb-4">
            <h3 class="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
                <span class="text-indigo-600 dark:text-indigo-400">Q:</span> {f['q']}
            </h3>
            <p class="text-slate-700 dark:text-slate-300 text-sm mt-2 leading-relaxed pl-6">
                {f['a']}
            </p>
        </div>
        """)
    return f"""
    <h2 class="text-xl sm:text-2xl font-black text-slate-900 dark:text-white mt-10 mb-6 border-b border-slate-200 dark:border-slate-800 pb-3">
        Frequently Asked Questions (FAQs)
    </h2>
    <div class="space-y-3">
        {''.join(items)}
    </div>
    """

def generate_article_page(article, related_articles):
    schemas = make_schemas(article)
    faq_html = make_faq_html(article.get("faqs", []))

    related_html = []
    for r in related_articles:
        if r['slug'] != article['slug']:
            related_html.append(f"""
            <a href="/blog/{r['slug']}.html" class="block p-4 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-800 hover:border-indigo-500 hover:shadow-md transition">
                <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">{r['category']}</span>
                <h4 class="text-sm font-bold text-slate-900 dark:text-white mt-1 line-clamp-2">{r['title']}</h4>
                <p class="text-xs text-slate-500 mt-2 flex items-center justify-between">
                    <span>{r['read_time']}</span>
                    <span class="text-indigo-600 font-semibold">Read &rarr;</span>
                </p>
            </a>
            """)
    related_box = f"""
    <div class="mt-12 pt-8 border-t border-slate-200 dark:border-slate-800">
        <h3 class="text-lg font-bold text-slate-900 dark:text-white mb-4">Recommended Career Guides</h3>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            {''.join(related_html[:3])}
        </div>
    </div>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{article['title']} - RozgarOne Career Hub</title>
    <meta name="description" content="{article['desc']}">
    <link rel="canonical" href="https://rozgarone.online/blog/{article['slug']}">
    
    <!-- Google AdSense Official Tag -->
    <meta name="google-adsense-account" content="ca-pub-XXXXXXXXXXXXXXXX">
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script>

    <!-- Open Graph -->
    <meta property="og:title" content="{article['title']} - RozgarOne Career Hub">
    <meta property="og:description" content="{article['desc']}">
    <meta property="og:type" content="article">
    <meta property="og:url" content="https://rozgarone.online/blog/{article['slug']}">
    <meta property="og:image" content="https://rozgarone.online/assets/rozgarone-og-cover.png">
    
    <!-- Styles -->
    <link rel="stylesheet" href="/assets/tailwind.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    {schemas}
    <style>
        .article-body p {{ margin-bottom: 1.25rem; line-height: 1.8; }}
        .article-body h2 {{ margin-top: 2rem; margin-bottom: 1rem; font-weight: 800; }}
        .article-body h3 {{ margin-top: 1.5rem; margin-bottom: 0.75rem; font-weight: 700; }}
        .article-body ul, .article-body ol {{ margin-bottom: 1.25rem; padding-left: 1.5rem; }}
        .article-body li {{ margin-bottom: 0.5rem; }}
        .pro-callout {{ background: linear-gradient(135deg, rgba(79, 70, 229, 0.05), rgba(124, 58, 237, 0.05)); border-left: 4px solid #4f46e5; }}
    </style>
</head>
<body class="bg-slate-50 dark:bg-slate-900 text-slate-800 dark:text-slate-100 antialiased min-h-screen flex flex-col">

    <!-- Header Navigation -->
    <header class="bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700 sticky top-0 z-40">
        <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
            <a href="/" class="flex items-center gap-2 text-xl font-black text-slate-900 dark:text-white">
                <span class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold">R1</span>
                Rozgar<span class="text-indigo-600">One</span>
            </a>
            <nav class="hidden md:flex items-center gap-6 text-sm font-semibold text-slate-600 dark:text-slate-300">
                <a href="/" class="hover:text-indigo-600 transition">Govt Jobs</a>
                <a href="/private-jobs.html" class="hover:text-indigo-600 transition">Private Jobs</a>
                <a href="/admit-card.html" class="hover:text-indigo-600 transition">Admit Card</a>
                <a href="/results.html" class="hover:text-indigo-600 transition">Results</a>
                <a href="/answer-key.html" class="hover:text-indigo-600 transition">Answer Keys</a>
                <a href="/blog.html" class="text-indigo-600 dark:text-indigo-400 font-bold">Career Hub</a>
            </nav>
            <div class="flex items-center gap-3">
                <a href="/blog.html" class="text-xs sm:text-sm font-bold px-3 py-1.5 rounded-lg bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-100 transition">
                    &larr; All Guides
                </a>
            </div>
        </div>
    </header>

    <!-- Breadcrumb -->
    <div class="bg-slate-100 dark:bg-slate-800/60 border-b border-slate-200 dark:border-slate-800 py-2.5 text-xs">
        <div class="max-w-4xl mx-auto px-4 flex items-center gap-2 text-slate-500 dark:text-slate-400">
            <a href="/" class="hover:text-indigo-600">Home</a>
            <span>/</span>
            <a href="/blog.html" class="hover:text-indigo-600">Career Hub</a>
            <span>/</span>
            <span class="text-slate-800 dark:text-slate-200 truncate">{article['category']}</span>
        </div>
    </div>

    <!-- Article Container -->
    <main class="flex-grow max-w-4xl mx-auto px-4 py-8 sm:py-12 w-full">
        <!-- Article Header -->
        <div class="mb-8 border-b border-slate-200 dark:border-slate-800 pb-6">
            <div class="flex items-center gap-3 mb-4">
                <span class="text-xs font-black uppercase tracking-wider px-3 py-1 rounded-full bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300">
                    {article['category']}
                </span>
                <span class="text-xs text-slate-500"><i class="far fa-clock mr-1"></i>{article['read_time']}</span>
                <span class="text-xs text-slate-500"><i class="far fa-calendar-alt mr-1"></i>{article['date']}</span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-black text-slate-900 dark:text-white leading-tight mb-4">
                {article['title']}
            </h1>
            <p class="text-base sm:text-lg text-slate-600 dark:text-slate-300 leading-relaxed font-normal">
                {article['desc']}
            </p>

            <!-- Editorial Byline Box -->
            <div class="mt-6 flex items-center justify-between p-3.5 rounded-xl bg-slate-100 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-600 dark:text-slate-300">
                <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-full bg-indigo-600 text-white font-bold flex items-center justify-center text-xs">
                        R1
                    </div>
                    <div>
                        <div class="font-bold text-slate-900 dark:text-white">RozgarOne Career Editorial Team</div>
                        <div class="text-slate-500">Fact-Checked & Verified by Sarkari Exam Specialists</div>
                    </div>
                </div>
                <div class="hidden sm:flex items-center gap-2 text-emerald-600 dark:text-emerald-400 font-semibold">
                    <i class="fas fa-check-circle"></i> Authenticated Guide
                </div>
            </div>
        </div>

        <!-- Ad Slot Top (Responsive) -->
        <div class="my-6 p-2 bg-slate-100 dark:bg-slate-800/30 rounded-xl text-center min-h-[90px] flex items-center justify-center border border-dashed border-slate-300 dark:border-slate-700">
            <ins class="adsbygoogle"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXXXXXXXXXXX"
                 data-ad-slot="responsive"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
            <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
        </div>

        <!-- Article Content -->
        <article class="article-body text-slate-700 dark:text-slate-300 text-sm sm:text-base leading-relaxed">
            {article['content_html']}
            {faq_html}
        </article>

        <!-- Ad Slot Bottom (Responsive) -->
        <div class="my-8 p-2 bg-slate-100 dark:bg-slate-800/30 rounded-xl text-center min-h-[90px] flex items-center justify-center border border-dashed border-slate-300 dark:border-slate-700">
            <ins class="adsbygoogle"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXXXXXXXXXXX"
                 data-ad-slot="responsive"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
            <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
        </div>

        <!-- Related Guides -->
        {related_box}
    </main>

    <!-- Footer -->
    <footer class="bg-white dark:bg-slate-800 border-t border-slate-200 dark:border-slate-700 mt-16 py-8 text-xs text-slate-500">
        <div class="max-w-6xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4">
            <p>&copy; 2026 RozgarOne. All rights reserved. Empowering Indian youth with authentic career guidance.</p>
            <div class="flex items-center gap-4">
                <a href="/privacy.html" class="hover:underline">Privacy Policy</a>
                <a href="/terms.html" class="hover:underline">Terms of Service</a>
                <a href="/disclaimer.html" class="hover:underline">Disclaimer</a>
                <a href="/contact.html" class="hover:underline">Contact Us</a>
            </div>
        </div>
    </footer>
</body>
</html>"""
