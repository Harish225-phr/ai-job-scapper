#!/usr/bin/env python3
"""Quick API test script"""

import requests
import json

data = {
    'age': 25,
    'qualification': 'Graduate',
    'state': 'Maharashtra',
    'category': 'General'
}

response = requests.post('http://localhost:5000/api/search-jobs', json=data)
jobs = response.json()

print(f'\n✅ Total Jobs Found: {jobs.get("count")}')
print(f'✅ Success: {jobs.get("success")}')

if jobs.get('jobs'):
    job = jobs['jobs'][0]
    print(f'\n📌 First Job Details:')
    print(f'   Title: {job.get("title")}')
    print(f'   Salary: {job.get("salary", "N/A")}')
    print(f'   Vacancies: {job.get("vacancies", "N/A")}')
    print(f'   Last Date: {job.get("last_date")}')
    print(f'   Days Until Deadline: {job.get("days_until_deadline", "N/A")}')
    print(f'   Countdown: {job.get("countdown_text", "N/A")}')
    print(f'   Department: {job.get("department", "N/A")}')
    print(f'   Description: {job.get("description", "N/A")[:100]}...')
    print(f'\n✅ Job has details: salary={bool(job.get("salary"))}, vacancies={bool(job.get("vacancies"))}, description={bool(job.get("description"))}')
else:
    print('❌ No jobs returned')
