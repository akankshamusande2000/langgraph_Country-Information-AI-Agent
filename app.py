import streamlit as st
import os
from dotenv import load_dotenv
from agent.graph import create_country_agent

# Initialize environment and agent
load_dotenv()
agent = create_country_agent()

# Set up the UI
st.set_page_config(page_title="Country Info AI Agent", page_icon="🌍")

st.title("🌍 Country Information AI Agent")
st.markdown("""
Extracts details about any country (population, currency, capital, etc.) using:
- **LangGraph** (Workflow orchestration)
- **Google Gemini** (LLM)
- **REST Countries API** (Real-time data)
""")

# Input field
query = st.text_input("Ask about a country:", placeholder="What is the population and currency of France?")

if query:
    with st.spinner("Analyzing query..."):
        try:
            # Invoke the LangGraph agent
            result = agent.invoke({"user_query": query})
            
            # Display result if successful
            if result.get("final_answer"):
                st.success("Analysis Complete")
                st.write("**Agent's Answer:**")
                st.info(result.get("final_answer"))
            
            # Display error gracefully if any
            if result.get("error"):
                st.error(f"Error: {result['error']}")
                
            # Intermediate details (optional debugging view)
            with st.expander("Show Agent Step Details"):
                st.json({
                    "extracted_params": result.get("extracted_params"),
                    # Truncate large API data for display
                    "api_response_count": len(result.get("api_response", [])) if result.get("api_response") else 0
                })
                
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")

# Sidebar for metadata
with st.sidebar:
    st.subheader("Tech Stack")
    st.write("- LangGraph")
    st.write("- Google Gemini 1.5 Flash")
    st.write("- REST Countries API")
    st.divider()
    st.info("Built as part of the Country Information AI Agent Assignment.")
