from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Currency Converter MCP Server")

class ConversionRequest(BaseModel):
    amount: float
    from_currency: str
    to_currency: str

class ConversionResponse(BaseModel):
    original_amount: float
    from_currency: str
    converted_amount: float
    to_currency: str
    exchange_rate: float

@app.post("/convert_currency")
def convert_currency(request: ConversionRequest) -> ConversionResponse:
    """Convert amount from one currency to another."""
    
    # Simplified exchange rates (USD base)
    rates = {
        "USD": 1.0,
        "EUR": 0.92,
        "GBP": 0.79,
        "JPY": 149.50,
        "AUD": 1.52,
        "CAD": 1.36,
        "CHF": 0.88,
        "CNY": 7.24,
        "INR": 83.12,
        "MAD": 9.87  # Moroccan Dirham
    }
    
    from_curr = request.from_currency.upper()
    to_curr = request.to_currency.upper()
    
    if from_curr not in rates or to_curr not in rates:
        # Default to 1:1 if currency not found
        return ConversionResponse(
            original_amount=request.amount,
            from_currency=from_curr,
            converted_amount=request.amount,
            to_currency=to_curr,
            exchange_rate=1.0
        )
    
    # Convert to USD first, then to target currency
    amount_in_usd = request.amount / rates[from_curr]
    converted_amount = amount_in_usd * rates[to_curr]
    exchange_rate = rates[to_curr] / rates[from_curr]
    
    return ConversionResponse(
        original_amount=request.amount,
        from_currency=from_curr,
        converted_amount=round(converted_amount, 2),
        to_currency=to_curr,
        exchange_rate=round(exchange_rate, 4)
    )

@app.get("/tools")
def get_tools():
    """Return available tools in MCP format."""
    return {
        "tools": [
            {
                "name": "convert_currency",
                "description": "Converts travel costs into the user's preferred currency",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "amount": {"type": "number", "description": "Amount to convert"},
                        "from_currency": {"type": "string", "description": "Source currency code (e.g., USD, EUR)"},
                        "to_currency": {"type": "string", "description": "Target currency code"}
                    },
                    "required": ["amount", "from_currency", "to_currency"]
                }
            }
        ]
    }

if __name__ == "__main__":
    print("💱 Currency Converter MCP Server starting on port 3003...")
    uvicorn.run(app, host="127.0.0.1", port=3003)