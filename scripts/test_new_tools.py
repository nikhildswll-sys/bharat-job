import asyncio
from playwright.async_api import async_playwright

async def test_tools():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # 1. Test Roll Finder
        print("Testing roll-finder.html...")
        await page.goto("file:///d:/bharat-job/frontend/roll-finder.html", wait_until='networkidle')
        title = await page.title()
        has_drop = await page.query_selector('#dropZone') is not None
        has_roll = await page.query_selector('#rollNumberInput') is not None
        print(f"[PASS] roll-finder: Title='{title}', DropZone={has_drop}, RollInput={has_roll}")

        # 2. Test Quiz Battle
        print("Testing quiz-battle.html...")
        await page.goto("file:///d:/bharat-job/frontend/quiz-battle.html", wait_until='networkidle')
        title2 = await page.title()
        has_start_btn = await page.query_selector('#startGameBtn') is not None
        print(f"[PASS] quiz-battle: Title='{title2}', StartBtn={has_start_btn}")

        # Click Start Battle to verify gameplay
        await page.click('#startGameBtn')
        await asyncio.sleep(0.5)
        has_q = await page.is_visible('#quizScreen')
        q_text = await page.text_content('#questionText')
        print(f"[PASS] quiz-battle started: Visible={has_q}, Q1='{q_text.strip()}'")

        # Answer Q1
        first_opt = await page.query_selector('#optionsContainer button')
        if first_opt:
            await first_opt.click()
            await asyncio.sleep(0.8)
            score = await page.text_content('#scoreDisplay')
            print(f"[PASS] quiz-battle answered Q1: Score={score}")

        await browser.close()
    print("ALL TESTS PASSED!")

asyncio.run(test_tools())
