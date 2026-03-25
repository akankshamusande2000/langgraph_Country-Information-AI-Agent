import requests
from typing import List, Dict, Any, Optional

def get_country_data(country: str) -> Optional[List[Dict[str, Any]]]:
    """
    Fetches country data from the REST Countries API.
    
    Args:
        country (str): The name of the country.
        
    Returns:
        Optional[List[Dict[str, Any]]]: The country data from the API, or None if not found/error.
    """
    url = f"https://restcountries.com/v3.1/name/{country}"
    try:
        response = requests.get(url, timeout=10)
        # Check if 404
        if response.status_code == 404:
            return None
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for '{country}': {e}")
        return None

# Placeholder for future tools if needed.
# For this assignment, we only need the REST Countries API.
