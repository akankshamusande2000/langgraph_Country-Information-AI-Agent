from langgraph.graph import StateGraph, START, END
from typing import Dict, Any

from agent.state import AgentState
from agent.nodes import (
    node_extract_intent,
    node_call_tool,
    node_synthesize_answer
)

def create_country_agent():
    """
    Creates and compiles the country agent graph using LangGraph.
    """
    # Initialize the graph with our state definition
    workflow = StateGraph(AgentState)

    # Define the nodes (using functions from nodes.py)
    workflow.add_node("intent_identification", node_extract_intent)
    workflow.add_node("tool_invocation", node_call_tool)
    workflow.add_node("answer_synthesis", node_synthesize_answer)

    # Add edges to define the workflow
    # START -> Intent Extraction -> Tool Invocation -> Answer Synthesis -> END
    workflow.add_edge(START, "intent_identification")
    workflow.add_edge("intent_identification", "tool_invocation")
    workflow.add_edge("tool_invocation", "answer_synthesis")
    workflow.add_edge("answer_synthesis", END)

    # Compile the graph
    app = workflow.compile()
    
    return app
