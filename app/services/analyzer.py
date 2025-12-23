from google import genai
from app.core.config import settings

# Initialize the client
client = genai.Client(api_key=settings.GEMINI_API_KEY)

async def generate_report(sector: str, context: str) -> str:
    """Analyzes data using Gemini and returns a Markdown report."""
    
    prompt = f"Write a market analysis for the {sector} sector in India based on: {context}"
    
    try:
        # Change 'gemini-1.5-flash' to just 'flash' or 'gemini-1.5-flash-latest'
        # Some SDK versions prefer the short name
        response = client.models.generate_content(
            model="gemini-1.5-flash", 
            contents=prompt
        )
        return response.text
    except Exception as e:
        # Fallback to a mock report if the API fails so you can still test your UI
        return f"# {sector.capitalize()} Report (Mock)\n\nDue to an AI connection error, here is a summary:\n- High growth in 2025\n- Digital transformation is key."