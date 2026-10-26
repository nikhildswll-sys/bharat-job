import asyncio
from playwright.async_api import async_playwright
import http.server
import socketserver
import threading
import os

PORT = 8992
DIRECTORY = "D:/bharat-job/frontend"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def start_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

async def run():
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    await asyncio.sleep(1)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        console_logs = []
        page.on("console", lambda msg: console_logs.append(f"{msg.type}: {msg.text}"))

        await page.goto(f"http://localhost:{PORT}/index.html", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        # Find video section
        video_elem = await page.query_selector("#rozgarPromoVideoPlayer")
        assert video_elem is not None, "Video element not found"

        # Check duration
        duration = await page.evaluate("() => document.getElementById('rozgarPromoVideoPlayer').duration")
        print(f"Initial duration: {duration}")

        # Click the overlay to play
        await page.click("#rozgarVideoPlayOverlay")
        print("Clicked play overlay")

        await asyncio.sleep(3)

        state = await page.evaluate("""() => {
            const v = document.getElementById('rozgarPromoVideoPlayer');
            return {
                paused: v.paused,
                currentTime: v.currentTime,
                duration: v.duration,
                readyState: v.readyState,
                error: v.error ? v.error.message : null
            };
        }""")
        print(f"Playback state after click: {state}")

        await page.screenshot(path="C:/Users/NIKIL/.gemini/antigravity/brain/92b64fec-4027-4f2f-b814-0d15cb369eac/verify_video_play_test.png")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
