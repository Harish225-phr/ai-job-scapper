#!/usr/bin/env python3
import sys
import logging
from scraper import search_government_jobs

# Suppress logging for cleaner output
logging.getLogger('scraper').setLevel(logging.CRITICAL)

user_data = {
    "age": 25,
    "qualification": "Graduate",
    "state": "Maharashtra",
    "category": "General"
}

jobs = search_government_jobs(user_data)
print(f"\n✅ TOTAL JOBS FOUND: {len(jobs)}")
print(f"\nBreakdown by source:")

sources = {}
for job in jobs:
    source = job.get('source', 'unknown')
    sources[source] = sources.get(source, 0) + 1
    
for source, count in sorted(sources.items()):
    print(f"  {source}: {count} jobs")

if jobs:
    print(f"\nFirst 5 jobs:")
    for idx, job in enumerate(jobs[:5], 1):
        print(f"{idx}. {job['title'][:50]}")
