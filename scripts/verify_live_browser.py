import asyncio
from playwright.async_api import async_playwright

async def verify_live():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # Emulate standard desktop browser
        context = await browser.new_context(
            viewport={'width': 1366, 'height': 800},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        page = await context.new_page()

        print("Navigating to https://rozgarone.online ...")
        await page.goto("https://rozgarone.online", wait_until="networkidle", timeout=60000)
        await asyncio.sleep(2)

        # Scroll to video section
        video_sec = await page.query_selector("#rozgarVideoTourSection")
        if not video_sec:
            print("ERROR: #rozgarVideoTourSection not found on live site!")
            return

        await video_sec.scroll_into_view_if_needed()
        await asyncio.sleep(1)

        # Check video state before click
        pre_state = await page.evaluate("""() => {
            const v = document.getElementById('rozgarPromoVideoPlayer');
            return {
                src: v.currentSrc,
                duration: v.duration,
                paused: v.paused,
                readyState: v.readyState
            };
        }""")
        print(f"Pre-play state: {pre_state}")

        # Click the overlay to start playing
        await page.click("#rozgarVideoPlayOverlay")
        print("Clicked play overlay on live site!")

        # Wait 4 seconds for playback to advance
        await asyncio.sleep(4)

        post_state = await page.evaluate("""() => {
            const v = document.getElementById('rozgarPromoVideoPlayer');
            return {
                src: v.currentSrc,
                currentTime: v.currentTime,
                duration: v.duration,
                paused: v.paused,
                readyState: v.readyState,
                muted: v.muted,
                error: v.error ? v.error.message : null
            };
        }""")
        print(f"Post-play state on LIVE: {post_state}")

        # Capture screenshot
        screenshot_path = "C:/Users/NIKIL/.gemini/antigravity/brain/92b64fec-4027-4f2f-b814-0d15cb369eac/live_video_verified.png"
        await page.screenshot(path=screenshot_path)
        print(f"Saved screenshot to {screenshot_path}")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(verify_live())
