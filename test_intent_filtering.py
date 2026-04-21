#!/usr/bin/env python3
"""
Test Suite for Intent-Based Job Filtering
==========================================

Tests the new intent-based filtering system that validates:
1. Job intent signals in content
2. Apply link availability
3. Generic title detection
4. Real job validation
5. Complete job posting validation
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dynamic_scraper import DynamicJobScraper

def test_has_job_intent():
    """Test: has_job_intent() - Detect clear job hiring intent"""
    print("\n" + "=" * 80)
    print("TEST 1: has_job_intent() - Detect Job Hiring Intent")
    print("=" * 80)
    
    scraper = DynamicJobScraper()
    
    test_cases = [
        # (content, expected_result, description)
        (
            "Recruitment for 50 posts of Senior Engineer. Number of posts: 50. Applications are invited.",
            True,
            "Strong recruitment with clear intent signals"
        ),
        (
            "Vacancy for 100 Engineers. Apply online for this position.",
            True,
            "Vacancy with apply online signal"
        ),
        (
            "Advertisement No. 2026-05: Open positions for Engineering roles. Online application form available.",
            True,
            "Advertisement with open positions"
        ),
        (
            "Results of SSC Examination 2026. Check your results here.",
            False,
            "Results page - no job intent"
        ),
        (
            "Cause List for High Court. Case numbers and dates.",
            False,
            "Court cause list - no job intent"
        ),
        (
            "Guidelines for applying. Rules and procedures.",
            False,
            "Generic guidelines - no job intent"
        ),
        (
            "Click here to view information.",
            False,
            "Generic page - no job intent"
        ),
    ]
    
    passed = 0
    failed = 0
    
    for content, expected, description in test_cases:
        result = scraper.has_job_intent(content)
        status = "[PASS]" if result == expected else "[FAIL]"
        if result == expected:
            passed += 1
        else:
            failed += 1
        print(f"{status} | {description}")
        print(f"       Content: {content[:60]}...")
        print(f"       Expected: {expected}, Got: {result}")
    
    print(f"\nResult: {passed}/{passed + failed} tests passed")
    return failed == 0

def test_has_apply_link():
    """Test: has_apply_link() - Detect apply button/link"""
    print("\n" + "=" * 80)
    print("TEST 2: has_apply_link() - Detect Apply Links/Buttons")
    print("=" * 80)
    
    scraper = DynamicJobScraper()
    
    test_cases = [
        # (content, expected_result, description)
        (
            "Click the Apply button below to submit your application.",
            True,
            "Has explicit 'Apply' button"
        ),
        (
            "Online application form is available. Click here to fill the form.",
            True,
            "Has 'Online application' phrase"
        ),
        (
            "Apply online for this position using the portal.",
            True,
            "Has 'Apply online' phrase"
        ),
        (
            "Submit your documents through the registration portal.",
            True,
            "Has 'Submit' and 'registration' phrases"
        ),
        (
            "Click the form link to download the application.",
            True,
            "Has 'form' word"
        ),
        (
            "Results of the examination. Check your marks here.",
            False,
            "Results page - no apply link"
        ),
        (
            "Guidelines and instructions for the exam.",
            False,
            "Guidelines page - no apply link"
        ),
        (
            "Notification published. Check details above.",
            False,
            "Notification without apply mechanism"
        ),
    ]
    
    passed = 0
    failed = 0
    
    for content, expected, description in test_cases:
        result = scraper.has_apply_link(content)
        status = "[PASS]" if result == expected else "[FAIL]"
        if result == expected:
            passed += 1
        else:
            failed += 1
        print(f"{status} | {description}")
        print(f"       Content: {content[:60]}...")
        print(f"       Expected: {expected}, Got: {result}")
    
    print(f"\nResult: {passed}/{passed + failed} tests passed")
    return failed == 0

def test_is_generic_title():
    """Test: is_generic_title() - Detect generic/vague titles"""
    print("\n" + "=" * 80)
    print("TEST 3: is_generic_title() - Detect Generic Titles")
    print("=" * 80)
    
    scraper = DynamicJobScraper()
    
    test_cases = [
        # (title, expected_generic, description)
        ("Apply Online", True, "Too generic"),
        ("Apply for Job", True, "Too vague"),
        ("Online Recruitment Application", True, "Too generic"),
        ("Click here", True, "Not a job title"),
        ("Recruitment for 50 Posts", False, "Specific job title"),
        ("Vacancy for Engineers in Government", False, "Specific title"),
        ("SSC Recruitment 2026", False, "Specific with year"),
        ("Job", True, "Too short"),
        ("Job Application", True, "Generic application page"),
        ("Direct Recruitment - Senior Scientist", False, "Specific role"),
    ]
    
    passed = 0
    failed = 0
    
    for title, expected_generic, description in test_cases:
        result = scraper.is_generic_title(title)
        status = "[PASS]" if result == expected_generic else "[FAIL]"
        if result == expected_generic:
            passed += 1
        else:
            failed += 1
        print(f"{status} | {description}")
        print(f"       Title: '{title}'")
        print(f"       Expected generic: {expected_generic}, Got: {result}")
    
    print(f"\nResult: {passed}/{passed + failed} tests passed")
    return failed == 0

def test_is_real_job():
    """Test: is_real_job() - Complete real job validation"""
    print("\n" + "=" * 80)
    print("TEST 4: is_real_job() - Complete Real Job Validation")
    print("=" * 80)
    
    scraper = DynamicJobScraper()
    
    test_cases = [
        # (title, content, expected, description)
        (
            "Recruitment for 50 Engineer Posts",
            "Recruitment for 50 posts of Senior Engineer. Apply online at the portal. Number of posts: 50.",
            True,
            "Real recruitment with all signals"
        ),
        (
            "Vacancy for Senior Engineer",
            "Vacancy for 25 positions. Online application form available. Click apply button.",
            True,
            "Real vacancy with apply link"
        ),
        (
            "SSC Recruitment 2026",
            "Advertisement No. 2026-01: Recruitment for 100 posts. Applications are invited. Apply online.",
            True,
            "Real SSC recruitment"
        ),
        (
            "Apply Online",
            "Click here to apply for jobs.",
            False,
            "Generic title + no intent"
        ),
        (
            "Results of Exam",
            "Results of SSC Examination 2026. Check your marks and download admit card.",
            False,
            "Results page - no intent"
        ),
        (
            "Recruitment for 50 Posts",
            "Recruitment for 50 posts announced. Check details above.",
            False,
            "Good title but no apply link in content"
        ),
        (
            "Job Application",
            "Online recruitment application form.",
            False,
            "Generic title even with apply-like content"
        ),
        (
            "Admit Card Download",
            "Download your admit card. Apply online link below.",
            False,
            "Reject keyword in title overrides intent"
        ),
    ]
    
    passed = 0
    failed = 0
    
    for title, content, expected, description in test_cases:
        result = scraper.is_real_job(title, content)
        status = "[PASS]" if result == expected else "[FAIL]"
        if result == expected:
            passed += 1
        else:
            failed += 1
        print(f"{status} | {description}")
        print(f"       Title: {title[:50]}...")
        print(f"       Content: {content[:60]}...")
        print(f"       Expected: {expected}, Got: {result}")
    
    print(f"\nResult: {passed}/{passed + failed} tests passed")
    return failed == 0

def test_validates_job_intent():
    """Test: validates_job_intent() - Complete job dict validation"""
    print("\n" + "=" * 80)
    print("TEST 5: validates_job_intent() - Complete Job Validation")
    print("=" * 80)
    
    scraper = DynamicJobScraper()
    
    test_cases = [
        # (job_dict, expected, description)
        (
            {
                'title': 'Recruitment for 50 Posts',
                'content': 'Recruitment for 50 posts. Apply online at the portal.',
                'apply_link': 'https://example.com/apply'
            },
            True,
            "Valid job with all fields"
        ),
        (
            {
                'title': 'Vacancy for Engineers',
                'content': 'Vacancy for 25 Engineers. Online application form available.',
                'apply_link': 'https://example.com/apply'
            },
            True,
            "Valid vacancy posting"
        ),
        (
            {
                'title': 'Results of Exam',
                'content': 'Results published. Check your marks.',
                'apply_link': 'https://example.com'
            },
            False,
            "Results page - reject keyword"
        ),
        (
            {
                'title': 'Apply Online',
                'content': 'Generic apply form.',
                'apply_link': 'https://example.com'
            },
            False,
            "Generic title - too vague"
        ),
        (
            {
                'title': 'Recruitment for 50 Posts',
                'content': '',
                'apply_link': 'https://example.com'
            },
            True,
            "No content but valid title and link"
        ),
        (
            {
                'title': 'Job Advertisement',
                'content': 'Results of examination.',
                'apply_link': ''
            },
            False,
            "No apply link - critical"
        ),
        (
            {
                'title': 'SSC Recruitment',
                'content': 'Guidelines for application process.',
                'apply_link': 'https://example.com'
            },
            False,
            "Content lacks job intent"
        ),
        (
            {
                'title': 'Recruitment for Engineers',
                'content': 'Recruitment for 100 Engineer posts. Apply online.',
                'apply_link': 'https://example.com'
            },
            True,
            "Valid with clear intent signals"
        ),
    ]
    
    passed = 0
    failed = 0
    
    for job_dict, expected, description in test_cases:
        result = scraper.validates_job_intent(job_dict)
        status = "[PASS]" if result == expected else "[FAIL]"
        if result == expected:
            passed += 1
        else:
            failed += 1
        print(f"{status} | {description}")
        print(f"       Title: {job_dict.get('title', '')[:50]}")
        print(f"       Has content: {bool(job_dict.get('content', ''))}")
        print(f"       Has apply link: {bool(job_dict.get('apply_link', ''))}")
        print(f"       Expected: {expected}, Got: {result}")
    
    print(f"\nResult: {passed}/{passed + failed} tests passed")
    return failed == 0

def run_all_tests():
    """Run all test suites"""
    print("\n" + "=" * 80)
    print("INTENT-BASED JOB FILTERING - TEST SUITE")
    print("=" * 80)
    
    test_results = []
    
    # Run all tests
    test_results.append(("has_job_intent()", test_has_job_intent()))
    test_results.append(("has_apply_link()", test_has_apply_link()))
    test_results.append(("is_generic_title()", test_is_generic_title()))
    test_results.append(("is_real_job()", test_is_real_job()))
    test_results.append(("validates_job_intent()", test_validates_job_intent()))
    
    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    all_passed = True
    for test_name, result in test_results:
        status = "[PASSED]" if result else "[FAILED]"
        print(f"{status} | {test_name}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 80)
    if all_passed:
        print("SUCCESS: ALL TESTS PASSED! Intent-based filtering is working correctly.")
    else:
        print("WARNING: Some tests failed. Review the output above.")
    print("=" * 80)
    
    return all_passed

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
