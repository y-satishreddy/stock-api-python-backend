# Stock API — Python FastAPI Backend

FastAPI microservice fetching stock symbols and real-time quote data via the **Alpha Vantage** REST API (`SYMBOL_SEARCH` and `GLOBAL_QUOTE`), designed to pair with the **Stock AI Agent** Spring Boot and React services.

## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/stock-details` | Accepts `{ "query": "AAPL" }` (symbol or company name) and returns quote details |

## Tech Stack

- **Framework:** Python 3, FastAPI, Pydantic, Requests, Uvicorn
- **External API:** Alpha Vantage (`ALPHAVANTAGE_API_KEY`)

## Environment Configuration

Copy `.env.example` to `.env` and supply your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
ALPHAVANTAGE_API_KEY=your_alphavantage_api_key
OPENAI_MODEL=gpt-4o-mini
```

## Local Setup

```bash
pip install fastapi uvicorn requests pydantic
uvicorn app:app --reload --port 8000
```
