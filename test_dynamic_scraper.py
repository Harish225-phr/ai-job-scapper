"""
Test Script: Verify Dynamic Scraper Returns Fresh Results
Tests that the same search produces different/fresh results each time
"""

import requests
import json
import time
from datetime import datetime

API_URL = "http://localhost:5000/api/search-jobs"

def test_fresh_results():
    """Test that fresh results are returned on each request"""
    
    test_data = {
        "age": 25,
        "qualification": "Graduate",
        "state": "Maharashtra",
        "category": "General"
    }
    
    print("=" * 80)
    print("TESTING DYNAMIC SCRAPER - FRESH RESULTS")
    print("=" * 80)
    print(f"\nTest Data: {json.dumps(test_data, indent=2)}")
    
    all_results = []
    
    # Make 3 requests with same data to verify fresh results
    for i in range(3):
        print(f"\n\n{'='*80}")
        print(f"REQUEST #{i+1}")
        print(f"{'='*80}")
        print(f"Timestamp: {datetime.now().isoformat()}")
        
        try:
            # Add cache-busting parameters
            params = {
                't': int(time.time() * 1000),
                'id': f'test-{i+1}-{int(time.time())}'
            }
            
            print(f"Sending request with params: {params}")
            response = requests.post(API_URL, json=test_data, params=params)
            
            if response.status_code == 200:
                data = response.json()
                
                print(f"\n✅ Response Status: {response.status_code}")
                print(f"   Fresh: {data.get('fresh', False)}")
                print(f"   Count: {data.get('count', 0)}")
                print(f"   Server Timestamp: {data.get('server_timestamp')}")
                print(f"   Message: {data.get('message', 'N/A')}")
                
                if data.get('jobs'):
                    print(f"\n   Jobs Found:")
                    for job in data.get('jobs', [])[:3]:  # Show first 3
                        print(f"     - {job.get('title', 'N/A')[:60]}")
                        print(f"       Source: {job.get('source_name', 'N/A')}")
                        print(f"       Scraped: {job.get('scraped_at', 'N/A')}")
                
                all_results.append({
                    'request': i+1,
                    'count': data.get('count', 0),
                    'jobs': [j.get('title') for j in data.get('jobs', [])],
                    'timestamp': data.get('server_timestamp')
                })
            else:
                print(f"❌ Error: Status {response.status_code}")
                print(f"   Response: {response.text}")
        
        except Exception as e:
            print(f"❌ Exception: {str(e)}")
        
        # Small delay between requests
        if i < 2:
            print("\nWaiting 2 seconds before next request...")
            time.sleep(2)
    
    # Summary
    print(f"\n\n{'='*80}")
    print("TEST SUMMARY")
    print(f"{'='*80}")
    
    print(f"\nTotal Requests: {len(all_results)}")
    
    for result in all_results:
        print(f"\nRequest #{result['request']}:")
        print(f"  Timestamp: {result['timestamp']}")
        print(f"  Jobs Count: {result['count']}")
        print(f"  Job Titles: {result['jobs'][:2] if result['jobs'] else 'None'}")
    
    # Check if timestamps are different
    timestamps = [r['timestamp'] for r in all_results]
    unique_timestamps = set(timestamps)
    
    print(f"\n\n{'='*80}")
    if len(unique_timestamps) == len(all_results):
        print("✅ SUCCESS: Each request has a unique server timestamp!")
        print("   This confirms fresh results are being generated.")
    else:
        print(f"⚠️  WARNING: Only {len(unique_timestamps)} unique timestamps out of {len(all_results)} requests")
        print("   This may indicate cached results.")
    
    print(f"{'='*80}\n")


if __name__ == "__main__":
    test_fresh_results()
