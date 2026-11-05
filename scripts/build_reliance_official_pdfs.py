import os
import subprocess

docs_dir = r"D:\bharat-job\frontend\assets\docs"
os.makedirs(docs_dir, exist_ok=True)

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Import all 10 reliance jobs from generate_all_reliance_jobs
from generate_all_reliance_jobs import all_reliance_jobs

pdf_template = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title} — Official Recruitment Handout</title>
<style>
    @page {{
        size: A4 portrait;
        margin: 15mm 15mm 15mm 15mm;
    }}
    body {{
        font-family: Arial, Helvetica, sans-serif;
        color: #1e293b;
        margin: 0;
        padding: 0;
        font-size: 11pt;
        line-height: 1.5;
    }}
    .header-table {{
        width: 100%;
        border-bottom: 2px solid #059669;
        padding-bottom: 12px;
        margin-bottom: 16px;
    }}
    .badge {{
        background: #ecfdf5;
        color: #065f46;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 9pt;
        font-weight: bold;
        border: 1px solid #a7f3d0;
        display: inline-block;
    }}
    .title {{
        font-size: 16pt;
        font-weight: bold;
        color: #0f172a;
        margin: 8px 0 4px 0;
    }}
    .company {{
        font-size: 11pt;
        font-weight: bold;
        color: #059669;
    }}
    .grid-table {{
        width: 100%;
        border-collapse: collapse;
        margin: 14px 0;
    }}
    .grid-table th, .grid-table td {{
        border: 1px solid #cbd5e1;
        padding: 8px 10px;
        font-size: 10pt;
    }}
    .grid-table th {{
        background: #f8fafc;
        color: #475569;
        text-align: left;
        width: 28%;
    }}
    .grid-table td {{
        background: #ffffff;
        font-weight: 600;
        color: #0f172a;
    }}
    .section-title {{
        font-size: 12pt;
        font-weight: bold;
        color: #0f172a;
        border-left: 4px solid #059669;
        padding-left: 8px;
        margin: 18px 0 8px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    ul, ol {{
        margin: 6px 0 12px 18px;
        padding: 0;
    }}
    li {{
        margin-bottom: 5px;
        font-size: 10pt;
    }}
    .notice-box {{
        background: #fffbeb;
        border: 1px solid #fde68a;
        border-radius: 6px;
        padding: 10px 14px;
        font-size: 9.5pt;
        color: #92400e;
        margin: 14px 0;
    }}
    .footer-bar {{
        margin-top: 24px;
        border-top: 1px solid #e2e8f0;
        padding-top: 10px;
        font-size: 8.5pt;
        color: #64748b;
        text-align: center;
    }}
</style>
</head>
<body>

    <table class="header-table">
        <tr>
            <td>
                <span class="badge">OFFICIAL VERIFIED RECRUITMENT HANDOUT 2026</span>
                <div class="title">{title}</div>
                <div class="company">{company} &bull; Corporate Career Notification</div>
            </td>
            <td style="text-align: right; vertical-align: top; width: 140px;">
                <div style="font-size: 9pt; color: #64748b;">Ref No: RO-REL-2026</div>
                <div style="font-size: 9pt; font-weight: bold; color: #059669;">Application Fee: ₹0</div>
                <div style="font-size: 9pt; color: #64748b;">RozgarOne Verified</div>
            </td>
        </tr>
    </table>

    <div class="notice-box">
        <strong>Anti-Fraud Advisory:</strong> {company} NEVER charges any application fee, registration charge, or security deposit. All applications must be submitted directly through official company portals.
    </div>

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
            <td>{application_fee}</td>
        </tr>
        <tr>
            <th>Application Window</th>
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

    <div class="section-title">Official Online Application Links</div>
    <table class="grid-table">
        <tr>
            <th>Official Career Portal</th>
            <td>{official_apply_url}</td>
        </tr>
        <tr>
            <th>Corporate Website</th>
            <td>{official_website}</td>
        </tr>
        <tr>
            <th>RozgarOne Verification</th>
            <td>https://rozgarone.online/private-jobs</td>
        </tr>
    </table>

    <div class="footer-bar">
        &copy; 2026 RozgarOne Employment Portal &bull; Verified Corporate Recruitment Handout &bull; Free For Aspirants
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
    print(f"Generated PDF: {pdf_filename} ({os.path.getsize(pdf_path)} bytes)")

if os.path.exists(temp_html_path):
    os.remove(temp_html_path)

print("All 10 official Reliance PDF notification files generated in frontend/assets/docs/!")
