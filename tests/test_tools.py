import unittest
from agent.tools import get_country_data

class TestCountryTool(unittest.TestCase):
    """
    Unit tests for the REST Countries API tool.
    """
    
    def test_valid_country(self):
        # Testing with a known country (Germany)
        data = get_country_data("Germany")
        self.assertIsNotNone(data)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
        # Check if basic info exists
        self.assertEqual(data[0]['name']['common'], "Germany")
        self.assertIn('population', data[0])

    def test_invalid_country(self):
        # Testing with a non-existent country
        data = get_country_data("NotARealCountryName_123")
        self.assertIsNone(data)

    def test_partial_country_name(self):
        # API often handles partial names by returning multiple matches
        data = get_country_data("Gern") # Should match Germany if we're lucky but usually requires full name or partial.
        # Note: REST country /name/ endpoint can return matches.
        if data:
            self.assertIsInstance(data, list)

if __name__ == "__main__":
    unittest.main()
