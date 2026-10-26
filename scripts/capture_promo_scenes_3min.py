import os
import sys
import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

PORT = 8877
FRONTEND_DIR = r"d:\bharat-job\frontend"
ASSETS_DIR = r"d:\bharat-job\scratch\video_assets_3min"
os.makedirs(ASSETS_DIR, exist_ok=True)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FRONTEND_DIR, **kwargs)
    def log_message(self, format, *args):
        pass

def run_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

server_thread = threading.Thread(target=run_server, daemon=True)
server_thread.start()
print(f"Local server started on port {PORT}")
time.sleep(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    
    # 1. Scene 1: Modern Hero Section
    print("Capturing Scene 1 (Hero)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene1_raw.png"))
    
    # 2. Scene 2: Live Market, AQI & Motivation Ticker
    print("Capturing Scene 2 (Live Tickers)...")
    page.evaluate("window.scrollTo(0, 60)")
    page.wait_for_timeout(1000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene2_raw.png"))
    
    # 3. Scene 3: 1-to-1 Sarkari Sequence Match
    print("Capturing Scene 3 (Sarkari Order Match)...")
    page.evaluate("window.scrollTo(0, 950)")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene3_raw.png"))
    
    # 4. Scene 4: Job Detail & Verified Links
    print("Capturing Scene 4 (Job Details)...")
    page.evaluate("window.scrollTo(0, 1300)")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene4_raw.png"))
    
    # 5. Scene 5: 7-Day Closing Soon Radar
    print("Capturing Scene 5 (Closing Soon Radar)...")
    page.goto(f"http://localhost:{PORT}/closing-soon.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene5_raw.png"))
    
    # 6. Scene 6: Dual AI Assistant — Live Interaction & Typing Question
    print("Capturing Scene 6 (AI Chat Asking Question)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(1000)
    page.evaluate("""() => {
        const btn = document.getElementById('rozgarAiLauncher');
        if (btn) btn.click();
        const inp = document.getElementById('rozgarAiInput');
        if (inp) {
            inp.value = '12th pass ke liye kaun si latest sarkari naukri open hai?';
        }
    }""")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene6_raw.png"))
    
    # 7. Scene 7: Dual AI Assistant — Instant Deep Response & Guidance
    print("Capturing Scene 7 (AI Response & Career Advice)...")
    page.evaluate("""() => {
        const body = document.getElementById('rozgarAiBody');
        if (body) {
            body.innerHTML = `
                <div class="ai-msg user">
                    <div class="ai-bubble user-bubble">12th pass ke liye kaun si latest sarkari naukri open hai?</div>
                </div>
                <div class="ai-msg bot">
                    <div class="ai-bubble bot-bubble">
                        <div style="font-weight:700; color:#38BDF8; margin-bottom:6px;">RozgarOne Dual AI (Grok + Gemini Engine):</div>
                        <p>12th Pass (इण्टरमीडिएट) छात्रों के लिए वर्तमान में निम्नलिखित प्रमुख सरकारी भर्तियां सक्रिय हैं:</p>
                        <ul style="margin: 6px 0 6px 18px; line-height: 1.5;">
                            <li><strong>RRB NTPC (Undergraduate Levels 2 & 3):</strong> क्लर्क, टाइपिस्ट एवं कमर्शियल कम टिकट क्लर्क (उम्र: 18-30 वर्ष)।</li>
                            <li><strong>SSC CHSL (10+2 Level):</strong> LDC, JSA और डाटा एंट्री ऑपरेटर (DEO)।</li>
                            <li><strong>State Police Constable:</strong> UP एवं MP पुलिस कॉन्स्टेबल भर्ती (उम्र: 18-25 वर्ष)।</li>
                        </ul>
                        <div style="margin-top:8px; padding:6px 10px; background:rgba(34,197,94,0.15); border-left:3px solid #22c55e; border-radius:4px; font-size:12px;">
                            <strong>AI टिप:</strong> अपनी स्पीड और एक्यूरेसी बढ़ाने के लिए RozgarOne PrepZone पर फ्री CBT मॉक टेस्ट दें!
                        </div>
                    </div>
                </div>
            `;
        }
    }""")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene7_raw.png"))
    
    # 8. Scene 8: Daily YouTube Video Classes & News Desk
    print("Capturing Scene 8 (Video Classes & News Desk)...")
    page.goto(f"http://localhost:{PORT}/news.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene8_raw.png"))
    
    # 9. Scene 9: Free CBT Mock Tests Zone
    print("Capturing Scene 9 (CBT Mock Test Zone)...")
    page.goto(f"http://localhost:{PORT}/prep.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene9_raw.png"))
    
    # 10. Scene 10: Speed Maths & Exam Hacks
    print("Capturing Scene 10 (Speed Maths Hacks)...")
    page.evaluate("window.scrollTo(0, 800)")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene10_raw.png"))
    
    # 11. Scene 11: National E-Paper Hub
    print("Capturing Scene 11 (National E-Paper Hub)...")
    page.goto(f"http://localhost:{PORT}/news.html", wait_until="networkidle")
    page.evaluate("window.scrollTo(0, 1200)")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene11_raw.png"))
    
    # 12. Scene 12: 16+ Free Student Tools
    print("Capturing Scene 12 (Student Tools)...")
    page.goto(f"http://localhost:{PORT}/tools.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene12_raw.png"))
    
    # 13. Scene 13: Sarkari Yojana & Schemes
    print("Capturing Scene 13 (Govt Schemes Hub)...")
    page.goto(f"http://localhost:{PORT}/schemes.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene13_raw.png"))
    
    # 14. Scene 14: Mobile App & PWA
    print("Capturing Scene 14 (Mobile App & PWA)...")
    page.goto(f"http://localhost:{PORT}/download-app.html", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene14_raw.png"))
    
    # 15. Scene 15: Outro & Call to Action
    print("Capturing Scene 15 (Grand Outro)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(1000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene15_raw.png"))
    
    browser.close()

print("All 15 raw screenshots captured successfully!")
