"""
Test script to verify NetSapiens API connection
This will test if your API key and hostname are working correctly
"""

import requests
from config import API_KEY, BASE_URL

def test_api_connection():
    """Test the API connection by calling the version endpoint"""

    print("Testing NetSapiens API connection...")
    print(f"Base URL: {BASE_URL}")
    print("-" * 50)

    # The version endpoint is a simple endpoint to test connectivity
    url = f"{BASE_URL}/version"

    # Set up headers with API Key authentication
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        # Make the API request
        response = requests.get(url, headers=headers)

        # Check if successful
        if response.status_code == 200:
            print("✓ SUCCESS! API connection is working!")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"✗ FAILED! Status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False

    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    test_api_connection()
