from fastapi import APIRouter, Depends, Request, Query
from fastapi.responses import Response # Add this import
from app.services.search import get_market_news
from app.services.analyzer import generate_report
from app.core.security import get_api_key, limiter

router = APIRouter()

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request, 
    sector: str, 
    download: bool = False, # Add this parameter
    api_key: str = Depends(get_api_key)
):
    raw_data = await get_market_news(sector)
    report_md = await generate_report(sector, raw_data)
    
    # If user wants a file instead of JSON
    if download:
        return Response(
            content=report_md,
            media_type="text/markdown",
            headers={"Content-Disposition": f"attachment; filename={sector}_report.md"}
        )
    
    return {
        "sector": sector,
        "report": report_md
    }