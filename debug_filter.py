import sys

# Force reload of module
if 'dynamic_scraper' in sys.modules:
    del sys.modules['dynamic_scraper']

from dynamic_scraper import DynamicJobScraper, JOB_KEYWORDS

print(f"JOB_KEYWORDS: {JOB_KEYWORDS}")
print()

scraper = DynamicJobScraper()

title = "Advertisement for Engineering Positions"
title_lower = title.lower()

print(f"Title: {title}")
print(f"Title lower: {title_lower}")
print()

# Check each step
print("Step 1: Check REJECT_KEYWORDS...")
from dynamic_scraper import REJECT_KEYWORDS
rejected = False
for keyword in REJECT_KEYWORDS:
    if keyword in title_lower:
        print(f"  REJECTED by: '{keyword}'")
        rejected = True
        break
if not rejected:
    print("  PASS - No reject keywords found")
print()

print("Step 2: Check GENERIC_REJECT...")
from dynamic_scraper import GENERIC_REJECT
generic_rejected = False
for word in GENERIC_REJECT:
    if title_lower == word or title_lower.startswith(word + " ") or title_lower.endswith(" " + word):
        print(f"  REJECTED by: '{word}'")
        generic_rejected = True
        break
if not generic_rejected:
    print("  PASS - No generic reject words found")
print()

print("Step 3: Check JOB_KEYWORDS...")
has_job_keyword = any(kw in title_lower for kw in JOB_KEYWORDS)
print(f"  Has job keyword: {has_job_keyword}")
if has_job_keyword:
    print("  PASS - Contains job keyword")
else:
    print("  FAIL - No job keywords found")
print()

print("Step 4: Check mandatory keywords...")
has_mandatory = "recruitment" in title_lower or "vacancy" in title_lower
print(f"  Has mandatory keyword: {has_mandatory}")
if not has_mandatory:
    print(f"  Title length: {len(title)} (must be > 10)")
    if len(title) > 10:
        print("  PASS - Title is long enough")
    else:
        print("  FAIL - Title too short")
print()

print(f"Final result: {scraper.is_valid_job_title(title)}")
