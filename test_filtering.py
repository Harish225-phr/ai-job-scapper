import requests
import json

data = {
    'age': 25,
    'qualification': 'Graduate',
    'state': 'Maharashtra',
    'category': 'General'
}

print('Testing job filtering...')
response = requests.post('http://localhost:5000/api/search-jobs', json=data)
result = response.json()

print(f'\nJobs found: {result.get("count", 0)}')
if result.get('jobs'):
    print(f'\nFirst 3 jobs:')
    for i, job in enumerate(result['jobs'][:3], 1):
        print(f'\n{i}. {job["title"][:70]}')
        print(f'   Source: {job.get("source_name")}')
        print(f'   Last Date: {job.get("last_date")}')
else:
    print('No jobs returned')
    print(f'\nMessage: {result.get("message")}')
