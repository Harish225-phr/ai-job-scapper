#!/usr/bin/env python3
"""
INTENT-BASED FILTERING - QUICK REFERENCE
=========================================

Summary of all intent-based job filtering methods and their usage.
"""

# ============================================================================
# NEW METHODS IN DynamicJobScraper CLASS
# ============================================================================

"""
1. has_job_intent(text: str) -> bool
   =====================================
   
   Check if text has CLEAR JOB HIRING INTENT
   
   Purpose: Detect explicit signals that this is a real recruitment post
   
   Returns:
     True  - Text has job intent signals (recruitment, vacancy, applications, etc.)
     False - No clear job intent found
   
   Usage:
     result = scraper.has_job_intent("Recruitment for 50 posts. Apply online.")
     # True
   
   Signals Checked:
     - "recruitment", "vacancy", "apply online"
     - "number of posts", "advertisement no"
     - "applications are invited", "online application form"
     - "open positions", "hiring", "job opening", etc.


2. has_apply_link(content: str) -> bool
   ======================================
   
   Check if content has APPLY BUTTON or LINK
   
   Purpose: Verify there's a clear way to apply
   
   Returns:
     True  - Apply mechanism found (button, form, portal, etc.)
     False - No apply mechanism found
   
   Usage:
     result = scraper.has_apply_link("Click Apply button. Online form here.")
     # True
   
   Patterns Checked:
     - r'apply'
     - r'online application'
     - r'apply online'
     - r'submit'
     - r'registration'
     - r'form'


3. is_generic_title(title: str) -> bool
   =====================================
   
   Check if title is TOO GENERIC or VAGUE
   
   Purpose: Reject titles that don't specify actual position
   
   Returns:
     True  - Title is too generic (reject it)
     False - Title is specific (accept it)
   
   Usage:
     result = scraper.is_generic_title("Apply Online")
     # True (generic - reject)
     
     result = scraper.is_generic_title("Recruitment for 50 Posts")
     # False (specific - accept)
   
   Rules:
     - Length < 10 chars = generic
     - Exact match to "Apply Online", "Job Application", etc = generic


4. is_real_job(title: str, content: str) -> bool
   ==============================================
   
   COMPREHENSIVE VALIDATION - Check BOTH title AND content
   
   Purpose: Ensure this is a REAL recruitment post, not irrelevant page
   
   Returns:
     True  - Real recruitment job posting
     False - Not a real job or missing critical elements
   
   Usage:
     title = "Recruitment for 50 Posts"
     content = "Recruitment for 50 posts. Apply online at portal."
     result = scraper.is_real_job(title, content)
     # True
   
   Checks (ALL must pass):
     1. Title is not generic
     2. Title has job keywords
     3. Content has job intent signals
     4. Content has apply mechanism


5. validates_job_intent(job_data: Dict) -> bool
   ============================================
   
   FINAL VALIDATION - Check complete job dictionary
   
   Purpose: Validate job has all required fields and intent signals
   
   Returns:
     True  - Job is valid and real
     False - Job missing critical fields or intent
   
   Usage:
     job = {
         'title': 'Recruitment for 50 Posts',
         'content': 'Recruitment for 50 posts. Apply online.',
         'apply_link': 'https://example.com'
     }
     result = scraper.validates_job_intent(job)
     # True
   
   Validates:
     - Title > 5 chars, not generic
     - apply_link is present (MANDATORY)
     - If content present, must have job intent
     - If content present, must have apply link

"""

# ============================================================================
# REJECTION KEYWORDS (HARD REJECT)
# ============================================================================

REJECT_KEYWORDS = [
    "result",              # Results of exams
    "rejected",            # Rejection notices
    "rejection",
    "answer key",          # Answer keys
    "admit card",          # Admit cards
    "announcement",        # Generic announcements
    "notice",              # General notices
    "circular",            # Official circulars
    "guidelines",          # Application guidelines
    "instruction",         # Instructions
    "syllabus",            # Exam syllabus
    "exam pattern",        # Exam patterns
    "press release",       # Press releases
    "cause list",          # Court cause lists
    "pdf",                 # Generic PDFs
    "ora",                 # Court related
    "apply online portal", # Portal login
    "login",               # Login pages
    "registration",        # Registration pages
]

# ============================================================================
# JOB INTENT SIGNALS (MUST HAVE AT LEAST ONE)
# ============================================================================

JOB_INTENT_SIGNALS = [
    "recruitment",              # Standard recruitment
    "vacancy",                  # Job vacancy
    "apply online",             # Online application
    "number of posts",          # Posts count
    "advertisement no",         # Advertisement number
    "applications are invited", # Formal application call
    "online application form",  # Application form
    "open positions",           # Open jobs
    "positions available",      # Available positions
    "hiring",                   # Active hiring
    "recruiting",               # Recruitment in progress
    "job opening",              # New job opening
    "posts available",          # Available posts
    "accepting applications",   # Application acceptance
]

# ============================================================================
# APPLY PATTERNS (MUST FIND AT LEAST ONE)
# ============================================================================

APPLY_PATTERNS = [
    r'apply',
    r'online application',
    r'apply online',
    r'submit',
    r'registration',
    r'form',
]

# ============================================================================
# GENERIC TITLES TO REJECT
# ============================================================================

GENERIC_TITLES = [
    "apply online",
    "apply for job",
    "online recruitment application",
    "click here",
    "click here to apply",
    "apply now",
    "job application",
    "recruitment application",
    "application form",
    "online form",
]

# ============================================================================
# QUICK VALIDATION EXAMPLES
# ============================================================================

# EXAMPLE 1: Real Recruitment Post
print("EXAMPLE 1: Real Recruitment")
print("-" * 50)
title_1 = "Recruitment for 50 Posts - SSC"
content_1 = """
Recruitment for 50 posts of Senior Engineer.
Number of posts: 50
Applications are invited for this position.
Apply online at the official portal.
"""
# All checks will pass:
# - Title is specific (not generic)
# - Title contains "Recruitment"
# - Content has "Recruitment", "posts", "Apply online"
# - Content has "apply" pattern
print(f"Title: {title_1}")
print(f"Result: ACCEPTED (all intent signals present)")

print("\n")

# EXAMPLE 2: Results Page (Should be Rejected)
print("EXAMPLE 2: Results Page")
print("-" * 50)
title_2 = "Results of SSC Examination 2026"
content_2 = """
Results of SSC Examination 2026 have been published.
Check your results here.
Download your admit card.
"""
# Checks will fail:
# - Title contains "result" (REJECT_KEYWORD)
# - Content has no job intent signals
# - Content has no apply mechanism
print(f"Title: {title_2}")
print(f"Result: REJECTED (no job intent)")

print("\n")

# EXAMPLE 3: Generic Title (Should be Rejected)
print("EXAMPLE 3: Generic Title")
print("-" * 50)
title_3 = "Apply Online"
content_3 = """
Fill out the application form online.
"""
# Checks will fail:
# - Title is "Apply Online" (in GENERIC_TITLES)
# - Title is < 10 chars
# - No clear job intent in title
print(f"Title: {title_3}")
print(f"Result: REJECTED (too generic)")

print("\n")

# EXAMPLE 4: Missing Apply Link (Should be Rejected)
print("EXAMPLE 4: Missing Apply Link")
print("-" * 50)
title_4 = "Recruitment for 100 Posts"
content_4 = """
Recruitment for 100 posts announced.
Check the official notification above.
"""
# Checks will fail:
# - Title is good (has "recruitment")
# - Content has intent signal ("recruitment")
# - BUT content has NO apply mechanism
print(f"Title: {title_4}")
print(f"Result: REJECTED (no apply link found)")

# ============================================================================
# VALIDATION FLOWCHART
# ============================================================================

"""
Title/Content Arrives
    |
    v
[1] is_valid_job_title() checks:
    - Contains REJECT_KEYWORDS? -> REJECT
    - Contains JOB_KEYWORDS? -> CONTINUE
    - Contains 'recruitment' or 'vacancy'? -> CONTINUE
    - Result: Valid or Invalid
    |
    v (if invalid, REJECT)
[2] is_generic_title() checks:
    - Is it in GENERIC_TITLES list? -> REJECT
    - Length < 10 chars? -> REJECT
    - Result: Generic or Specific
    |
    v (if generic, REJECT)
[3] has_job_intent(content) checks:
    - Has recruitment/vacancy/apply/posts signals? -> CONTINUE
    - Result: Has Intent or No Intent
    |
    v (if no intent, REJECT)
[4] has_apply_link(content) checks:
    - Has apply/form/submit/registration? -> CONTINUE
    - Result: Has Link or No Link
    |
    v (if no link, REJECT)
[5] ACCEPT as real job posting!
    |
    v
[6] Age/Qualification checks
    |
    v
[7] Return in final results
"""

# ============================================================================
# TESTING
# ============================================================================

"""
Run comprehensive test suite:

  cd d:\Python\ai-govjobs-scapper
  .\venv\Scripts\python test_intent_filtering.py

Expected output:
  TEST 1: has_job_intent()        [7/7 PASSED]
  TEST 2: has_apply_link()        [8/8 PASSED]
  TEST 3: is_generic_title()      [10/10 PASSED]
  TEST 4: is_real_job()           [8/8 PASSED]
  TEST 5: validates_job_intent()  [8/8 PASSED]
  
  SUCCESS: ALL TESTS PASSED!
"""

# ============================================================================
# DEBUGGING
# ============================================================================

"""
Enable debug logging:

  import logging
  logging.basicConfig(level=logging.DEBUG)
  
  scraper = DynamicJobScraper()
  result = scraper.is_real_job(title, content)
  
  # Will print debug info:
  # [INTENT] Found signal: 'recruitment'
  # [APPLY] Found apply pattern: 'apply'
  # [ACCEPT] Real job posting confirmed

Test a specific title:

  scraper = DynamicJobScraper()
  title = "Your test title"
  
  print(f"Generic? {scraper.is_generic_title(title)}")
  print(f"Valid job? {scraper.is_valid_job_title(title)}")
  print(f"Job intent in '{title}'? ")
  # (Would need content to check this)
"""

# ============================================================================
# SUMMARY
# ============================================================================

print("\n" + "=" * 60)
print("INTENT-BASED FILTERING SUMMARY")
print("=" * 60)
print("""
System validates BOTH title and content for real job postings:

✓ Title must be specific (not generic)
✓ Content must have job intent signals
✓ Content must have apply mechanism  
✓ No reject keywords in title
✓ Apply link must be present

Result: Only real government recruitment jobs are shown!

Test file: test_intent_filtering.py
Documentation: INTENT_FILTERING_COMPLETE.md
Implementation: dynamic_scraper.py (5 new methods)
""")
print("=" * 60)
