import unittest
from unittest.mock import MagicMock, patch
from agent.graph import create_country_agent
from agent.state import AgentState

class TestCountryAgentGraph(unittest.TestCase):
    """
    E2E integration tests for the Country Information Agent graph using mocked LLMs.
    """
    
    @patch('agent.nodes.ChatGoogleGenerativeAI')
    @patch('agent.nodes.get_country_data')
    def test_agent_graph_full_flow(self, mock_get_data, mock_llm_class):
        """
        Tests the full LangGraph flow: Intent -> Tool -> Synthesis.
        """
        # 1. Mock the Intent Extraction LLM
        mock_llm_instance = MagicMock()
        mock_llm_class.return_value = mock_llm_instance
        
        # Mock structured output for intent identification
        class MockExtraction:
            def __init__(self, country, fields):
                self.country = country
                self.fields = fields
                
        mock_result = MockExtraction(country="Germany", fields=["population"])
            
        mock_intent_chain = MagicMock()
        # LangChain might call the mock as a callable or its .invoke() method
        mock_intent_chain.invoke.return_value = mock_result
        mock_intent_chain.return_value = mock_result
        
        # Mock synthesis LLM response
        mock_synthesis_response = MagicMock(content="The population of Germany is 83 million.")
        
        # Setup the LLM mock
        mock_llm_instance.with_structured_output.return_value = mock_intent_chain
        mock_llm_instance.invoke.return_value = mock_synthesis_response
        mock_llm_instance.return_value = mock_synthesis_response
        
        # 2. Mock the API tool response
        mock_get_data.return_value = [{"name": {"common": "Germany"}, "population": 83000000}]
        
        # 3. Create and execute the agent
        agent = create_country_agent()
        
        initial_state = {"user_query": "What is the population of Germany?"}
        result = agent.invoke(initial_state)
        
        # 4. Assertions
        self.assertEqual(result["extracted_params"]["country"], "Germany")
        self.assertIn("population", result["extracted_params"]["fields"])
        self.assertIsNotNone(result["api_response"])
        self.assertEqual(result["final_answer"], "The population of Germany is 83 million.")
        self.assertIsNone(result.get("error"))

    @patch('agent.nodes.ChatGoogleGenerativeAI')
    def test_agent_error_handling(self, mock_llm_class):
        """
        Tests how the agent handles failure at intent identification.
        """
        mock_llm_instance = MagicMock()
        mock_llm_class.return_value = mock_llm_instance
        
        # Mock a failure
        mock_intent_chain = MagicMock()
        # Set side_effect on both call and invoke
        mock_intent_chain.invoke.side_effect = Exception("LLM Timeout")
        mock_intent_chain.side_effect = Exception("LLM Timeout")
        
        mock_llm_instance.with_structured_output.return_value = mock_intent_chain
        
        agent = create_country_agent()
        result = agent.invoke({"user_query": "Invalid query"})
        
        self.assertIn("error", result)
        self.assertIn("Failed to extract intent", result["error"])

if __name__ == "__main__":
    unittest.main()
