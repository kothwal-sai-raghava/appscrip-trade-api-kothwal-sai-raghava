# Trade Opportunities API (India Sector Analysis)

An AI-powered FastAPI service designed to analyze market data and provide trade insight reports for specific sectors in India.

## 🚀 Features
- **FastAPI Framework**: High-performance, asynchronous API.
- **AI Analysis**: Integrated with Google Gemini API for deep market synthesis.
- **Real-time Data**: Live web searching via DuckDuckGo (DDGS) to fetch current 2025 trends.
- **Security**: 
  - **API Key Authentication**: Secure access via `X-API-Key` header.
  - **Rate Limiting**: Prevents abuse (limit: 5 requests per minute).
  - **Input Validation**: Strict type checking via Pydantic.
- **Modular Architecture**: Clean separation between API, Security, and Service layers.

## 📂 Project Structure
```text
app/
├── api/          # Route handlers
├── core/         # Security, Rate limiting, and Config
├── services/     # AI Analysis (Gemini) and Search (DDGS)
└── main.py       # Application entry point 

