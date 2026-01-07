from fastapi import APIRouter, Query, HTTPException
import asyncio
from services.orchestrator import extract_links_auto

router = APIRouter()

@router.get("/extract-links")
async def extract_links(url: str = Query(..., description="Target website URL")):
    """
    Extract links automatically:
    - Fast static extraction
    - Dynamic extraction with Playwright if needed
    - Selenium fallback on failure
    """
    try:
        # Run extraction with overall timeout
        return await asyncio.wait_for(
            extract_links_auto(url),
            timeout=15  # overall max timeout for slow dynamic sites
        )
    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Extraction timed out. The site may be very slow or heavily dynamic."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )
