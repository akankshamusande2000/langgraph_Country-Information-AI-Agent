import os
from dotenv import load_dotenv
from typing import Dict, Any

from agent.graph import create_country_agent

def main():
    """
    Runner for the Country Information AI Agent.
    """
    # Load environment variables
    load_dotenv()
    
    # Check for API key (Gemini)
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY environment variable not found.")
        print("Please create a .env file with your API key: GOOGLE_API_KEY=your_key")
        return

    # Create the agent
    agent = create_country_agent()
    
    # Example user questions to test the agent
    test_queries = [
        "What is the population of Germany?",
        "What currency does Japan use?",
        "What is the capital and population of Brazil?"
    ]
    
    print("Country Information AI Agent (LangGraph Demo)")
    print("-" * 50)
    
    for query in test_queries:
        print(f"\nUser Query: {query}")
        
        # Invoke the agent graph
        # This will walk through each node (intent identification, tool invocation, synthesis)
        try:
            result = agent.invoke({"user_query": query})
            
            # Print intermediate steps in production for transparency
            # In a real production service, this might be logged.
            print(f"Extracted Params: {result.get('extracted_params')}")
            # print(f"API Data Received: {result.get('api_response')[0].get('name') if result.get('api_response') else 'None'}")
            
            # Print the final synthesized answer
            print(f"Agent's Answer: {result.get('final_answer')}")
            
            if result.get("error"):
                print(f"Error: {result['error']}")
                
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            
    print("\n" + "-" * 50)
    print("End-to-end testing complete.")

if __name__ == "__main__":
    main()
