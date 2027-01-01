import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# Set ALPHAVANTAGE_API_KEY in environment variables or .env
ALPHAVANTAGE_API_KEY = os.getenv("ALPHAVANTAGE_API_KEY", "")

class StockRequest(BaseModel):
    query: str  # company name or symbol

@app.post("/stock-details")
def get_stock_details(request: StockRequest) -> Dict:
    query = request.query.strip().upper()
    print(f"🔎 Incoming query: {query}")  # log input

    # First try symbol directly
    stock_data = fetch_stock_data(query)
    if stock_data:
        print(f"✅ Stock data for {query}: {stock_data}")
        return stock_data

    # If query is not a symbol, search for symbol
    symbol = search_symbol(query)
    print(f"🔎 Searched symbol for {query}: {symbol}")
    if not symbol:
        return {"error": f"No stock found for {query}"}

    stock_data = fetch_stock_data(symbol)
    if stock_data:
        print(f"✅ Stock data for {symbol}: {stock_data}")
        return stock_data
    else:
        return {"error": f"No stock data available for {query}"}


def search_symbol(company_name: str):
    """Search for symbol by company name"""
    url = f"https://www.alphavantage.co/query?function=SYMBOL_SEARCH&keywords={company_name}&apikey={ALPHAVANTAGE_API_KEY}"
    response = requests.get(url)
    data = response.json()
    print(f"🔎 SYMBOL_SEARCH raw response: {data}")  # log raw API response
    if "bestMatches" in data and len(data["bestMatches"]) > 0:
        return data["bestMatches"][0]["1. symbol"]
    return None


def fetch_stock_data(symbol: str):
    """Fetch real-time stock data"""
    url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={ALPHAVANTAGE_API_KEY}"
    response = requests.get(url)
    data = response.json()
    print(f"🔎 GLOBAL_QUOTE raw response for {symbol}: {data}")  # log raw API response
    if "Global Quote" in data and data["Global Quote"]:
        quote = data["Global Quote"]
        return {
            "symbol": quote.get("01. symbol"),
            "open": quote.get("02. open"),
            "high": quote.get("03. high"),
            "low": quote.get("04. low"),
            "price": quote.get("05. price"),
            "volume": quote.get("06. volume"),
            "latest_trading_day": quote.get("07. latest trading day"),
            "previous_close": quote.get("08. previous close"),
            "change": quote.get("09. change"),
            "change_percent": quote.get("10. change percent")
        }
    return None
