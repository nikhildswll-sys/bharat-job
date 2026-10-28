"""
RozgarOne Automated Google Web Stories Engine
Generates 100% Valid Google AMP Web Stories for Sarkari Jobs & Results.
Features:
- Valid AMP Boilerplate & amp-story 1.0 specifications
- Real Application Fee extraction directly from post data (no hardcoding, no false zeros)
- Clean, entity-safe titles (fixes any code/attribute leakage in mobile header)
- Discover & Search Console optimized metadata & canonical tags
- Auto-generates frontend/stories/{slug}.html
- Injects Web Stories Carousel Tray into frontend/index.html
- Generates frontend/stories_data.js & stories-sitemap.xml
"""

import os
import json
import re
import html
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
STORIES_DIR = os.path.join(FRONTEND_DIR, "stories")

os.makedirs(STORIES_DIR, exist_ok=True)

DEFAULT_POSTER = "https://rozgarone.online/assets/hero-banner-new.jpg"
PUBLISHER_LOGO = "https://rozgarone.online/assets/icon-192x192.png"

def escape_xml(s):
    return html.escape(str(s or ''))

def clean_txt(s):
    if not s: return ""
    s = re.sub(r'<[^>]+>', '', str(s))
    s = re.sub(r'Download Mobile Apps.*', '', s, flags=re.IGNORECASE)
    s = re.sub(r'Sarkari\s*Result', 'RozgarOne', s, flags=re.IGNORECASE)
    return s.strip()

def clean_attr(s):
    """Clean string strictly for HTML attributes (eliminates any code leaking in mobile header)"""
    if not s: return ""
    s = clean_txt(s)
    s = re.sub(r'["\']', '', s)
    s = re.sub(r'[<>&]', '', s)
    return s.strip()[:70]

def get_org_logo_url(org_name, title):
    comb = (org_name + " " + title).lower()
    if any(k in comb for k in ["railway", "rrb", "rrc"]):
        return "https://rozgarone.online/assets/logo-railway.png"
    if any(k in comb for k in ["ssc", "staff selection"]):
        return "https://rozgarone.online/assets/logo-ssc.png"
    if any(k in comb for k in ["upsc", "union public"]):
        return "https://rozgarone.online/assets/logo-upsc.png"
    if any(k in comb for k in ["ibps", "bank", "sbi"]):
        return "https://rozgarone.online/assets/logo-ibps.png"
    if any(k in comb for k in ["police", "constable", "si"]):
        return "https://rozgarone.online/assets/logo-police.png"
    return "https://rozgarone.online/assets/icon-192x192.png"

def extract_real_fees(fee_dict):
    """Extract 100% authentic application fee details from the post data"""
    if not isinstance(fee_dict, dict) or not fee_dict:
        return [("Application Fee", "Check Notification Details")]

    fees = []
    payment_mode = ""

    for k, v in fee_dict.items():
        k_str = clean_txt(k)
        v_str = clean_txt(v)
        if not v_str or not k_str:
            continue
        k_lower = k_str.lower()
        if "payment mode" in k_lower or "pay through" in k_lower:
            payment_mode = v_str
            continue
        if any(bad in k_lower for bad in ["note", "instruction"]):
            continue
        fees.append((k_str, v_str))

    if not fees:
        return [("Application Fee", "Check Notification Details")]
    return fees[:4]

def render_amp_story(post):
    slug = post.get("slug") or post.get("id")
    raw_title = clean_txt(post.get("title", ""))
    safe_story_title = clean_attr(raw_title)
    short_title = clean_txt(post.get("short_title", "")) or raw_title
    org = clean_txt(post.get("organization", "")) or "Government of India"
    vacancies = clean_txt(post.get("total_vacancies", "")) or "Multiple Vacancies"
    
    # Dates
    imp_dates = post.get("important_dates") or {}
    start_date = imp_dates.get("Apply Online Start Date") or imp_dates.get("Application Start Date") or "Check Notification"
    last_date = imp_dates.get("Apply Online Last Date") or imp_dates.get("Last Date for Apply Online") or imp_dates.get("Last Date") or "Closing Soon"
    fee_date = imp_dates.get("Last Date For Fee Payment") or imp_dates.get("Last Date Fee Payment") or last_date

    # Age Details
    age_dict = post.get("age_limit") or {}
    min_age = age_dict.get("Minimum Age") or "18 Years"
    max_age = age_dict.get("Maximum Age") or "35 Years"
    age_rule = clean_txt(age_dict.get("Age Rule") or "Age Relaxation as per rules.")

    # REAL Application Fees extraction
    fee_dict = post.get("application_fee") or {}
    real_fees = extract_real_fees(fee_dict)

    # Qualification & breakdown
    vac_details = post.get("vacancy_details") or []
    elig_text = "Check official notification for complete educational qualification and eligibility criteria."
    for v in vac_details:
        if v.get("eligibility"):
            elig_text = clean_txt(v["eligibility"])
            break
    
    canonical_url = f"https://rozgarone.online/posts/{slug}.html"
    logo_url = get_org_logo_url(org, raw_title)

    # Pick background images
    bg_1 = "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=720&q=80"
    bg_2 = "https://images.unsplash.com/photo-1506784983877-45594efa4cbe?auto=format&fit=crop&w=720&q=80"
    bg_3 = "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=720&q=80"
    bg_4 = "https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=720&q=80"
    bg_5 = "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=720&q=80"

    # Generate Fee Cards HTML
    fee_cards_html = []
    for cat_name, amt in real_fees:
        fee_cards_html.append(f"""
          <div class="date-card">
            <div>
              <div class="lbl">{escape_xml(cat_name)}</div>
              <div class="val" style="color: #facc15;">{escape_xml(amt)}</div>
            </div>
          </div>""")
    fee_cards_str = "\n".join(fee_cards_html)

    html_content = f"""<!doctype html>
<html ⚡ lang="hi">
<head>
  <meta charset="utf-8">
  <title>{escape_xml(safe_story_title)} | Web Story</title>
  <link rel="canonical" href="{canonical_url}">
  <meta name="viewport" content="width=device-width,minimum-scale=1,initial-scale=1">
  
  <script async src="https://cdn.ampproject.org/v0.js"></script>
  <script async custom-element="amp-story" src="https://cdn.ampproject.org/v0/amp-story-1.0.js"></script>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800;900&family=Noto+Sans+Devanagari:wght@600;700;800;900&display=swap" rel="stylesheet">

  <style amp-boilerplate>body{{-webkit-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:-amp-start 8s steps(1,end) 0s 1 normal both;animation:-amp-start 8s steps(1,end) 0s 1 normal both}}@-webkit-keyframes -amp-start{{from{{visibility:hidden}}to{{visibility:visible}}}}@-moz-keyframes -amp-start{{from{{visibility:hidden}}to{{visibility:visible}}}}@-ms-keyframes -amp-start{{from{{visibility:hidden}}to{{visibility:visible}}}}@-o-keyframes -amp-start{{from{{visibility:hidden}}to{{visibility:visible}}}}@keyframes -amp-start{{from{{visibility:hidden}}to{{visibility:visible}}}}</style><noscript><style amp-boilerplate>body{{-webkit-animation:none;-moz-animation:none;-ms-animation:none;animation:none}}</style></noscript>

  <style amp-custom>
    amp-story {{
      font-family: 'Poppins', 'Noto Sans Devanagari', sans-serif;
      color: #ffffff;
    }}
    .layer-content {{
      padding: 48px 20px 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      height: 100%;
      box-sizing: border-box;
      background: linear-gradient(180deg, rgba(10,15,30,0.4) 0%, rgba(10,15,30,0.85) 50%, rgba(6,10,22,0.98) 100%);
    }}
    .alert-pill {{
      display: inline-block;
      background: #dc2626;
      color: #fff;
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      padding: 4px 10px;
      border-radius: 6px;
      letter-spacing: 0.5px;
      align-self: flex-start;
    }}
    .org-header {{
      display: flex;
      align-items: center;
      gap: 8px;
      margin-top: 8px;
    }}
    .org-name {{
      font-size: 12px;
      font-weight: 700;
      color: #93c5fd;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}
    .main-title {{
      font-size: 26px;
      line-height: 1.2;
      font-weight: 900;
      color: #ffffff;
      margin: 8px 0;
      text-shadow: 0 2px 8px rgba(0,0,0,0.8);
    }}
    .main-title span.hl {{
      color: #facc15;
    }}
    .gold-box {{
      background: linear-gradient(135deg, rgba(234,179,8,0.2) 0%, rgba(202,138,4,0.1) 100%);
      border: 2px solid #eab308;
      border-radius: 16px;
      padding: 14px;
      text-align: center;
      margin: 10px 0;
    }}
    .gold-count {{
      font-size: 44px;
      font-weight: 900;
      line-height: 1;
      color: #fef08a;
    }}
    .gold-label {{
      font-size: 13px;
      font-weight: 800;
      color: #ffffff;
      text-transform: uppercase;
      margin-top: 2px;
    }}
    .date-card {{
      background: rgba(15,23,42,0.8);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .date-card.danger {{
      background: rgba(220,38,38,0.25);
      border: 1.5px solid #ef4444;
    }}
    .date-card .lbl {{
      font-size: 11px;
      color: #94a3b8;
      font-weight: 700;
      text-transform: uppercase;
    }}
    .date-card .val {{
      font-size: 15px;
      color: #ffffff;
      font-weight: 800;
      margin-top: 2px;
    }}
    .date-card.danger .val {{
      color: #fef08a;
    }}
    .stat-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-bottom: 10px;
    }}
    .stat-card {{
      background: rgba(15,23,42,0.8);
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 12px;
      padding: 12px;
      text-align: center;
    }}
    .stat-num {{
      font-size: 22px;
      font-weight: 900;
      color: #facc15;
    }}
    .stat-sub {{
      font-size: 10px;
      color: #94a3b8;
      font-weight: 600;
    }}
    .info-card {{
      background: rgba(15,23,42,0.8);
      border: 1px solid rgba(59,130,246,0.4);
      border-radius: 14px;
      padding: 14px;
      margin-bottom: 10px;
    }}
    .info-title {{
      font-size: 16px;
      font-weight: 800;
      color: #60a5fa;
      margin-bottom: 6px;
    }}
    .info-text {{
      font-size: 13px;
      line-height: 1.45;
      color: #e2e8f0;
    }}
    .cta-btn {{
      display: block;
      background: linear-gradient(135deg, #facc15 0%, #f59e0b 100%);
      color: #0f172a;
      text-decoration: none;
      font-weight: 900;
      font-size: 16px;
      padding: 15px 20px;
      border-radius: 999px;
      text-align: center;
      box-shadow: 0 8px 25px rgba(250,204,21,0.5);
      border: 2px solid #ffffff;
      text-transform: uppercase;
      margin-top: 14px;
    }}
    .cta-sec {{
      display: block;
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.25);
      color: #ffffff;
      text-decoration: none;
      font-weight: 700;
      font-size: 12px;
      padding: 10px 16px;
      border-radius: 999px;
      text-align: center;
      margin-top: 8px;
    }}
    .tap-hint {{
      font-size: 11px;
      color: rgba(255,255,255,0.6);
      text-align: center;
      font-weight: 700;
    }}
  </style>
</head>
<body>

  <amp-story standalone
    title="{escape_xml(safe_story_title)}"
    publisher="RozgarOne"
    publisher-logo-src="{PUBLISHER_LOGO}"
    poster-portrait-src="{DEFAULT_POSTER}">

    <!-- PAGE 1: COVER -->
    <amp-story-page id="page-cover">
      <amp-story-grid-layer template="fill">
        <amp-img src="{bg_1}" width="720" height="1280" layout="responsive" alt="{escape_xml(safe_story_title)}"></amp-img>
      </amp-story-grid-layer>
      <amp-story-grid-layer template="vertical" class="layer-content">
        <div>
          <span class="alert-pill">🔴 New Sarkari Recruitment</span>
          <div class="org-header">
            <span class="org-name">{escape_xml(org)}</span>
          </div>
        </div>

        <div>
          <h1 class="main-title">{escape_xml(short_title)} <br><span class="hl">Online Form 2026</span></h1>
          <div class="gold-box">
            <div class="gold-count">{escape_xml(vacancies)}</div>
            <div class="gold-label">Total Open Posts</div>
          </div>
        </div>

        <div class="tap-hint">👉 Tap right to view Last Date &amp; Fees</div>
      </amp-story-grid-layer>
    </amp-story-page>

    <!-- PAGE 2: IMPORTANT DATES -->
    <amp-story-page id="page-dates">
      <amp-story-grid-layer template="fill">
        <amp-img src="{bg_2}" width="720" height="1280" layout="responsive" alt="Important Dates"></amp-img>
      </amp-story-grid-layer>
      <amp-story-grid-layer template="vertical" class="layer-content">
        <div>
          <span class="alert-pill" style="background: #eab308; color: #000;">📅 Schedule</span>
          <h2 class="main-title" style="font-size: 22px;">Important Dates &amp; <span class="hl">Deadlines</span></h2>
        </div>

        <div>
          <div class="date-card">
            <div>
              <div class="lbl">Application Started</div>
              <div class="val">{escape_xml(start_date)}</div>
            </div>
          </div>
          <div class="date-card danger">
            <div>
              <div class="lbl" style="color: #fca5a5;">Last Date to Apply</div>
              <div class="val">{escape_xml(last_date)}</div>
            </div>
            <span style="background: #dc2626; color: #fff; font-size: 10px; font-weight: 800; padding: 2px 6px; border-radius: 4px;">CLOSING</span>
          </div>
          <div class="date-card">
            <div>
              <div class="lbl">Fee Payment Last Date</div>
              <div class="val">{escape_xml(fee_date)}</div>
            </div>
          </div>
        </div>

        <div class="tap-hint">👉 Tap right for Age Limit &amp; Fees</div>
      </amp-story-grid-layer>
    </amp-story-page>

    <!-- PAGE 3: AGE & FEES -->
    <amp-story-page id="page-age-fee">
      <amp-story-grid-layer template="fill">
        <amp-img src="{bg_3}" width="720" height="1280" layout="responsive" alt="Age & Fee"></amp-img>
      </amp-story-grid-layer>
      <amp-story-grid-layer template="vertical" class="layer-content">
        <div>
          <span class="alert-pill" style="background: #10b981;">🎯 Eligibility</span>
          <h2 class="main-title" style="font-size: 22px;">Age Limit &amp; <span class="hl">Application Fee</span></h2>
        </div>

        <div>
          <div class="stat-grid">
            <div class="stat-card">
              <div class="stat-sub">Minimum Age</div>
              <div class="stat-num">{escape_xml(min_age)}</div>
            </div>
            <div class="stat-card">
              <div class="stat-sub">Maximum Age</div>
              <div class="stat-num">{escape_xml(max_age)}</div>
            </div>
          </div>

          <!-- 100% Real Fee Details from Post -->
          {fee_cards_str}
        </div>

        <div class="tap-hint">👉 Tap right for Qualification</div>
      </amp-story-grid-layer>
    </amp-story-page>

    <!-- PAGE 4: QUALIFICATION -->
    <amp-story-page id="page-qualification">
      <amp-story-grid-layer template="fill">
        <amp-img src="{bg_4}" width="720" height="1280" layout="responsive" alt="Qualification"></amp-img>
      </amp-story-grid-layer>
      <amp-story-grid-layer template="vertical" class="layer-content">
        <div>
          <span class="alert-pill" style="background: #3b82f6;">🎓 Qualification</span>
          <h2 class="main-title" style="font-size: 22px;">Who Can <span class="hl">Apply?</span></h2>
        </div>

        <div>
          <div class="info-card">
            <div class="info-title">Educational Eligibility:</div>
            <div class="info-text">{escape_xml(elig_text[:280])}</div>
          </div>
          <div class="date-card">
            <div>
              <div class="lbl">Total Vacancies</div>
              <div class="val" style="color: #38bdf8;">{escape_xml(vacancies)}</div>
            </div>
          </div>
        </div>

        <div class="tap-hint">👉 Tap right to Apply Online</div>
      </amp-story-grid-layer>
    </amp-story-page>

    <!-- PAGE 5: CTA -->
    <amp-story-page id="page-cta">
      <amp-story-grid-layer template="fill">
        <amp-img src="{bg_5}" width="720" height="1280" layout="responsive" alt="Apply Online"></amp-img>
      </amp-story-grid-layer>
      <amp-story-grid-layer template="vertical" class="layer-content" style="text-align: center; justify-content: center;">
        <div>
          <div style="font-size: 40px; margin-bottom: 8px;">🚀</div>
          <h2 class="main-title" style="font-size: 24px;">Apply Online Now! <br><span class="hl">RozgarOne Portal</span></h2>
          <p style="font-size: 13px; color: #cbd5e1; margin-top: 6px;">
            Complete notification, official direct apply link &amp; syllabus are active on RozgarOne.
          </p>
        </div>

        <div>
          <a href="{canonical_url}" class="cta-btn">👉 Click Here to Apply</a>
          <a href="{canonical_url}" class="cta-sec">📄 View Full Notification</a>
        </div>

        <div style="font-size: 10px; color: #64748b; margin-top: 14px;">
          www.rozgarone.online • 100% Genuine Sarkari Portal
        </div>
      </amp-story-grid-layer>

      <amp-story-page-outlink layout="nodisplay">
        <a href="{canonical_url}">Apply Online on RozgarOne</a>
      </amp-story-page-outlink>
    </amp-story-page>

  </amp-story>
</body>
</html>"""
    return html_content

def update_homepage_stories_tray(stories):
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if not os.path.exists(index_path): return
    
    with open(index_path, "r", encoding="utf-8") as f:
        content = f.read()

    cards = []
    for s in stories[:20]:
        display_title = s['short_title'].replace('Recruitment', '').replace('Online Form', '').strip()
        cards.append(f'''<a href="{s['story_url']}" target="_blank" class="flex flex-col items-center gap-1.5 shrink-0 group w-[74px] sm:w-[82px] text-center" title="{escape_xml(s['title'])}">
  <div class="relative p-[2.5px] rounded-full bg-gradient-to-tr from-amber-500 via-rose-500 to-purple-600 group-hover:scale-105 transition-transform shadow-xs">
    <div class="w-12 h-12 sm:w-14 sm:h-14 rounded-full bg-white dark:bg-slate-800 p-1 flex items-center justify-center overflow-hidden">
      <img src="{s['logo']}" alt="{escape_xml(s['org'])}" class="w-full h-full object-contain rounded-full" onerror="this.src='/assets/favicon-48x48.png'">
    </div>
    <span class="absolute -bottom-1 -right-1 bg-rose-600 text-[8px] font-black text-white px-1.5 py-0.2 rounded-full border border-white">STORY</span>
  </div>
  <span class="text-[11px] font-bold text-slate-800 dark:text-slate-200 line-clamp-1 leading-tight group-hover:text-blue-600 transition-colors">
    {escape_xml(display_title)}
  </span>
  <span class="text-[9px] font-extrabold text-emerald-600 dark:text-emerald-400">
    {escape_xml(s['vacancies'])}
  </span>
</a>''')

    tray_html = f'''<!-- WEB STORIES DISCOVER TRAY -->
<div id="webStoriesSection" class="bg-white dark:bg-slate-900 border border-neutral-200/90 dark:border-slate-800 rounded-2xl sm:rounded-3xl p-3 sm:p-4 shadow-sm">
  <div class="flex items-center justify-between mb-2.5 sm:mb-3 px-1 gap-2">
    <div class="flex items-center gap-1.5 sm:gap-2 min-w-0">
      <span class="flex h-2 w-2 relative shrink-0">
        <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-rose-400 opacity-75"></span>
        <span class="relative inline-flex rounded-full h-2 w-2 bg-rose-500"></span>
      </span>
      <h2 class="text-xs sm:text-sm font-black text-slate-900 dark:text-slate-100 uppercase tracking-wider flex items-center gap-1 shrink-0">
        <span>⚡</span> Web Stories
      </h2>
      <span class="hidden sm:inline-flex text-[9px] font-black px-2 py-0.5 rounded-full bg-gradient-to-r from-purple-500 to-pink-500 text-white uppercase tracking-wider shrink-0">
        Google Discover
      </span>
    </div>
    <a href="stories-sitemap.xml" target="_blank" class="text-[11px] sm:text-xs font-bold text-blue-600 hover:text-blue-700 dark:text-blue-400 shrink-0 whitespace-nowrap flex items-center gap-0.5">
      All Stories &rarr;
    </a>
  </div>
  <div class="flex items-center gap-3 sm:gap-4 overflow-x-auto pb-1 no-scrollbar scroll-smooth">
    {chr(10).join(cards)}
  </div>
</div>'''

    if 'id="webStoriesSection"' in content:
        # Replace existing
        pattern = r'<!-- WEB STORIES DISCOVER TRAY -->[\s\S]*?</div>\s*</div>'
        new_content = re.sub(pattern, tray_html, content, count=1)
    else:
        # Insert before 2. TOP 4 METRIC SUMMARY CARDS
        marker = '<!-- 2. TOP 4 METRIC SUMMARY CARDS'
        if marker in content:
            new_content = content.replace(marker, tray_html + '\n\n' + marker)
        else:
            new_content = content

    if new_content != content:
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("[OK] Injected Web Stories Carousel Tray into frontend/index.html")

def generate_all_web_stories(max_stories=100):
    try:
        with open(os.path.join(DATA_DIR, "master_index.json"), "r", encoding="utf-8") as f:
            posts = json.load(f)
    except Exception as e:
        print(f"[-] Could not load master_index: {e}")
        return []

    jobs = [p for p in posts if p.get("slug") and (p.get("category_id") == "latest_jobs" or not p.get("category_id"))]
    if not jobs:
        jobs = [p for p in posts if p.get("slug")]

    print(f"[*] Generating Web Stories for top {min(len(jobs), max_stories)} jobs...")
    
    generated = []
    for p in jobs[:max_stories]:
        slug = p.get("slug") or p.get("id")
        if not slug: continue
        
        story_html = render_amp_story(p)
        out_path = os.path.join(STORIES_DIR, f"{slug}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(story_html)
        
        generated.append({
            "slug": slug,
            "title": clean_txt(p.get("title", "")),
            "short_title": clean_txt(p.get("short_title", "")) or clean_txt(p.get("title", "")),
            "org": clean_txt(p.get("organization", "")),
            "vacancies": clean_txt(p.get("total_vacancies", "")),
            "story_url": f"/stories/{slug}.html",
            "post_url": f"/posts/{slug}.html",
            "logo": get_org_logo_url(p.get("organization", ""), p.get("title", "")),
            "last_date": (p.get("important_dates") or {}).get("Apply Online Last Date") or "Closing Soon"
        })

    # Save stories_data.js for frontend consumption
    data_js_path = os.path.join(FRONTEND_DIR, "stories_data.js")
    with open(data_js_path, "w", encoding="utf-8") as f:
        f.write(f"window.ROZGAR_STORIES = {json.dumps(generated[:30], ensure_ascii=False, indent=2)};\n")
    print(f"[OK] Saved {len(generated)} stories and updated frontend/stories_data.js")

    # Generate stories-sitemap.xml
    today = datetime.now().strftime("%Y-%m-%d")
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for s in generated:
        sitemap_lines.append('  <url>')
        sitemap_lines.append(f'    <loc>https://rozgarone.online/stories/{s["slug"]}.html</loc>')
        sitemap_lines.append(f'    <lastmod>{today}</lastmod>')
        sitemap_lines.append('    <changefreq>daily</changefreq>')
        sitemap_lines.append('    <priority>0.8</priority>')
        sitemap_lines.append('  </url>')
    sitemap_lines.append('</urlset>')

    sitemap_path = os.path.join(FRONTEND_DIR, "stories-sitemap.xml")
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap_lines))
    print(f"[OK] Generated frontend/stories-sitemap.xml")

    # Update homepage carousel tray
    update_homepage_stories_tray(generated)

    return generated

if __name__ == "__main__":
    generate_all_web_stories()
