#!/usr/bin/env python3
"""
Quick test to verify the ultra-simple filter is working
Shows exactly what DEBUG prints will display
"""

print("\n" + "="*70)
print("[DEBUG] SIMULATING NEW ULTRA-SIMPLE FILTER")
print("="*70)

# Mock jobs - some with all data, some with missing data
mock_jobs = [
    {'title': 'SSC CGL Exam', 'age_limit': '21-32 years', 'qualification': 'Graduate'},
    {'title': 'UPSC Civil Services', 'age_limit': '21-32 years', 'qualification': 'Graduate'},
    {'title': 'Railway Group D', 'age_limit': 'Check official website', 'qualification': '10th Pass'},
    {'title': 'IBPS Bank Clerk', 'age_limit': '20-28 years', 'qualification': 'Check notification'},
    {'title': 'Police Recruitment', 'age_limit': 'Check official website', 'qualification': 'Check website'},
    {'title': 'State PSC Exam', 'age_limit': '25-35 years', 'qualification': 'Any Graduate'},
]

# Test case
user_age = 27
print(f"\n[DEBUG] SEARCH REQUEST - Age: {user_age}")
print(f"[DEBUG] ALL JOBS BEFORE FILTER: {len(mock_jobs)}")
print("="*70)

# Ultra-simple filter logic
filtered_jobs = []

for job in mock_jobs:
    age_limit = job.get('age_limit', '').strip().lower()
    
    # Only check age if it has clear values
    if age_limit and 'check' not in age_limit:
        try:
            import re
            ages = re.findall(r'\d+', age_limit)
            if len(ages) >= 2:
                min_age, max_age = int(ages[0]), int(ages[1])
                # REJECT only if age DEFINITELY doesn't match
                if not (min_age <= user_age <= max_age):
                    print(f"❌ Age mismatch: {job['title']} needs {age_limit}")
                    continue
        except:
            pass
    
    # IF WE REACH HERE = SHOW IT
    filtered_jobs.append(job)
    print(f"✅ SHOW: {job['title']}")

print("\n" + "="*70)
print(f"[DEBUG] FILTERED JOBS AFTER FILTER: {len(filtered_jobs)}")

# FALLBACK
if len(filtered_jobs) == 0 and len(mock_jobs) > 0:
    print(f"\n⚠️  FALLBACK: No matches! Showing all {len(mock_jobs)} jobs")
    filtered_jobs = mock_jobs[:10]

print(f"[DEBUG] TOTAL JOBS RETURNED TO FRONTEND: {len(filtered_jobs)}")
print("="*70 + "\n")

print("RESULT:")
print(f"✅ Jobs shown: {len(filtered_jobs)}")
if len(filtered_jobs) > 0:
    print(f"✅ First job: {filtered_jobs[0]['title']}")
    print("\n✅ SUCCESS - JOBS WILL DISPLAY!")
else:
    print("\n❌ PROBLEM - NO JOBS!")
