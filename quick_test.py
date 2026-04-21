import requests
import json
import time

data = {
    'age': 25,
    'qualification': 'Graduate',
    'state': 'Maharashtra',
    'category': 'General'
}

print('Making quick API test...')
start = time.time()

try:
    response = requests.post(
        'http://localhost:5000/api/search-jobs',
        json=data,
        timeout=60
    )
    elapsed = time.time() - start
    
    result = response.json()
    print(f'\nTime taken: {elapsed:.1f} seconds')
    print(f'Status: {response.status_code}')
    print(f'Jobs found: {result.get("count", 0)}')
    print(f'Fresh: {result.get("fresh", False)}')
    
    if result.get('jobs'):
        print(f'\nFirst job: {result["jobs"][0]["title"][:70]}')
    else:
        print(f'\nMessage: {result.get("message")}')
        
except requests.exceptions.Timeout:
    print(f'\n[TIMEOUT] Request timed out after 60 seconds')
except Exception as e:
    print(f'\n[ERROR] {e}')
