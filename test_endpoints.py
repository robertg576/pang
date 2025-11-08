"""
Test different endpoints to find the right one
"""

import requests
from config import API_KEY, BASE_URL, DOMAIN

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Test 1: Get all phone numbers (system level)
print("Test 1: System-level phone numbers")
print("-" * 50)
url1 = f"{BASE_URL}/phone-numbers"
response1 = requests.get(url1, headers=headers)
print(f"URL: {url1}")
print(f"Status: {response1.status_code}")
if response1.status_code == 200:
    data = response1.json()
    print(f"Success! Found {len(data) if isinstance(data, list) else 'unknown'} items")
    print(data[:2] if isinstance(data, list) and len(data) > 0 else data)  # Show first 2 items
else:
    print(f"Response: {response1.text}")

print("\n" + "=" * 50 + "\n")

# Test 2: Try lowercase domain
print("Test 2: Phone numbers with lowercase domain")
print("-" * 50)
url2 = f"{BASE_URL}/domains/ritel/phone-numbers"
response2 = requests.get(url2, headers=headers)
print(f"URL: {url2}")
print(f"Status: {response2.status_code}")
if response2.status_code == 200:
    data = response2.json()
    print(f"Success! Found {len(data) if isinstance(data, list) else 'unknown'} items")
else:
    print(f"Response: {response2.text}")

print("\n" + "=" * 50 + "\n")

# Test 3: Try uppercase domain (original)
print("Test 3: Phone numbers with uppercase domain")
print("-" * 50)
url3 = f"{BASE_URL}/domains/RITEL/phone-numbers"
response3 = requests.get(url3, headers=headers)
print(f"URL: {url3}")
print(f"Status: {response3.status_code}")
if response3.status_code == 200:
    data = response3.json()
    print(f"Success! Found {len(data) if isinstance(data, list) else 'unknown'} items")
else:
    print(f"Response: {response3.text}")

print("\n" + "=" * 50 + "\n")

# Test 4: Try to get list of domains
print("Test 4: Get list of domains")
print("-" * 50)
url4 = f"{BASE_URL}/domains"
response4 = requests.get(url4, headers=headers)
print(f"URL: {url4}")
print(f"Status: {response4.status_code}")
if response4.status_code == 200:
    data = response4.json()
    print(f"Success! Found {len(data) if isinstance(data, list) else 'unknown'} domains")
    if isinstance(data, list) and len(data) > 0:
        print("First few domains:")
        for domain in data[:5]:
            print(f"  - {domain.get('domain', domain) if isinstance(domain, dict) else domain}")
else:
    print(f"Response: {response4.text}")
