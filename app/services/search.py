from ddgs import DDGS # Updated import

async def get_market_news(sector: str) -> str:
    with DDGS() as ddgs:
        # The new syntax for ddgs 6.x+ is slightly different
        results = list(ddgs.text(f"India {sector} sector trade 2025", max_results=5))
        return "\n".join([f"- {r['title']}: {r['body']}" for r in results])