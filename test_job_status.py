"""
Test the Job Status System with Enhanced Content Analysis
Verify that the get_job_status() function works with both date + content
"""

from scraper import GovJobScraper
from datetime import datetime, timedelta

# Create scraper instance
scraper = GovJobScraper()

# Test cases for different dates
print("\n" + "="*80)
print("JOB STATUS SYSTEM - ENHANCED LOGIC TEST CASES")
print("="*80 + "\n")

# Test 1: Future date + no content
future_date = (datetime.now() + timedelta(days=15)).strftime("%d %B %Y")
status1 = scraper.get_job_status(future_date, "")
print(f"✅ Test 1: Future date ({future_date}) + no content")
print(f"   Status: {status1}")
print(f"   Expected: Form Open")
print(f"   Result: {'PASS ✓' if status1 == 'Form Open' else 'FAIL ✗'}\n")

# Test 2: Empty date + "apply online" in content
status2 = scraper.get_job_status("Check official notification", "UPSC Recruitment 2026 - Apply Online Now")
print(f"✅ Test 2: No date but 'apply online' in content")
print(f"   Status: {status2}")
print(f"   Expected: Form Open (strong signal detected)")
print(f"   Result: {'PASS ✓' if status2 == 'Form Open' else 'FAIL ✗'}\n")

# Test 3: Empty date + "registration open"
status3 = scraper.get_job_status("", "SSC CGL 2026 - Registration Open")
print(f"✅ Test 3: No date but 'registration open' in content")
print(f"   Status: {status3}")
print(f"   Expected: Form Open (strong signal detected)")
print(f"   Result: {'PASS ✓' if status3 == 'Form Open' else 'FAIL ✗'}\n")

# Test 4: No date + "notification released"
status4 = scraper.get_job_status("Check official notification", "IBPS PO Notification Released - Apply Soon")
print(f"✅ Test 4: No date but 'notification released' in content")
print(f"   Status: {status4}")
print(f"   Expected: Coming Soon")
print(f"   Result: {'PASS ✓' if status4 == 'Coming Soon' else 'FAIL ✗'}\n")

# Test 5: Past date → Closed
past_date = (datetime.now() - timedelta(days=5)).strftime("%d %B %Y")
status5 = scraper.get_job_status(past_date, "Some job description")
print(f"✅ Test 5: Past date ({past_date})")
print(f"   Status: {status5}")
print(f"   Expected: Closed")
print(f"   Result: {'PASS ✓' if status5 == 'Closed' else 'FAIL ✗'}\n")

# Test 6: Today's date → Form Open
today = datetime.now().strftime("%d %B %Y")
status6 = scraper.get_job_status(today, "Job posting")
print(f"✅ Test 6: Today's date ({today})")
print(f"   Status: {status6}")
print(f"   Expected: Form Open")
print(f"   Result: {'PASS ✓' if status6 == 'Form Open' else 'FAIL ✗'}\n")

# Test 7: "apply online" overrides past date (real world scenario)
old_date = (datetime.now() - timedelta(days=10)).strftime("%d %B %Y")
status7 = scraper.get_job_status(old_date, "Bank Recruitment - Apply Online Today!")
print(f"✅ Test 7: Past date but 'apply online' in content (strong signal)")
print(f"   Date: {old_date}, Content: 'Apply Online Today'")
print(f"   Status: {status7}")
print(f"   Expected: Form Open (content signal takes precedence)")
print(f"   Result: {'PASS ✓' if status7 == 'Form Open' else 'FAIL ✗'}\n")

# Test 8: No date + no strong signals
status8 = scraper.get_job_status("", "Some generic job description")
print(f"✅ Test 8: No date + no strong signals")
print(f"   Status: {status8}")
print(f"   Expected: Coming Soon (safe default)")
print(f"   Result: {'PASS ✓' if status8 == 'Coming Soon' else 'FAIL ✗'}\n")

# Test 9: "online form" signal
status9 = scraper.get_job_status("Check official", "Railway Recruitment - Online Form Available")
print(f"✅ Test 9: No date but 'online form' in content")
print(f"   Status: {status9}")
print(f"   Expected: Form Open (online form signal)")
print(f"   Result: {'PASS ✓' if status9 == 'Form Open' else 'FAIL ✗'}\n")

# Test 10: "online application" signal
status10 = scraper.get_job_status("", "GATE 2026 - Online Application Ongoing")
print(f"✅ Test 10: No date but 'online application' in content")
print(f"   Status: {status10}")
print(f"   Expected: Form Open (online application signal)")
print(f"   Result: {'PASS ✓' if status10 == 'Form Open' else 'FAIL ✗'}\n")

print("="*80)
print("✅ ALL TESTS COMPLETED")
print("="*80 + "\n")
print("📊 Summary:")
print("✓ Content-based detection: Apply Online, Registration Open, Online Form/Application")
print("✓ Date-based detection: Compare deadline with today")
print("✓ Safe defaults: Coming Soon for unclear situations")
print("✓ Smart priority: Content signals take precedence for better accuracy")

