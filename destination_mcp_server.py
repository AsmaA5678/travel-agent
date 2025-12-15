from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from typing import List

app = FastAPI(title="Destination Search MCP Server")

class DestinationRequest(BaseModel):
    destination: str

class Activity(BaseModel):
    name: str
    type: str
    description: str
    duration_hours: float

class DestinationResponse(BaseModel):
    destination: str
    attractions: List[Activity]
    local_tips: List[str]

@app.post("/search_destination")
def search_destination(request: DestinationRequest) -> DestinationResponse:
    """Retrieve tourist attractions, landmarks, and activities for a destination."""
    
    destinations = {
        "barcelona": {
            "attractions": [
                {"name": "Sagrada Familia", "type": "landmark", "description": "Gaudí's masterpiece basilica", "duration_hours": 2.0},
                {"name": "Park Güell", "type": "park", "description": "Colorful park designed by Gaudí", "duration_hours": 2.5},
                {"name": "Las Ramblas", "type": "street", "description": "Famous tree-lined pedestrian street", "duration_hours": 1.5},
                {"name": "Gothic Quarter", "type": "neighborhood", "description": "Medieval streets and architecture", "duration_hours": 3.0},
                {"name": "Casa Batlló", "type": "landmark", "description": "Modernist building by Gaudí", "duration_hours": 1.5},
                {"name": "Barcelona Beach", "type": "beach", "description": "Mediterranean beach and boardwalk", "duration_hours": 3.0},
                {"name": "Montjuïc", "type": "hill", "description": "Hill with castle, gardens, and city views", "duration_hours": 4.0}
            ],
            "tips": [
                "Try tapas at local bars",
                "Book Sagrada Familia tickets in advance",
                "Use the metro for easy transportation",
                "Siesta time is 2-5pm, many shops close"
            ]
        },
        "paris": {
            "attractions": [
                {"name": "Eiffel Tower", "type": "landmark", "description": "Iconic iron tower", "duration_hours": 2.5},
                {"name": "Louvre Museum", "type": "museum", "description": "World's largest art museum", "duration_hours": 4.0},
                {"name": "Notre-Dame", "type": "cathedral", "description": "Gothic cathedral", "duration_hours": 1.5},
                {"name": "Champs-Élysées", "type": "street", "description": "Famous avenue", "duration_hours": 2.0},
                {"name": "Sacré-Cœur", "type": "basilica", "description": "Basilica on Montmartre hill", "duration_hours": 2.0}
            ],
            "tips": [
                "Buy Paris Museum Pass for skip-the-line access",
                "Try authentic croissants and café culture",
                "Metro is efficient but watch for pickpockets"
            ]
        },
        "default": {
            "attractions": [
                {"name": "City Center", "type": "area", "description": "Main tourist area", "duration_hours": 3.0},
                {"name": "Local Museum", "type": "museum", "description": "City history museum", "duration_hours": 2.0},
                {"name": "Main Square", "type": "landmark", "description": "Historic square", "duration_hours": 1.5},
                {"name": "Park", "type": "park", "description": "City park", "duration_hours": 2.0}
            ],
            "tips": [
                "Check local customs and etiquette",
                "Learn basic phrases in local language",
                "Use official tourism information centers"
            ]
        }
    }
    
    dest_lower = request.destination.lower()
    dest_data = destinations.get(dest_lower, destinations["default"])
    
    return DestinationResponse(
        destination=request.destination,
        attractions=[Activity(**a) for a in dest_data["attractions"]],
        local_tips=dest_data["tips"]
    )

@app.get("/tools")
def get_tools():
    """Return available tools in MCP format."""
    return {
        "tools": [
            {
                "name": "search_destination",
                "description": "Retrieves tourist attractions, landmarks, and activities for a given destination",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "destination": {"type": "string", "description": "Destination city name"}
                    },
                    "required": ["destination"]
                }
            }
        ]
    }

if __name__ == "__main__":
    print("🗺️  Destination Search MCP Server starting on port 3000...")
    uvicorn.run(app, host="127.0.0.1", port=3000)