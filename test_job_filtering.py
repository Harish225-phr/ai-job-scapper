"""
Test Script: Verify Strict Job Filtering
Tests that ONLY real job postings are returned, no results/admit cards/RTI pages
"""

import requests
import json
import time
from datetime import datetime

API_URL = "http://localhost:5000/api/search-jobs"

def test_job_filtering():
    """Test that only real job postings are returned"""
    
    test_data = {
        "age": 25,
        "qualification": "Graduate",
        "state": "Maharashtra",
        "category": "General"
    }
    
    print("=" * 80)
    print("TESTING STRICT JOB FILTERING")
    print("=" * 80)
    print(f"\nTest Data: {json.dumps(test_data, indent=2)}")
    print("\nExpected Results:")
    print("  [YES] Real job/recruitment posts")
    print("  [NO] Results, admit cards, answer keys, RTI pages, OMR sheets, notices")
    
    for request_num in range(2):
        print(f"\n\n{'='*80}")
        print(f"REQUEST #{request_num+1}")
        print(f"{'='*80}")
        
        try:
            params = {
                't': int(time.time() * 1000),
                'id': f'test-{request_num+1}-{int(time.time())}'
            }
            
            print(f"Making API request...")
            response = requests.post(API_URL, json=test_data, params=params)
            
            if response.status_code == 200:
                data = response.json()
                
                print(f"\n[OK] Response Status: {response.status_code}")
                print(f"[OK] Fresh: {data.get('fresh', False)}")
                print(f"[OK] Jobs Count: {data.get('count', 0)}")
                print(f"[OK] Server Timestamp: {data.get('server_timestamp')}")
                
                if data.get('count', 0) > 0:
                    print(f"\n[OK] Jobs Found: {data.get('count')}")
                    print("\nJOB DETAILS (first 5):")
                    
                    for idx, job in enumerate(data.get('jobs', [])[:5], 1):
                        title = job.get('title', 'N/A')
                        print(f"\n  Job {idx}: {title[:70]}")
                        print(f"    Source: {job.get('source_name', 'N/A')}")
                        print(f"    Type: {job.get('job_type', 'N/A')}")
                        print(f"    Age: {job.get('age_limit', 'N/A')[:40]}")
                        print(f"    Qualification: {job.get('qualification', 'N/A')[:40]}")
                        print(f"    Last Date: {job.get('last_date', 'N/A')}")
                        
                        # Check if it looks like a real job
                        is_real_job = (
                            'recruitment' in title.lower() or
                            'vacancy' in title.lower() or
                            'advertisement' in title.lower() or
                            'apply' in title.lower() or
                            'exam' in title.lower() or
                            'selection' in title.lower() or
                            'notification' in title.lower()
                        )
                        
                        is_non_job = (
                            'result' in title.lower() or
                            'answer key' in title.lower() or
                            'admit card' in title.lower() or
                            'omr' in title.lower() or
                            'rti' in title.lower() or
                            'syllabus' in title.lower() or
                            'corrigendum' in title.lower()
                        )
                        
                        if is_real_job:
                            print(f"    [PASS] Real job posting detected")
                        elif is_non_job:
                            print(f"    [FAIL] Non-job content detected!")
                        else:
                            print(f"    [INFO] Job type needs verification")
                else:
                    print(f"\n[INFO] No jobs found (this may be normal)")
            else:
                print(f"[ERROR] Status {response.status_code}")
                print(f"   Response: {response.text[:200]}")
        
        except Exception as e:
            print(f"[ERROR] Exception: {str(e)}")
        
        if request_num < 1:
            print("\nWaiting 2 seconds before next request...")
            time.sleep(2)
    
    print(f"\n\n{'='*80}")
    print("FILTERING VERIFICATION COMPLETE")
    print(f"{'='*80}\n")


if __name__ == "__main__":
    test_job_filtering()
