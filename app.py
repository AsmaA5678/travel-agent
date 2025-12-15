import streamlit as st
from agent import run_travel_agent

# Page configuration
st.set_page_config(
    page_title="AI Travel Agent",
    page_icon="✈️",
    layout="wide"
)

# Title and description
st.title("✈️ AI Travel Planning Agent")
st.markdown("""
Welcome to your AI-powered travel assistant! I can help you with:
- 🏛️ Finding attractions and activities
- 💰 Estimating travel budgets
- 🌤️ Checking weather conditions
- 💱 Converting currencies
- 🧮 Calculating costs
""")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about travel planning..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = run_travel_agent(prompt)
            st.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar with examples
with st.sidebar:
    st.header("💡 Example Queries")
    
    example_queries = [
        "What are the top attractions in Paris?",
        "Estimate the budget for 5 days in Tokyo",
        "What's the weather like in Barcelona in July?",
        "Convert 1000 USD to EUR",
        "Calculate the total cost: 500 + 300 + 150"
    ]
    
    st.markdown("**Try asking:**")
    for query in example_queries:
        if st.button(query, key=query):
            st.session_state.messages.append({"role": "user", "content": query})
            st.rerun()
    
    st.divider()
    
    st.markdown("### ⚙️ Services Required")
    st.markdown("""
    Make sure these services are running:
    - Port 3000: Destination Search
    - Port 3001: Budget Estimator
    - Port 3002: Weather Service
    - Port 3003: Currency Converter
    - Port 3004: Calculator
    """)
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()