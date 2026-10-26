import asyncio
from playwright.async_api import async_playwright

async def verify_live_match():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={'width': 1366, 'height': 800})

        print("Testing live https://rozgarone.online ...")
        await page.goto("https://rozgarone.online", wait_until="networkidle")
        await asyncio.sleep(2)

        top_items = await page.evaluate("""() => {
            const container = document.getElementById('resultsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('a')).map(a => {
                const title = a.querySelector('h4') ? a.querySelector('h4').innerText.trim() : a.innerText.trim();
                return title;
            }).filter(x => x.length > 0);
        }""")
        print("\nLIVE TOP BOX:")
        for i, t in enumerate(top_items[:6]):
            print(f"  {i+1}. {t[:60]}")

        await page.click("button[data-cat='results']")
        await asyncio.sleep(2)

        cards = await page.evaluate("""() => {
            const container = document.getElementById('explorerJobsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('.group')).map(card => {
                const title = card.querySelector('h3') ? card.querySelector('h3').innerText.trim() : '';
                const btn = card.querySelector('a[target="_blank"]') ? card.querySelector('a[target="_blank"]').innerText.trim() : '';
                const badge = card.querySelector('.font-mono') ? card.querySelector('.font-mono').innerText.trim() : '';
                return { title, btn, badge };
            });
        }""")

        print("\nLIVE EXPLORER RESULTS TAB:")
        for i, c in enumerate(cards[:6]):
            safe_btn = c['btn'].encode('ascii', errors='ignore').decode('ascii')
            print(f"  {i+1}. {c['title'][:60]} | Date: {c['badge']} | Action: {safe_btn}")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(verify_live_match())
