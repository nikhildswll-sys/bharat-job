import os
import sys
import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

PORT = 8765
FRONTEND_DIR = r"d:\bharat-job\frontend"
ASSETS_DIR = r"d:\bharat-job\scratch\video_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FRONTEND_DIR, **kwargs)
    def log_message(self, format, *args):
        pass # suppress logs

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
    
    # 1. Scene 1: Hero Section (Modern portal with Parliament & Ticker)
    print("Capturing Scene 1 (Hero)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene1_raw.png"))
    
    # 2. Scene 2: 1-to-1 Sarkari Sequence Match (Scroll down to Sarkari Order table)
    print("Capturing Scene 2 (Sarkari Order)...")
    page.evaluate("window.scrollTo(0, 950)")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene2_raw.png"))
    
    # 3. Scene 3: Closing Soon Page (Real 7-day deadlines with Last Day / 1 Day Left badges)
    print("Capturing Scene 3 (Closing Soon)...")
    page.goto(f"http://localhost:{PORT}/closing-soon.html", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene3_raw.png"))
    
    # 4. Scene 4: Dual AI Career Assistant (Open AI Modal with Gemini / Grok)
    print("Capturing Scene 4 (Dual AI)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(1000)
    # Open AI modal if exists
    page.evaluate("""() => {
        const modal = document.getElementById('aiChatModal') || document.querySelector('.ai-modal') || document.getElementById('aiModal');
        if (modal) {
            modal.classList.remove('hidden');
            modal.style.display = 'block';
        }
        const fab = document.getElementById('aiFab') || document.getElementById('ai-chat-btn');
        if (fab) fab.click();
    }""")
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene4_raw.png"))
    
    # 5. Scene 5: Daily Video Classes & News Desk
    print("Capturing Scene 5 (Video Desk)...")
    page.goto(f"http://localhost:{PORT}/news.html", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene5_raw.png"))
    
    # 6. Scene 6: Free CBT Mock Tests & Speed Maths
    print("Capturing Scene 6 (Prep CBT Zone)...")
    page.goto(f"http://localhost:{PORT}/prep.html", wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene6_raw.png"))
    
    # 7. Scene 7: CTA Outro (Clean Hero/Footer or Branding)
    print("Capturing Scene 7 (CTA Brand)...")
    page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
    page.wait_for_timeout(1000)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(1000)
    page.screenshot(path=os.path.join(ASSETS_DIR, "scene7_raw.png"))
    
    browser.close()

print("All raw screenshots captured successfully!")
