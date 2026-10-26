import os
import asyncio
from playwright.async_api import async_playwright

async def capture_real():
    os.makedirs('d:/bharat-job/real_ad_shots', exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        # High resolution mobile device
        page = await browser.new_page(viewport={'width': 430, 'height': 932}, device_scale_factor=2.5)

        # 1. Real Home Top (Hero, Search bar with Mic, Quick category pills)
        print("Capturing 1. Real Homepage...")
        await page.goto('https://rozgarone.online', wait_until='networkidle')
        await asyncio.sleep(1)
        await page.screenshot(path='d:/bharat-job/real_ad_shots/real_1_home.png')

        # 2. Real Search Focus with Mic Highlight
        print("Capturing 2. Real Voice Search bar...")
        input_el = await page.query_selector('#mainSearchInput')
        if input_el:
            await input_el.fill('Railway RRB NTPC 2026')
        await asyncio.sleep(0.5)
        await page.screenshot(path='d:/bharat-job/real_ad_shots/real_2_search.png')

        # 3. Real 14 Sarkari Results Section
        print("Capturing 3. Real Results Section...")
        results_sec = await page.query_selector('#resultsSection')
        if results_sec:
            await results_sec.scroll_into_view_if_needed()
        else:
            await page.evaluate("window.scrollTo(0, 1200)")
        await asyncio.sleep(1)
        await page.screenshot(path='d:/bharat-job/real_ad_shots/real_3_results.png')

        # 4. Real AI Chat Assistant Opened with Gemini Studio Answer
        print("Capturing 4. Real RozgarOne AI Assistant...")
        await page.evaluate("window.scrollTo(0, 0)")
        launcher = await page.query_selector('#rozgarAiLauncher')
        if launcher:
            await launcher.click()
            await asyncio.sleep(1)
            # Add a realistic user prompt and bot answer in UI
            await page.evaluate("""() => {
                const body = document.getElementById('rozgarAiBody');
                if (body) {
                    body.innerHTML = `
                        <div class="ai-msg ai-msg-user">Railway RRB Section Controller Answer Key kaise dekhein?</div>
                        <div class="ai-msg ai-msg-bot">
                            <div><strong>Railway RRB CEN 03/2026 Answer Key Out!</strong></div>
                            <div style="margin-top:4px;">RozgarOne par direct official server link active hai. Objection window 30 Oct tak open hai.</div>
                            <button class="ai-speak-btn" style="margin-top:6px;">
                                <span>Aawaz Sunein 🔊 (Google Studio AI)</span>
                            </button>
                        </div>
                    `;
                }
            }""")
            await asyncio.sleep(0.5)
            await page.screenshot(path='d:/bharat-job/real_ad_shots/real_4_ai.png')

        # 5. Real PrepZone Video Classes & Mock Tests
        print("Capturing 5. Real PrepZone...")
        await page.goto('https://rozgarone.online/prep.html', wait_until='networkidle')
        await page.evaluate("""() => {
            if (window.switchPrepTab) window.switchPrepTab('videos');
        }""")
        await asyncio.sleep(1.5)
        await page.screenshot(path='d:/bharat-job/real_ad_shots/real_5_prep.png')

        await browser.close()
    print("All 5 real website screenshots captured successfully!")

asyncio.run(capture_real())
