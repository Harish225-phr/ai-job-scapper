"""
Test the strict job filtering to ensure only real recruitment posts are shown
"""

from dynamic_scraper import DynamicJobScraper

# Test the validation function with various inputs
scraper = DynamicJobScraper()

test_cases = [
    # (title, expected_result, reason)
    ("Recruitment for 50 Posts - SSC", True, "Contains 'recruitment'"),
    ("Vacancy for 100 Engineers - Civil Services", True, "Contains 'vacancy'"),
    ("Advertisement for Engineering Positions", True, "Contains 'advertisement for'"),
    ("Direct Recruitment - Police Constable", True, "Contains 'direct recruitment'"),
    ("Results of SSC Examination 2026", False, "Contains 'result'"),
    ("Answer Key - CDS Exam", False, "Contains 'answer key'"),
    ("Admit Card Download - UPSC", False, "Contains 'admit card'"),
    ("RTI Guidelines - Government Rules", False, "Contains 'RTI'"),
    ("Syllabus for Civil Services Exam", False, "Contains 'syllabus'"),
    ("Consumer Commission Notice", False, "Contains 'consumer'"),
    ("Minutes of Meeting - Department", False, "Contains 'minutes'"),
    ("Cause List - High Court", False, "Contains 'cause list'"),
    ("Application Form - Not Job", False, "Contains 'form'"),
    ("Commission", False, "Too generic"),
    ("Department Information", False, "Too generic"),
]

print("=" * 80)
print("TESTING STRICT JOB FILTERING")
print("=" * 80)

passed = 0
failed = 0

for title, expected, reason in test_cases:
    result = scraper.is_valid_job_title(title)
    status = "PASS" if result == expected else "FAIL"
    
    if status == "PASS":
        passed += 1
        symbol = "[OK]"
    else:
        failed += 1
        symbol = "[FAIL]"
    
    print(f"{symbol} {title[:50]:<50} | Expected: {str(expected):<5} | Got: {str(result):<5} | {reason}")

print("=" * 80)
print(f"Results: {passed} passed, {failed} failed out of {len(test_cases)} tests")
print("=" * 80)

if failed == 0:
    print("\n✅ All tests passed! Strict filtering is working correctly.\n")
else:
    print(f"\n⚠️ {failed} test(s) failed. Review filtering logic.\n")
