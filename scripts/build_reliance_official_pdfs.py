import os
import subprocess

docs_dir = r"D:\bharat-job\frontend\assets\docs"
os.makedirs(docs_dir, exist_ok=True)

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

from generate_all_reliance_jobs import all_reliance_jobs

pdf_template = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title} — RozgarOne Verified Handout</title>
<style>
    @page {{
        size: A4 portrait;
        margin: 12mm 15mm 12mm 15mm;
    }}
    body {{
        font-family: Arial, Helvetica, sans-serif;
        color: #1e293b;
        margin: 0;
        padding: 0;
        font-size: 10.5pt;
        line-height: 1.45;
    }}
    .branding-bar {{
        background: #022c22;
        color: #ffffff;
        padding: 8px 14px;
        border-radius: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }}
    .brand-name {{
        font-size: 13pt;
        font-weight: 900;
        letter-spacing: -0.3px;
    }}
    .brand-accent {{
        color: #10b981;
    }}
    .header-table {{
        width: 100%;
        border-bottom: 2px solid #059669;
        padding-bottom: 8px;
        margin-bottom: 12px;
    }}
    .badge {{
        background: #ecfdf5;
        color: #065f46;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 8.5pt;
        font-weight: bold;
        border: 1px solid #a7f3d0;
        display: inline-block;
    }}
    .title {{
        font-size: 14pt;
        font-weight: bold;
        color: #0f172a;
        margin: 6px 0 3px 0;
        line-height: 1.3;
    }}
    .company {{
        font-size: 10.5pt;
        font-weight: bold;
        color: #059669;
    }}
    .grid-table {{
        width: 100%;
        border-collapse: collapse;
        margin: 10px 0;
    }}
    .grid-table th, .grid-table td {{
        border: 1px solid #cbd5e1;
        padding: 6px 10px;
        font-size: 9.5pt;
    }}
    .grid-table th {{
        background: #f8fafc;
        color: #475569;
        text-align: left;
        width: 27%;
    }}
    .grid-table td {{
        background: #ffffff;
        font-weight: 600;
        color: #0f172a;
    }}
    .section-title {{
        font-size: 11pt;
        font-weight: bold;
        color: #0f172a;
        border-left: 4px solid #059669;
        padding-left: 7px;
        margin: 14px 0 6px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    ul, ol {{
        margin: 4px 0 10px 16px;
        padding: 0;
    }}
    li {{
        margin-bottom: 4px;
        font-size: 9.5pt;
    }}
    .disclaimer-box {{
        background: #fef2f2;
        border: 1.5px dashed #ef4444;
        border-radius: 6px;
        padding: 10px 12px;
        font-size: 9pt;
        color: #991b1b;
        margin: 14px 0 8px 0;
        line-height: 1.45;
    }}
    .footer-bar {{
        margin-top: 14px;
        border-top: 1px solid #e2e8f0;
        padding-top: 8px;
        font-size: 8pt;
        color: #64748b;
        text-align: center;
    }}
</style>
</head>
<body>

    <!-- RozgarOne Brand Header Banner -->
    <table style="width: 100%; background: #022c22; color: #ffffff; padding: 6px 12px; border-radius: 6px; margin-bottom: 12px;">
        <tr>
            <td style="font-weight: 900; font-size: 13pt;">
                Rozgar<span style="color: #10b981;">One</span> <span style="font-size: 9pt; font-weight: normal; color: #a7f3d0; margin-left: 8px;">| India's Verified Employment Portal</span>
            </td>
            <td style="text-align: right; font-size: 8.5pt; color: #d1fae5; font-weight: bold;">
                Official Website: www.rozgarone.online
            </td>
        </tr>
    </table>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">ROZGARONE VERIFIED CAREER BRIEF &bull; 2026 DRIVE</span>
                <div class="title">{title}</div>
                <div class="company">{company} &bull; Corporate Career Posting</div>
            </td>
            <td style="text-align: right; vertical-align: top; width: 150px;">
                <div style="font-size: 8.5pt; color: #64748b;">Doc ID: RO-REL-2026</div>
                <div style="font-size: 9.5pt; font-weight: bold; color: #059669;">Fee: ₹0 (Free)</div>
                <div style="font-size: 8.5pt; color: #64748b;">Handout Version: 1.0</div>
            </td>
        </tr>
    </table>

    <div class="section-title">Key Recruitment Summary</div>
    <table class="grid-table">
        <tr>
            <th>Total Openings</th>
            <td>{vacancies}</td>
        </tr>
        <tr>
            <th>Annual CTC Package</th>
            <td>{salary_range}</td>
        </tr>
        <tr>
            <th>Estimated In-Hand Pay</th>
            <td>{in_hand}</td>
        </tr>
        <tr>
            <th>Work Location & Mode</th>
            <td>{location} ({job_type})</td>
        </tr>
        <tr>
            <th>Educational Qualification</th>
            <td>{qualification}</td>
        </tr>
        <tr>
            <th>Age Limit Criteria</th>
            <td>{min_age} to {max_age} Years ({age_rules})</td>
        </tr>
        <tr>
            <th>Application Fee</th>
            <td>{application_fee} (Zero Charges)</td>
        </tr>
        <tr>
            <th>Application Timeline</th>
            <td>{start_date} &bull; Last Date: {last_date}</td>
        </tr>
    </table>

    <div class="section-title">Job Profile &amp; Daily Responsibilities (Kya Kaam Hoga)</div>
    <ul>
        {kaam_bullets}
    </ul>

    <div class="section-title">Selection Procedure</div>
    <ol>
        {selection_bullets}
    </ol>

    <div class="section-title">How to Apply Online (Step-by-Step)</div>
    <ol>
        {apply_bullets}
    </ol>

    <div class="section-title">Official Verification &amp; Application Links</div>
    <table class="grid-table">
        <tr>
            <th>Company Career Portal</th>
            <td>{official_apply_url}</td>
        </tr>
        <tr>
            <th>Company Official Site</th>
            <td>{official_website}</td>
        </tr>
        <tr>
            <th>RozgarOne Portal Page</th>
            <td>https://rozgarone.online/private-jobs</td>
        </tr>
    </table>

    <!-- IMPORTANT DISCLAIMER BOX (USER REQUESTED) -->
    <div class="disclaimer-box">
        <strong style="text-transform: uppercase; display: block; margin-bottom: 3px;">⚠️ महत्वपूर्ण सूचना एवं आधिकारिक अस्वीकरण (Important Disclaimer):</strong>
        यह सूचना पत्र (Information Handout) अभ्यर्थियों की सुविधा, स्पष्टता एवं मार्गदर्शन हेतु RozgarOne टीम द्वारा कंपनी के आधिकारिक करियर पोर्टल (careers.jio.com / ril.com) पर जारी नवीनतम भर्ती अधिसूचना के आधार पर तैयार किया गया है। <strong>यह कंपनी द्वारा जारी मूल सरकारी गजट या कानूनी अनुबंध नहीं है।</strong> किसी भी पद पर ऑनलाइन आवेदन करने या निर्णय लेने से पहले उम्मीदवार कंपनी की आधिकारिक वेबसाइट पर जाकर पूर्ण नियम, शर्तें, व योग्यता विवरण अवश्य पढ़ें। RozgarOne किसी भी भर्ती के लिए किसी भी अभ्यर्थी से कोई शुल्क नहीं लेता है।
    </div>

    <div class="footer-bar">
        RozgarOne Employment Portal &bull; www.rozgarone.online &bull; Bharat Ka Apna Job Portal &bull; Free Candidate Service
    </div>

</body>
</html>
"""

temp_html_path = r"D:\bharat-job\frontend\assets\docs\temp_render.html"

for job in all_reliance_jobs:
    pdf_filename = job["slug"].replace(".html", ".pdf")
    pdf_path = os.path.join(docs_dir, pdf_filename)
    
    kaam_b = "".join([f"<li><strong>{k.split(':')[0]}:</strong> {k.split(':')[1] if ':' in k else k}</li>" for k in job["kya_kaam_hoga"]])
    sel_b = "".join([f"<li>{s}</li>" for s in job["selection_process"]])
    app_b = "".join([f"<li>{a}</li>" for a in job["how_to_apply"]])
    
    rendered_html = pdf_template.format(
        title=job["title"],
        company=job["company"],
        vacancies=job["vacancies"],
        salary_range=job["salary_range"],
        in_hand=job["in_hand"],
        location=job["location"],
        job_type=job["job_type"],
        qualification=job["qualification"],
        min_age=job["min_age"],
        max_age=job["max_age"],
        age_rules=job["age_rules"],
        application_fee=job["application_fee"],
        start_date=job["start_date"],
        last_date=job["last_date"],
        official_apply_url=job["official_apply_url"],
        official_website=job["official_website"],
        kaam_bullets=kaam_b,
        selection_bullets=sel_b,
        apply_bullets=app_b
    )
    
    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)
        
    cmd = [chrome, "--headless=new", "--disable-gpu", f"--print-to-pdf={pdf_path}", temp_html_path]
    subprocess.run(cmd, check=True)
    print(f"Updated Branded PDF: {pdf_filename} ({os.path.getsize(pdf_path)} bytes)")

if os.path.exists(temp_html_path):
    os.remove(temp_html_path)

print("All 10 PDFs updated with RozgarOne Branding and Mandatory Disclaimer!")
