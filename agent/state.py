from typing import TypedDict, List, Optional, Dict, Any

class AgentState(TypedDict):
    """
    Represents the state of the country information agent.
    """
    user_query: str
    extracted_params: Optional[Dict[str, Any]]  # { "country": "Germany", "fields": ["population"] }
    api_response: Optional[List[Dict[str, Any]]]
    final_answer: Optional[str]
    error: Optional[str]
