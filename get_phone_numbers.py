"""
Script to pull phone numbers from NetSapiens API for a specific domain
"""

import requests
import json
from config import API_KEY, BASE_URL, DOMAIN

def get_phone_numbers(domain):
    """
    Get all phone numbers for a specific domain

    Args:
        domain (str): The domain name (e.g., 'RITEL')

    Returns:
        dict: JSON response with phone numbers
    """

    print(f"Fetching phone numbers for domain: {domain}")
    print("-" * 50)

    # Build the endpoint URL
    url = f"{BASE_URL}/domains/{domain}/phonenumbers"

    # Set up headers with API Key authentication
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        # Make the API request
        print(f"Requesting: {url}")
        response = requests.get(url, headers=headers)

        # Check if successful
        if response.status_code == 200:
            print("✓ SUCCESS! Phone numbers retrieved successfully!")
            print("-" * 50)

            # Parse the JSON response
            data = response.json()

            # Pretty print the response
            print(json.dumps(data, indent=2))

            # If it's a list, show count
            if isinstance(data, list):
                print("-" * 50)
                print(f"Total phone numbers found: {len(data)}")

            return data

        else:
            print(f"✗ FAILED! Status code: {response.status_code}")
            print(f"Response: {response.text}")
            return None

    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return None

def get_phone_number_count(domain):
    """
    Get the count of phone numbers for a domain

    Args:
        domain (str): The domain name

    Returns:
        int: Count of phone numbers
    """

    url = f"{BASE_URL}/domains/{domain}/phonenumbers/count"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            count_data = response.json()
            print(f"Phone number count: {count_data}")
            return count_data
        else:
            print(f"Could not get count. Status: {response.status_code}")
            return None

    except Exception as e:
        print(f"Error getting count: {str(e)}")
        return None

if __name__ == "__main__":
    # Get phone numbers for the configured domain
    phone_numbers = get_phone_numbers(DOMAIN)

    # Optionally get the count
    print("\n" + "=" * 50)
    print("Getting phone number count...")
    print("=" * 50)
    get_phone_number_count(DOMAIN)
