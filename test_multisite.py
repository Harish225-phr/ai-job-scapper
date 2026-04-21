#!/usr/bin/env python3
"""Test multi-site scraper"""

from scraper import MultiSiteScraper, search_government_jobs
import json

print("\n" + "="*70)
print("TESTING MULTI-SITE SCRAPER")
print("="*70)

# Test 1: Direct multi-site scraper
print("\n🌐 DIRECT MULTI-SITE SCRAPER TEST:")
scraper = MultiSiteScraper()
scraped_jobs = scraper.scrape_all_sources()
print(f"✅ Total jobs scraped: {len(scraped_jobs)}")

if scraped_jobs:
    print(f"\nFirst scraped job:")
    job = scraped_jobs[0]
    print(f"  Title: {job.get('title')}")
    print(f"  Source: {job.get('source')}")
    print(f"  Apply Link: {job.get('apply_link')[:50]}...")

# Test 2: Full search with both predefined and scraped
print("\n\n🔍 FULL SEARCH TEST (Predefined + Scraped):")
user_data = {
    'age': 25,
    'qualification': 'Graduate',
    'state': 'Maharashtra',
    'category': 'General'
}

jobs = search_government_jobs(user_data)
print(f"\n✅ Total jobs found: {len(jobs)}")

for i, job in enumerate(jobs[:3], 1):
    print(f"\n Job {i}:")
    print(f"  Title: {job.get('title')}")
    print(f"  Source: {job.get('source')}")
    print(f"  Countdown: {job.get('countdown_text')}")
    print(f"  Scraped From: {job.get('scraped_from', 'Predefined')}")

print("\n" + "="*70)
