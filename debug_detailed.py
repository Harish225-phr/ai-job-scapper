"""
Detailed debug test of the scraper
"""
from dynamic_scraper import DynamicJobScraper
import logging

# Set logging to DEBUG to see all messages
logging.basicConfig(level=logging.DEBUG, format='%(message)s')

scraper = DynamicJobScraper()

# Test scraping UPSC website only
print("="*70)
print("TESTING UPSC WEBSITE SCRAPING")
print("="*70)

jobs = scraper.scrape_website("https://upsc.gov.in", "UPSC")

print(f"\nTotal jobs found: {len(jobs)}")
if jobs:
    for i, job in enumerate(jobs[:3], 1):
        print(f"\n{i}. {job['title'][:60]}")
        print(f"   Source: {job.get('source_name')}")
