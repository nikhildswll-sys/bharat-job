import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

PORT = 8899
FRONTEND_DIR = r"d:\bharat-job\frontend"
ASSETS_DIR = r"d:\bharat-job\scratch\video_assets_3min"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FRONTEND_DIR, **kwargs)
    def log_message(self, format, *args):
        pass

server = socketserver.TCPServer(("", PORT), Handler)
t = threading.Thread(target=server.serve_forever, daemon=True)
t.start()
time.sleep(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(1000)
    
    # 1. Scene 6 (Prompt typed)
    page.evaluate("""() => {
        const btn = document.getElementById('rozgarAiLauncher');
        if (btn) btn.click();
        const inp = document.getElementById('rozgarAiInput');
        if (inp) {
            inp.value = '12th pass ke liye kaun si latest sarkari naukri open hai?';
        }
    }""")
    page.wait_for_timeout(1000)
    page.screenshot(path=f"{ASSETS_DIR}/scene6_raw.png")
    
    # 2. Scene 7 (Clean AI Response without Grok or Gemini)
    page.evaluate("""() => {
        const body = document.getElementById('rozgarAiBody');
        if (body) {
            body.innerHTML = `
                <div class="ai-msg user">
                    <div class="ai-bubble user-bubble">12th pass ke liye kaun si latest sarkari naukri open hai?</div>
                </div>
                <div class="ai-msg bot">
                    <div class="ai-bubble bot-bubble">
                        <div style="font-weight:700; color:#38BDF8; margin-bottom:6px;">RozgarOne Smart AI (करियर गाइड):</div>
                        <p>12th Pass (इण्टरमीडिएट) छात्रों के लिए वर्तमान में निम्नलिखित प्रमुख सरकारी भर्तियां सक्रिय हैं:</p>
                        <ul style="margin: 6px 0 6px 18px; line-height: 1.5;">
                            <li><strong>RRB NTPC (Undergraduate Levels):</strong> क्लर्क, टाइपिस्ट एवं टिकट क्लर्क पद (उम्र: 18-30 वर्ष)।</li>
                            <li><strong>SSC CHSL (10+2 Level):</strong> LDC, JSA और डाटा एंट्री ऑपरेटर (DEO)।</li>
                            <li><strong>State Police Constable:</strong> पुलिस कॉन्स्टेबल भर्ती (उम्र: 18-25 वर्ष)।</li>
                        </ul>
                        <div style="margin-top:8px; padding:6px 10px; background:rgba(34,197,94,0.15); border-left:3px solid #22c55e; border-radius:4px; font-size:12px;">
                            <strong>RozgarOne टिप:</strong> अपनी तैयारी जांचने के लिए PrepZone पर फ्री CBT मॉक टेस्ट दें!
                        </div>
                    </div>
                </div>
            `;
        }
    }""")
    page.wait_for_timeout(1000)
    page.screenshot(path=f"{ASSETS_DIR}/scene7_raw.png")
    
    browser.close()

print("Recaptured Scene 6 and Scene 7 cleanly without model names!")
