import asyncio
from services.detector import detect_site_type
from services.static_extractor import extract_static_links
from services.lxml_extractor import extract_lxml_links
from services.playwright_extractor import extract_playwright_links
from services.selenium_extractor import extract_selenium_links

async def extract_links_auto(url: str) -> dict:
    """
    Automatic link extractor with optimized efficiency:
    - Fast static extraction first
    - Playwright for dynamic content
    - Selenium fallback for failures
    """
    site_type = detect_site_type(url)
    links = []

    try:
        # ---------------- STATIC EXTRACTION ----------------
        links = extract_static_links(url)
        if not links or len(links) < 5:
            links = extract_lxml_links(url)

        # ---------------- DYNAMIC EXTRACTION ----------------
        if site_type == "dynamic" or len(links) < 5:
            # Use Playwright only if dynamic site or static extraction is insufficient
            links = await asyncio.wait_for(
                extract_playwright_links(url),
                timeout=8  # short timeout for speed
            )

    except asyncio.TimeoutError:
        # Playwright timed out → fallback to Selenium
        links = extract_selenium_links(url)
    except Exception:
        # Any unexpected failure → fallback to Selenium
        links = extract_selenium_links(url)

    return {
        "url": url,
        "site_type": site_type,
        "total_links": len(links),
        "links": sorted(set(links))
    }
