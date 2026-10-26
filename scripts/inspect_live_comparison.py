import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://rozgarone.online", wait_until="networkidle")
        await asyncio.sleep(2)

        # 1. Get top resultsContainer items
        top_results = await page.evaluate("""() => {
            const container = document.getElementById('resultsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('a')).map(a => a.textContent.trim()).filter(t => t.length > 5);
        }""")
        print("TOP BOX RESULTS (resultsContainer):")
        for i, t in enumerate(top_results[:8]):
            print(f"  {i+1}. {t}")

        # 2. Click Results tab in explorer
        await page.click("button[data-cat='results']")
        await asyncio.sleep(2)

        # Get cards in explorer
        explorer_results = await page.evaluate("""() => {
            const container = document.getElementById('explorerJobsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('h3')).map(h => h.textContent.trim());
        }""")
        print("\nEXPLORER RESULTS CARDS (All Jobs Explorer -> Results Tab):")
        for i, t in enumerate(explorer_results[:8]):
            print(f"  {i+1}. {t}")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(inspect())
