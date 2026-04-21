"""
Test script to verify the relaxed filtering is working
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

# Test case 1: Basic search
print("=" * 80)
print("TEST 1: Basic Job Search (Age 25, Graduate, Maharashtra)")
print("=" * 80)

test_data = {
    "age": 25,
    "qualification": "Graduate",
    "state": "Maharashtra",
    "category": "General"
}

try:
    response = requests.post(f"{BASE_URL}/api/search-jobs", json=test_data)
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ API Response Status: {response.status_code}")
        print(f"✅ Success: {result.get('success')}")
        print(f"✅ Count: {result.get('count')} jobs")
        print(f"✅ Message: {result.get('message')}")
        print(f"✅ Note: {result.get('note', 'N/A')}")
        
        if result.get('count') > 0:
            print(f"\n📋 JOBS FOUND (showing first 3):")
            for i, job in enumerate(result.get('jobs', [])[:3], 1):
                print(f"\n   {i}. {job.get('title', 'Untitled')[:60]}")
                print(f"      Age: {job.get('age_limit', 'N/A')}")
                print(f"      Qual: {job.get('qualification', 'N/A')[:40]}")
                print(f"      Apply: {job.get('apply_link', 'N/A')[:50]}")
        else:
            print("\n⚠️ NO JOBS FOUND - This might indicate a scraping issue")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ Connection error: {e}")

print("\n" + "=" * 80)
print("TEST 2: Different Profile (Age 35, 12th Pass, UP)")
print("=" * 80)

test_data2 = {
    "age": 35,
    "qualification": "12th",
    "state": "Uttar Pradesh",
    "category": "OBC"
}

try:
    response = requests.post(f"{BASE_URL}/api/search-jobs", json=test_data2)
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ API Response Status: {response.status_code}")
        print(f"✅ Count: {result.get('count')} jobs")
        
        if result.get('count') > 0:
            print(f"✅ Jobs showing: YES")
        else:
            print(f"⚠️ Jobs showing: NO")
    else:
        print(f"❌ Error: {response.status_code}")
        
except Exception as e:
    print(f"❌ Connection error: {e}")

print("\n" + "=" * 80)
print("TEST SUMMARY")
print("=" * 80)
print("""
✅ If both tests show jobs (count > 0), the fix is working!
✅ The relaxed filtering should show:
   - Perfect matches first
   - Good partial matches
   - Jobs with missing data (still show them!)
   - Fallback to all jobs if nothing matches

Check server logs for:
   📋 FILTERING LOGIC output to see categorization
""")
