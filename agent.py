import requests
from langchain_ollama import ChatOllama
from langchain_core.tools import tool

# Try different import locations for create_react_agent
try:
    # Try the deprecated location first (since it works for you)
    from langgraph.prebuilt import create_react_agent
    print("Using langgraph.prebuilt.create_react_agent")
except ImportError:
    try:
        from langchain.agents import create_react_agent
        print("Using langchain.agents.create_react_agent")
    except ImportError:
        # Last resort: build agent manually
        from langchain.agents import AgentExecutor, create_tool_calling_agent
        from langchain_core.prompts import ChatPromptTemplate
        print("Using create_tool_calling_agent fallback")

# --- DEFINE TOOLS USING @tool DECORATOR ---
@tool
def search_destination(destination: str) -> str:
    """Find attractions and activities for a destination. Input: city name."""
    try:
        response = requests.post(
            "http://127.0.0.1:3000/search_destination",
            json={"destination": destination},
            timeout=10
        )
        if response.status_code != 200: 
            return f"Error: {response.status_code}"
        data = response.json()
        result = f"Destination: {data.get('destination')}\nAttractions:\n"
        for attr in data.get('attractions', []):
            result += f"- {attr['name']} ({attr['type']}): {attr['description']}\n"
        return result
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def estimate_budget(input_str: str) -> str:
    """Calculate estimated travel cost. Input format: 'city,days' (e.g., 'Paris,5')"""
    try:
        parts = input_str.split(',')
        if len(parts) < 2: 
            return "Error: Input must be 'destination,days'"
        response = requests.post(
            "http://127.0.0.1:3001/estimate_budget",
            json={"destination": parts[0].strip(), "days": int(parts[1].strip())},
            timeout=10
        )
        data = response.json()
        return f"Total: ${data.get('estimated_cost_usd')}\nBreakdown: {data.get('breakdown')}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def get_weather(input_str: str) -> str:
    """Check weather conditions. Input format: 'city,month_number' (e.g., 'Tokyo,7' for July)"""
    try:
        parts = input_str.split(',')
        if len(parts) < 2: 
            return "Error: Input must be 'destination,month'"
        response = requests.post(
            "http://127.0.0.1:3002/get_weather",
            json={"destination": parts[0].strip(), "month": int(parts[1].strip())},
            timeout=10
        )
        data = response.json()
        return f"Weather: {data.get('temperature_celsius')}C, {data.get('conditions')}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def convert_currency(input_str: str) -> str:
    """Convert currency amounts. Input format: 'amount,from,to' (e.g., '100,USD,EUR')"""
    try:
        parts = input_str.split(',')
        if len(parts) < 3: 
            return "Error: Input must be 'amount,from,to'"
        response = requests.post(
            "http://127.0.0.1:3003/convert_currency",
            json={
                "amount": float(parts[0]), 
                "from_currency": parts[1].strip(), 
                "to_currency": parts[2].strip()
            },
            timeout=10
        )
        data = response.json()
        return f"{data.get('original_amount')} {data.get('from_currency')} = {data.get('converted_amount')} {data.get('to_currency')}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def calculate(expression: str) -> str:
    """Perform mathematical calculations. Input: math expression (e.g., '500*3+200')"""
    try:
        response = requests.post(
            "http://127.0.0.1:3004/calculate",
            json={"expression": expression},
            timeout=10
        )
        return f"Result: {response.json().get('result')}"
    except Exception as e:
        return f"Error: {str(e)}"

# --- SETUP TOOLS LIST ---
tools = [
    search_destination,
    estimate_budget,
    get_weather,
    convert_currency,
    calculate
]

# --- SETUP LLM ---
llm = ChatOllama(model="llama3.2", temperature=0)

# --- CREATE AGENT (suppress the deprecation warning by keeping the working import) ---
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

from langgraph.prebuilt import create_react_agent
agent_executor = create_react_agent(llm, tools)

print("✓ Travel Agent initialized successfully")

# --- RUN FUNCTION ---
def run_travel_agent(user_request: str) -> str:
    """Execute the travel agent with a user request."""
    try:
        # LangGraph uses message-based input/output
        result = agent_executor.invoke({"messages": [("user", user_request)]})
        
        # Extract the final AI message
        messages = result.get("messages", [])
        if messages:
            # Get the last message (AI's response)
            final_message = messages[-1]
            return final_message.content if hasattr(final_message, 'content') else str(final_message)
        
        return "No response generated"
            
    except Exception as e:
        return f"Error running agent: {str(e)}\n\nPlease ensure all microservices are running on ports 3000-3004."