#!/usr/bin/env python3
"""
Quick test - Make API request and show debug output
"""

import requests
import json

BASE_URL = "http://localhost:5000/api/search-jobs"

test_data = {
    "age": 25,
    "qualification": "Graduate",
    "state": "Maharashtra",
    "category": "General"
}

print("\n" + "="*70)
print("TEST: Search Jobs API")
print("="*70)
print(f"Request Data: {json.dumps(test_data, indent=2)}")
print("="*70 + "\n")

try:
    response = requests.post(BASE_URL, json=test_data, timeout=60)
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nResponse:")
        print(f"  Success: {data.get('success')}")
        print(f"  Count: {data.get('count')} jobs")
        print(f"  Message: {data.get('message')}")
        
        if data.get('count', 0) > 0:
            print(f"\nFirst 3 Jobs:")
            for i, job in enumerate(data.get('jobs', [])[:3], 1):
                print(f"  {i}. {job.get('title', 'N/A')[:60]}")
                print(f"     Age: {job.get('age_limit', 'N/A')[:40]}")
                print(f"     Link: {job.get('apply_link', 'N/A')[:50]}")
            print("\n✅ SUCCESS - JOBS ARE SHOWING!")
        else:
            print("\n❌ PROBLEM - NO JOBS IN RESPONSE")
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(response.text[:500])
        
except requests.exceptions.Timeout:
    print("\n⚠️  Request timed out (scraping takes time)")
except requests.exceptions.ConnectionError:
    print("\n❌ Cannot connect to server at http://localhost:5000")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")

print("\n" + "="*70)
