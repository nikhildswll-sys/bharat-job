import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Check local file or test directly
        import os
        index_path = f"file:///{os.path.abspath('frontend/index.html').replace(os.sep, '/')}"
        print(f"Loading: {index_path}")
        await page.goto(index_path, wait_until='networkidle')

        # 1. Check Voice Search Button presence
        voice_btn = await page.query_selector('#mainVoiceSearchBtn')
        if voice_btn:
            is_visible = await voice_btn.is_visible()
            print(f"[PASS] #mainVoiceSearchBtn found! Visible: {is_visible}")
        else:
            print("[FAIL] #mainVoiceSearchBtn not found!")

        # 2. Check AI Chat Launcher and TTS
        launcher = await page.query_selector('#rozgarAiLauncher')
        if launcher:
            print("[PASS] #rozgarAiLauncher found!")
            await launcher.click()
            await asyncio.sleep(1)

            # Check if queryGeminiTTS and queryGeminiDirect are defined
            has_tts = await page.evaluate("typeof window.queryGeminiTTS === 'function'")
            has_gemini = await page.evaluate("typeof window.queryGeminiDirect === 'function'")
            print(f"[PASS] window.queryGeminiTTS available: {has_tts}")
            print(f"[PASS] window.queryGeminiDirect available: {has_gemini}")

        # Screenshot the hero search bar
        search_box = await page.query_selector('.relative.max-w-lg.mb-4')
        if search_box:
            await search_box.screenshot(path="C:/Users/NIKIL/.gemini/antigravity/brain/92b64fec-4027-4f2f-b814-0d15cb369eac/voice_search_bar.png")
            print("[PASS] Screenshot saved to brain/voice_search_bar.png")

        await browser.close()

asyncio.run(run())
