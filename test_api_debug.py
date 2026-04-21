#!/usr/bin/env python3
"""
Debug API - Check what's happening with job filtering
"""

from scraper import search_government_jobs
import json
import time

def test_search():
    """Test search_government_jobs directly"""
    
    user_data = {
        "age": 25,
        "qualification": "Graduate",
        "state": "Maharashtra", 
        "category": "General"
    }
    
    print("=" * 70)
    print("DIRECT SEARCH TEST - BYPASSING FLASK")
    print("=" * 70)
    print(f"\nUser Data: {json.dumps(user_data, indent=2)}")
    print("\n" + "-" * 70)
    print("Running search_government_jobs() directly...")
    print("-" * 70 + "\n")
    
    start_time = time.time()
    
    try:
        jobs = search_government_jobs(user_data)
        elapsed_time = time.time() - start_time
        
        print(f"\n{'=' * 70}")
        print(f"✅ Search completed in {elapsed_time:.2f}s")
        print(f"Total jobs found: {len(jobs)}")
        print("=" * 70)
        
        if jobs:
            print(f"\n📋 First 10 Jobs:")
            for idx, job in enumerate(jobs[:10], 1):
                print(f"\n{idx}. {job['title'][:60]}")
                print(f"   Source: {job.get('source', 'N/A')}")
                print(f"   Scraped From: {job.get('scraped_from', job.get('source_name', 'N/A'))}")
                print(f"   Countdown: {job.get('countdown_text', 'N/A')}")
                print(f"   Apply: {job.get('apply_link', 'N/A')[:50]}...")
        else:
            print("\n⚠️ No jobs found!")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_search()
