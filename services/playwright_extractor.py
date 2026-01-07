from playwright.async_api import async_playwright

async def extract_playwright_links(url: str) -> list:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Go to page
        await page.goto(url, wait_until="domcontentloaded", timeout=15000)

        # 👇 CRITICAL FIX FOR statplanning.co.uk
        await page.wait_for_load_state("networkidle", timeout=8000)

        # Small JS settle delay (very important)
        await page.wait_for_timeout(1500)

        links = await page.eval_on_selector_all(
            "a[href]",
            "els => els.map(e => e.href)"
        )

        await browser.close()
        return links
