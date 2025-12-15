from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Budget Calculator MCP Server")

class BudgetRequest(BaseModel):
    destination: str
    days: int

class BudgetResponse(BaseModel):
    destination: str
    days: int
    estimated_cost_usd: float
    breakdown: dict

@app.post("/estimate_budget")
def estimate_budget(request: BudgetRequest) -> BudgetResponse:
    """Estimate travel budget in USD based on destination and days."""
    
    # Base costs per day by destination (simplified)
    destination_costs = {
        "barcelona": 150,
        "paris": 200,
        "london": 180,
        "tokyo": 170,
        "new york": 220,
        "rome": 140,
        "dubai": 190,
        "bangkok": 80,
        "default": 120
    }
    
    dest_lower = request.destination.lower()
    daily_cost = destination_costs.get(dest_lower, destination_costs["default"])
    
    accommodation = daily_cost * 0.5 * request.days
    food = daily_cost * 0.3 * request.days
    activities = daily_cost * 0.2 * request.days
    total = accommodation + food + activities
    
    return BudgetResponse(
        destination=request.destination,
        days=request.days,
        estimated_cost_usd=round(total, 2),
        breakdown={
            "accommodation": round(accommodation, 2),
            "food": round(food, 2),
            "activities": round(activities, 2)
        }
    )

@app.get("/tools")
def get_tools():
    """Return available tools in MCP format."""
    return {
        "tools": [
            {
                "name": "estimate_budget",
                "description": "Estimates total travel cost in USD based on destination and number of days",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "destination": {"type": "string", "description": "Travel destination city"},
                        "days": {"type": "integer", "description": "Number of days"}
                    },
                    "required": ["destination", "days"]
                }
            }
        ]
    }

if __name__ == "__main__":
    print("🏦 Budget Calculator MCP Server starting on port 3001...")
    uvicorn.run(app, host="127.0.0.1", port=3001)