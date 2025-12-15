from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from datetime import datetime

app = FastAPI(title="Weather MCP Server")

class WeatherRequest(BaseModel):
    destination: str
    month: int  # 1-12

class WeatherResponse(BaseModel):
    destination: str
    month: str
    temperature_celsius: str
    conditions: str
    recommendation: str

@app.post("/get_weather")
def get_weather(request: WeatherRequest) -> WeatherResponse:
    """Get typical weather conditions for a destination and month."""
    
    # Simplified weather data
    weather_data = {
        "barcelona": {
            "summer": {"temp": "25-30", "conditions": "Sunny and warm", "rec": "Perfect for beach activities"},
            "winter": {"temp": "10-15", "conditions": "Mild and occasional rain", "rec": "Great for museums and indoor activities"},
            "spring": {"temp": "15-20", "conditions": "Pleasant", "rec": "Ideal for sightseeing"},
            "fall": {"temp": "18-23", "conditions": "Comfortable", "rec": "Perfect for outdoor exploring"}
        },
        "default": {
            "summer": {"temp": "20-28", "conditions": "Warm", "rec": "Good weather for outdoor activities"},
            "winter": {"temp": "5-12", "conditions": "Cool", "rec": "Consider indoor attractions"},
            "spring": {"temp": "12-18", "conditions": "Mild", "rec": "Pleasant for sightseeing"},
            "fall": {"temp": "15-20", "conditions": "Comfortable", "rec": "Great for exploration"}
        }
    }
    
    # Determine season
    if request.month in [6, 7, 8]:
        season = "summer"
    elif request.month in [12, 1, 2]:
        season = "winter"
    elif request.month in [3, 4, 5]:
        season = "spring"
    else:
        season = "fall"
    
    month_names = ["", "January", "February", "March", "April", "May", "June",
                   "July", "August", "September", "October", "November", "December"]
    
    dest_lower = request.destination.lower()
    weather = weather_data.get(dest_lower, weather_data["default"])[season]
    
    return WeatherResponse(
        destination=request.destination,
        month=month_names[request.month],
        temperature_celsius=weather["temp"],
        conditions=weather["conditions"],
        recommendation=weather["rec"]
    )

@app.get("/tools")
def get_tools():
    """Return available tools in MCP format."""
    return {
        "tools": [
            {
                "name": "get_weather",
                "description": "Provides typical weather conditions for travel dates to help adapt activity recommendations",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "destination": {"type": "string", "description": "Travel destination city"},
                        "month": {"type": "integer", "description": "Month number (1-12)"}
                    },
                    "required": ["destination", "month"]
                }
            }
        ]
    }

if __name__ == "__main__":
    print("🌤️  Weather MCP Server starting on port 3002...")
    uvicorn.run(app, host="127.0.0.1", port=3002)