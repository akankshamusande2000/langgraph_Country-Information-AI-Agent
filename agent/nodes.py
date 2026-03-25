from typing import Dict, Any, List, Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from agent.state import AgentState
from agent.tools import get_country_data

# Define the extraction structure
class CountryIntent(BaseModel):
    country: str = Field(description="The name of the country mentioned in the query.")
    fields: List[str] = Field(description="The specific fields requested by the user, e.g., 'population', 'capital', 'currency'.")

def node_extract_intent(state: AgentState) -> Dict[str, Any]:
    """
    Extracts the country and specific fields from the user's query using an LLM.
    """
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an assistant for a Country Information AI agent. Your task is to identify the country name and the specific parameters requested by the user from their query."),
        ("user", "{query}")
    ])
    
    # We use structured output to get the Pydantic model
    chain = prompt | llm.with_structured_output(CountryIntent)
    
    try:
        extraction = chain.invoke({"query": state["user_query"]})
        return {
            "extracted_params": {
                "country": extraction.country,
                "fields": extraction.fields
            }
        }
    except Exception as e:
        return {"error": f"Failed to extract intent: {str(e)}"}

def node_call_tool(state: AgentState) -> Dict[str, Any]:
    """
    Calls the REST Countries API with the extracted country name.
    """
    if state.get("error"):
        return {}
    
    params = state["extracted_params"]
    country = params["country"]
    
    data = get_country_data(country)
    
    if data is None:
        return {"error": f"Could not find information for country '{country}'."}
    
    return {"api_response": data}

def node_synthesize_answer(state: AgentState) -> Dict[str, Any]:
    """
    Generates a human-readable answer grounded in the API data.
    """
    if state.get("error"):
        # We can handle the error by synthesizing a graceful message
        return {"final_answer": f"Sorry, I encountered an error: {state['error']}"}
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an assistant that synthesizes answers for questions about countries using real-time API data. Focus ONLY on the information requested by the user. If the data provides multiple countries for a name, clarify. Format numbers nicely."),
        ("user", "User query: {query}\n\nAPI Data: {data}\n\nAnswer the user's question directly and concisely based on the data above.")
    ])
    
    chain = prompt | llm
    
    response = chain.invoke({
        "query": state["user_query"],
        "data": str(state["api_response"])
    })
    
    return {"final_answer": response.content}
