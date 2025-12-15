from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Calculator MCP Server")

class CalculationRequest(BaseModel):
    expression: str

class CalculationResponse(BaseModel):
    expression: str
    result: float

@app.post("/calculate")
def calculate(request: CalculationRequest) -> CalculationResponse:
    """Perform arithmetic calculations safely."""
    
    try:
        # Safe evaluation - only allow basic math operations
        allowed_chars = set('0123456789+-*/()%. ')
        if not all(c in allowed_chars for c in request.expression):
            raise ValueError("Invalid characters in expression")
        
        # Evaluate the expression
        result = eval(request.expression, {"__builtins__": {}}, {})
        
        return CalculationResponse(
            expression=request.expression,
            result=float(result)
        )
    except Exception as e:
        return CalculationResponse(
            expression=request.expression,
            result=0.0
        )

@app.get("/tools")
def get_tools():
    """Return available tools in MCP format."""
    return {
        "tools": [
            {
                "name": "calculate",
                "description": "Performs arithmetic operations for calculations during reasoning (e.g., '100 * 5', '(200 + 300) / 2')",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {"type": "string", "description": "Mathematical expression to evaluate"}
                    },
                    "required": ["expression"]
                }
            }
        ]
    }

if __name__ == "__main__":
    print("🔢 Calculator MCP Server starting on port 3004...")
    uvicorn.run(app, host="127.0.0.1", port=3004)