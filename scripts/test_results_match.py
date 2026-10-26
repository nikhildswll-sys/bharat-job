import asyncio
from playwright.async_api import async_playwright
import http.server
import socketserver
import threading

PORT = 8997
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
        page = await browser.new_page(viewport={'width': 1366, 'height': 800})

        print("Opening local test server...")
        await page.goto(f"http://localhost:{PORT}/index.html", wait_until="networkidle")
        await asyncio.sleep(2)

        # 1. Inspect top results container
        top_items = await page.evaluate("""() => {
            const container = document.getElementById('resultsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('a')).map(a => {
                const title = a.querySelector('h4') ? a.querySelector('h4').innerText.trim() : a.innerText.trim();
                const href = a.getAttribute('href');
                return { title, href };
            }).filter(x => x.title.length > 0);
        }""")
        print("\n=== TOP BOX RESULTS (resultsContainer) ===")
        for i, it in enumerate(top_items[:6]):
            print(f"{i+1}. {it['title'][:60]} ({it['href']})")

        # 2. Click Results filter button in Explorer
        await page.click("button[data-cat='results']")
        await asyncio.sleep(2)

        # 3. Inspect cards in Explorer
        cards = await page.evaluate("""() => {
            const container = document.getElementById('explorerJobsContainer');
            if (!container) return [];
            return Array.from(container.querySelectorAll('.group')).map(card => {
                const title = card.querySelector('h3') ? card.querySelector('h3').innerText.trim() : '';
                const catTag = card.querySelector('.uppercase') ? card.querySelector('.uppercase').innerText.trim() : '';
                const statusBadge = card.querySelectorAll('.rounded-md')[1] ? card.querySelectorAll('.rounded-md')[1].innerText.trim() : '';
                const btn = card.querySelector('a[target="_blank"]') ? card.querySelector('a[target="_blank"]').innerText.trim() : '';
                const datePill = card.querySelector('.font-mono') ? card.querySelector('.font-mono').innerText.trim() : '';
                return { title, catTag, statusBadge, btn, datePill };
            });
        }""")

        print("\n=== EXPLORER RESULTS TAB CARDS (First 6) ===")
        for i, c in enumerate(cards[:6]):
            safe_btn = c['btn'].encode('ascii', errors='ignore').decode('ascii')
            print(f"{i+1}. {c['title'][:60]}")
            print(f"   Tag: {c['catTag']} | Status: {c['statusBadge']} | Date: {c['datePill']} | Action: {safe_btn}")

        # 4. Verify match
        matched = True
        for i in range(min(len(top_items), 6)):
            top_title = top_items[i]['title']
            card_title = cards[i]['title']
            if top_title != card_title:
                print(f"MISMATCH at #{i+1}: '{top_title[:30]}' vs '{card_title[:30]}'")
                matched = False

        if matched:
            print("\n>>> SUCCESS: TOP RESULTS BOX AND EXPLORER RESULTS TAB MATCH 100% PERFECTLY! <<<")

        # Take screenshot of the explorer section
        exp_elem = await page.query_selector("#allJobsExplorerSection")
        if exp_elem:
            await exp_elem.scroll_into_view_if_needed()
            await asyncio.sleep(1)
            await page.screenshot(path="C:/Users/NIKIL/.gemini/antigravity/brain/92b64fec-4027-4f2f-b814-0d15cb369eac/verify_results_perfect_match.png")
            print("Saved screenshot to verify_results_perfect_match.png")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(run())
