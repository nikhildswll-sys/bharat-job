import os
import subprocess

docs_dir = r"D:\bharat-job\frontend\assets\docs"
os.makedirs(docs_dir, exist_ok=True)

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

from generate_all_amazon_jobs import all_amazon_jobs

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
        width: 28%;
        font-weight: bold;
    }}
    .section-title {{
        font-size: 11pt;
        font-weight: bold;
        color: #065f46;
        border-left: 4px solid #10b981;
        padding-left: 8px;
        margin: 12px 0 6px 0;
    }}
    ul, ol {{
        margin: 4px 0 8px 18px;
        padding: 0;
    }}
    li {{
        margin-bottom: 3px;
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
            <td style="font-size: 13pt; font-weight: 900; color: #ffffff;">
                ROZGAR<span style="color: #10b981;">ONE</span> &bull; <span style="font-size: 10pt; font-weight: normal; color: #6ee7b7;">VERIFIED CORPORATE DESK</span>
            </td>
            <td style="text-align: right; font-size: 8.5pt; color: #a7f3d0;">
                Notification Reference: R1-AMZ-2026-IN
            </td>
        </tr>
    </table>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">&#10003; 100% Verified Corporate Drive</span>
                <div class="title">{title}</div>
                <div class="company">{company} &bull; Vacancies: {vacancies}</div>
            </td>
        </tr>
    </table>

    <table class="grid-table">
        <tr>
            <th>Company / Organization</th>
            <td><strong>{company}</strong></td>
        </tr>
        <tr>
            <th>Post / Role Name</th>
            <td>{short_title}</td>
        </tr>
        <tr>
            <th>Total Openings</th>
            <td><strong>{vacancies}</strong></td>
        </tr>
        <tr>
            <th>Job Type / Mode</th>
            <td>{job_type}</td>
        </tr>
        <tr>
            <th>Work Location</th>
            <td>{location}</td>
        </tr>
        <tr>
            <th>Educational Qualification</th>
            <td>{qualification}</td>
        </tr>
        <tr>
            <th>Age Limit</th>
            <td>{min_age} to {max_age} Years ({age_rules})</td>
        </tr>
        <tr>
            <th>Monthly In-Hand Salary</th>
            <td><strong>{in_hand}</strong></td>
        </tr>
        <tr>
            <th>Annual CTC Range</th>
            <td>{salary_range}</td>
        </tr>
        <tr>
            <th>Application Fee</th>
            <td><strong>{application_fee}</strong></td>
        </tr>
        <tr>
            <th>Registration Period</th>
            <td>From {start_date} to {last_date}</td>
        </tr>
    </table>

    <div class="section-title">Day-to-Day Responsibilities &amp; Work Description (Kya Kaam Hoga)</div>
    <ul>
        {responsibilities_li}
    </ul>

    <div class="section-title">Selection Process &amp; Stages</div>
    <ol>
        {selection_li}
    </ol>

    <div class="section-title">How to Apply (Online Application Instructions)</div>
    <ol>
        {apply_li}
    </ol>

    <!-- Mandatory RozgarOne Disclaimer Box Requested by User -->
    <div class="disclaimer-box">
        <strong>महत्वपूर्ण सूचना एवं आधिकारिक अस्वीकरण (Mandatory RozgarOne Disclaimer):</strong><br>
        यह सूचना पत्रक (Handout) RozgarOne टीम द्वारा अभ्यर्थियों की सुविधा एवं जागरूकता हेतु तैयार किया गया एक सूचना सारांश है। यह कोई आधिकारिक सरकारी गजट या कंपनी का मूल बॉन्ड नहीं है। सभी नियम, शर्तें, रिक्तियां एवं चयन प्रक्रिया {company} के पूर्णतः आधिकारिक अधिकार क्षेत्र में आती हैं। उम्मीदवार आवेदन करने से पूर्व कंपनी की आधिकारिक वेबसाइट (<strong>{official_website}</strong>) पर मूल विवरण अवश्य पढ़ें। RozgarOne किसी भी प्रकार का प्लेसमेंट शुल्क या आवेदन शुल्क नहीं लेता है।
    </div>

    <div class="footer-bar">
        RozgarOne Private &amp; MNC Desk &bull; Official Apply Link: {official_apply_url} &bull; Published for Indian Aspirants
    </div>

</body>
</html>"""

temp_html_dir = r"D:\bharat-job\scripts\temp_amazon_pdfs"
os.makedirs(temp_html_dir, exist_ok=True)

success_count = 0
for job in all_amazon_jobs:
    pdf_name = job["slug"].replace(".html", ".pdf")
    pdf_path = os.path.join(docs_dir, pdf_name)
    temp_html_path = os.path.join(temp_html_dir, job["slug"])

    resp_li = "".join([f"<li>{item}</li>" for item in job["kya_kaam_hoga"]])
    sel_li = "".join([f"<li>{item}</li>" for item in job["selection_process"]])
    app_li = "".join([f"<li>{item}</li>" for item in job["how_to_apply"]])

    filled_html = pdf_template.format(
        title=job["title"],
        company=job["company"],
        vacancies=job["vacancies"],
        short_title=job["short_title"],
        job_type=job["job_type"],
        location=job["location"],
        qualification=job["qualification"],
        min_age=job["min_age"],
        max_age=job["max_age"],
        age_rules=job["age_rules"],
        in_hand=job["in_hand"],
        salary_range=job["salary_range"],
        application_fee=job["application_fee"],
        start_date=job["start_date"],
        last_date=job["last_date"],
        responsibilities_li=resp_li,
        selection_li=sel_li,
        apply_li=app_li,
        official_website=job["official_website"],
        official_apply_url=job["official_apply_url"]
    )

    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(filled_html)

    # Compile using headless Chrome
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        temp_html_path
    ]
    
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
        success_count += 1
        print(f"Generated PDF: {pdf_name} ({os.path.getsize(pdf_path):,} bytes)")
    else:
        print(f"Failed to generate {pdf_name}")

print(f"\nAll {success_count}/{len(all_amazon_jobs)} Amazon India Official PDF Handouts compiled successfully in frontend/assets/docs/!")
