"""
Production-Ready Government Job Scraper
Uses ONLY predefined trusted government sources (.gov.in, .nic.in)
Enhanced with smart date extraction from HTML and PDF sources
NOW INCLUDES: Multi-site scraping from official government sources
"""

import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import logging
import requests
from urllib.parse import urljoin
import io
from concurrent.futures import ThreadPoolExecutor, as_completed
from state_sources import get_sources_for_state

try:
    import pdfplumber
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False
    pdfplumber = None

try:
    from bs4 import BeautifulSoup
    BS4_SUPPORT = True
except ImportError:
    BS4_SUPPORT = False
    BeautifulSoup = None

from trusted_sources import TRUSTED_SOURCES

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# =============================================
# SMART DATE EXTRACTION FUNCTIONS
# =============================================

def extract_last_date_from_html(text: str) -> Optional[str]:
    """
    Extract last date to apply from HTML text using smart keyword matching
    
    Args:
        text: HTML/page text content
        
    Returns:
        Formatted date string (e.g., "25 May 2026") or None
    """
    if not text:
        return None
    
    text_lower = text.lower()
    lines = text.split('\n')
    
    # Keywords that signal date proximity
    date_keywords = [
        'last date',
        'closing date',
        'deadline',
        'apply before',
        'application closing',
        'final date',
        'submission deadline',
        'online application till',
        'last date of application',
        'application until'
    ]
    
    # Date patterns to try (in order of preference)
    date_patterns = [
        # DD Month YYYY (e.g., 25 May 2026)
        r'(\d{1,2})\s+(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{4})',
        # DD/MM/YYYY
        r'(\d{1,2})/(\d{1,2})/(\d{4})',
        # DD-MM-YYYY
        r'(\d{1,2})-(\d{1,2})-(\d{4})',
        # Month DD, YYYY
        r'(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{1,2}),?\s+(\d{4})',
    ]
    
    # Look for lines containing date keywords
    for line in lines:
        line_lower = line.lower()
        
        # Check if this line contains a date keyword
        has_keyword = any(kw in line_lower for kw in date_keywords)
        
        if has_keyword:
            # Try to extract date from this line
            for pattern in date_patterns:
                matches = re.finditer(pattern, line, re.IGNORECASE)
                
                for match in matches:
                    try:
                        # Validate and format the extracted date
                        formatted_date = _parse_and_format_date(match.groups(), pattern)
                        if formatted_date:
                            logger.info(f"✅ Extracted date from HTML: {formatted_date}")
                            return formatted_date
                    except Exception as e:
                        logger.debug(f"Date parsing error: {e}")
                        continue
    
    # Try searching entire text for date patterns (not just keyword lines)
    for pattern in date_patterns:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        
        for match in matches:
            try:
                # Validate and format the extracted date
                formatted_date = _parse_and_format_date(match.groups(), pattern)
                if formatted_date:
                    logger.info(f"✅ Extracted date from HTML (no keyword): {formatted_date}")
                    return formatted_date
            except Exception as e:
                logger.debug(f"Date parsing error: {e}")
                continue
    
    return None


def extract_last_date_from_pdf(pdf_url: str, timeout: int = 10) -> Optional[str]:
    """
    Extract last date from PDF notification
    
    Args:
        pdf_url: URL to PDF file
        timeout: Request timeout in seconds
        
    Returns:
        Formatted date string or None
    """
    if not PDF_SUPPORT:
        logger.warning("⚠️ pdfplumber not installed. PDF extraction disabled.")
        return None
    
    if not pdf_url.lower().endswith('.pdf'):
        return None
    
    try:
        logger.info(f"📄 Downloading PDF: {pdf_url[:50]}...")
        
        # Download PDF with timeout
        response = requests.get(pdf_url, timeout=timeout)
        response.raise_for_status()
        
        # Check PDF size (limit to 10MB to avoid memory issues)
        if len(response.content) > 10 * 1024 * 1024:
            logger.warning("⚠️ PDF file too large (>10MB), skipping")
            return None
        
        # Extract text from PDF
        pdf_text = ""
        try:
            with pdfplumber.open(io.BytesIO(response.content)) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        pdf_text += text + "\n"
        except Exception as e:
            logger.warning(f"⚠️ Error reading PDF: {e}")
            return None
        
        if not pdf_text:
            logger.warning("⚠️ No text extracted from PDF")
            return None
        
        logger.info("✅ PDF text extracted, searching for dates...")
        
        # Use same date extraction logic on PDF text
        extracted_date = extract_last_date_from_html(pdf_text)
        
        if extracted_date:
            logger.info(f"✅ Date extracted from PDF: {extracted_date}")
            return extracted_date
        
        return None
        
    except requests.exceptions.Timeout:
        logger.warning(f"⏱️ PDF download timeout: {pdf_url}")
        return None
    except requests.exceptions.RequestException as e:
        logger.warning(f"⚠️ Error downloading PDF: {e}")
        return None
    except Exception as e:
        logger.error(f"❌ Unexpected error processing PDF: {e}")
        return None


def get_last_date(url: str, notification_pdf: Optional[str] = None) -> str:
    """
    Smart orchestration: Try to extract date from multiple sources
    
    Strategy:
    1. Try downloading HTML and extract date (only if URL is not None and different from apply_link)
    2. If not found, try PDF notification
    3. Return fallback if nothing found
    
    Args:
        url: URL to job posting (optional - only used if explicitly provided)
        notification_pdf: Optional direct PDF URL
        
    Returns:
        Extracted date or "Check official notification"
    """
    # Only try HTTP requests for explicit notification URLs (not just apply links)
    # This prevents unnecessary requests during normal job loading
    
    # Strategy 1: Try notification PDF if provided
    if notification_pdf:
        extracted = extract_last_date_from_pdf(notification_pdf)
        if extracted:
            return extracted
    
    # Strategy 2: Try the provided URL if it's a PDF
    if url and url.lower().endswith('.pdf'):
        extracted = extract_last_date_from_pdf(url)
        if extracted:
            return extracted
    
    # Strategy 3: Fallback - Don't make expensive HTTP requests by default
    # Users can add explicit notification URLs if they want smart extraction
    logger.info("📋 Date extraction: Using provided or fallback value")
    return "Check official notification"


def _parse_and_format_date(match_groups: tuple, pattern: str) -> Optional[str]:
    """
    Helper to parse regex match groups and format date
    
    Returns:
        Formatted date string (DD Month YYYY) or None
    """
    months_map = {
        'january': 1, 'february': 2, 'march': 3, 'april': 4,
        'may': 5, 'june': 6, 'july': 7, 'august': 8,
        'september': 9, 'october': 10, 'november': 11, 'december': 12,
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
        'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
    }
    
    months_reverse = {v: k for k, v in {
        'january': 1, 'february': 2, 'march': 3, 'april': 4,
        'may': 5, 'june': 6, 'july': 7, 'august': 8,
        'september': 9, 'october': 10, 'november': 11, 'december': 12
    }.items()}
    
    try:
        groups = match_groups
        
        # Pattern: DD Month YYYY
        if 'january' in pattern.lower() or 'month' in pattern.lower():
            day = int(groups[0])
            month = months_map.get(groups[1].lower(), 0)
            year = int(groups[2])
        # Pattern: Month DD YYYY
        elif len(groups) == 3 and isinstance(groups[1], str) and groups[1].isdigit():
            month = months_map.get(groups[0].lower(), 0)
            day = int(groups[1])
            year = int(groups[2])
        # Pattern: DD/MM/YYYY or DD-MM-YYYY
        else:
            day = int(groups[0])
            month = int(groups[1])
            year = int(groups[2])
        
        # Validate date
        if not (1 <= day <= 31 and 1 <= month <= 12 and 2020 <= year <= 2030):
            return None
        
        # Format as DD Month YYYY
        try:
            date_obj = datetime(year, month, day)
            month_name = months_reverse.get(month, 'Unknown')
            return f"{day} {month_name.title()} {year}"
        except ValueError:
            return None
            
    except (ValueError, IndexError, AttributeError):
        return None





class GovJobScraper:
    """
    Production-ready government job scraper
    Uses ONLY predefined trusted sources
    Strict validation, safe fallback values, verified data only
    """
    
    def __init__(self):
        self.jobs = []
        self.trusted_sources = TRUSTED_SOURCES
    
    def get_all_trusted_jobs(self) -> List[Dict]:
        """
        Get all jobs from predefined trusted sources ONLY
        
        Returns:
            List of verified government jobs with official sources
        """
        logger.info("=" * 70)
        logger.info("Loading jobs from TRUSTED GOVERNMENT SOURCES ONLY")
        logger.info("=" * 70)
        
        all_jobs = []
        
        for source_key, source_data in self.trusted_sources.items():
            logger.info(f"\n📌 Processing: {source_data['name']}")
            logger.info(f"   Domain: {source_data['domain']}")
            
            jobs = source_data.get('jobs', [])
            source_job_count = 0
            
            for job in jobs:
                # Validate and process job
                processed_job = {
                    'title': job.get('title', ''),
                    'age_limit': job.get('age_limit', 'Check official website'),
                    'qualification': job.get('qualification', 'Check official website'),
                    'last_date': job.get('last_date', 'Check official notification'),
                    'apply_link': job.get('apply_link', source_data['url']),
                    'source': source_data['domain'],
                    'source_name': source_data['name'],
                    'description': job.get('description', ''),
                    'verified': True,
                    'job_type': 'Government',
                    'is_official': True
                }
                
                # Try to extract actual last date from notification
                notification_url = job.get('notification_url')
                pdf_notification = job.get('pdf_notification')
                
                # Only attempt date extraction if explicit notification provided
                if notification_url or pdf_notification:
                    extracted_date = get_last_date(notification_url, pdf_notification)
                    if extracted_date != "Check official notification":
                        processed_job['last_date'] = extracted_date
                        logger.info(f"   📅 Extracted date: {extracted_date}")
                
                # Validate job
                if self._validate_job(processed_job):
                    all_jobs.append(processed_job)
                    source_job_count += 1
                    logger.info(f"   ✅ {processed_job['title']} | {processed_job['last_date']}")
                else:
                    logger.warning(f"   ❌ Validation failed: {processed_job['title']}")
            
            logger.info(f"   Total from this source: {source_job_count}")
        
        logger.info("\n" + "=" * 70)
        logger.info(f"✅ TOTAL VERIFIED JOBS LOADED: {len(all_jobs)}")
        logger.info("=" * 70)
        return all_jobs
    
    def _validate_job(self, job: Dict) -> bool:
        """
        STRICT validation - must pass ALL checks
        
        Args:
            job: Job to validate
            
        Returns:
            True if job is legitimate and has required data
        """
        # ❌ FAIL: Missing title
        if not job.get('title') or len(job['title']) < 5:
            return False
        
        # ❌ FAIL: Missing apply link
        if not job.get('apply_link'):
            return False
        
        # ❌ FAIL: Apply link not from official government
        apply_link = job.get('apply_link', '')
        is_official = apply_link.endswith('.gov.in') or apply_link.endswith('.nic.in') or 'gov.in' in apply_link or 'nic.in' in apply_link
        if not is_official:
            logger.warning(f"Non-official link: {apply_link}")
            return False
        
        # ❌ FAIL: Missing both age and qualification
        age = job.get('age_limit', '').strip().lower()
        qual = job.get('qualification', '').strip().lower()
        
        has_age = age != 'check official website'
        has_qual = qual != 'check official website'
        
        if not has_age and not has_qual:
            return False
        
        # ❌ FAIL: Title must contain job keywords (not a blog post)
        title_lower = job.get('title', '').lower()
        job_keywords = ['recruitment', 'notification', 'exam', 'selection', 'officer', 'clerk', 'sailor', 
                       'job', 'hiring', 'vacancy', 'opening', 'position', 'sailor']
        
        if not any(kw in title_lower for kw in job_keywords):
            return False
        
        # ✅ PASS all validations
        return True
    
    def is_job_expired(self, last_date_str: str) -> bool:
        """
        Check if job application deadline has passed
        
        Args:
            last_date_str: Last application date
            
        Returns:
            True if expired
        """
        # Safe fallback: If we don't know the date, assume it's still valid
        if last_date_str == 'Check official notification' or last_date_str == 'Check official website' or not last_date_str:
            return False
        
        try:
            today = datetime.now().date()
            
            date_formats = [
                '%d %B %Y',      # 15 April 2026
                '%d-%m-%Y',      # 15-04-2026
                '%d/%m/%Y',      # 15/04/2026
                '%d %b %Y',      # 15 Apr 2026
                '%d.%m.%Y',      # 15.04.2026
            ]
            
            for fmt in date_formats:
                try:
                    deadline = datetime.strptime(last_date_str.strip(), fmt).date()
                    is_expired = today > deadline
                    
                    if is_expired:
                        logger.info(f"⏰ Job expired (deadline: {last_date_str})")
                    
                    return is_expired
                except:
                    pass
            
            # If we can't parse, assume not expired (safer)
            logger.warning(f"Could not parse date: {last_date_str}")
            return False
            
        except Exception as e:
            logger.warning(f"Date check error: {e}")
            return False
    
    def get_days_until_deadline(self, last_date_str: str) -> Optional[int]:
        """
        Calculate days remaining until application deadline
        
        Args:
            last_date_str: Last application date
            
        Returns:
            Number of days remaining, or None if date cannot be parsed
        """
        if last_date_str in ['Check official notification', 'Check official website'] or not last_date_str:
            return None
        
        try:
            today = datetime.now().date()
            
            date_formats = [
                '%d %B %Y',
                '%d-%m-%Y',
                '%d/%m/%Y',
                '%d %b %Y',
                '%d.%m.%Y',
            ]
            
            for fmt in date_formats:
                try:
                    deadline = datetime.strptime(last_date_str.strip(), fmt).date()
                    days_left = (deadline - today).days
                    return max(0, days_left)  # Don't show negative
                except:
                    pass
            
            return None
            
        except Exception as e:
            logger.warning(f"Error calculating days: {e}")
            return None
    
    def get_job_status(self, last_date_str: str, job_content: str = "", days_until_deadline: Optional[int] = None) -> str:
        """
        Determine job application status based on BOTH deadline + content analysis
        
        Returns one of:
        - "Form Open" (🟢) → Form is open, can apply now
        - "Coming Soon" (🔴) → Notification released but form not open yet
        - "Closed" (⚪) → Deadline has passed, cannot apply
        
        Smart Logic:
        1. Check content for strong signals ("apply online", "registration open")
        2. Compare deadline with today
        3. Check for "notification released" → Coming Soon
        4. Default to Coming Soon for safety
        
        Args:
            last_date_str: Last application date string
            job_content: Full job content/title for text analysis
            days_until_deadline: Pre-calculated days until deadline (optional)
            
        Returns:
            Status string: "Form Open", "Coming Soon", or "Closed"
        """
        # Normalize text for analysis
        text_lower = (job_content + " " + last_date_str).lower()
        
        # ===== STRONG SIGNAL 1: "Apply Online" → Form Open
        if "apply online" in text_lower or "registration open" in text_lower:
            return "Form Open"
        
        # ===== STRONG SIGNAL 2: "Online application" → Form Open
        if "online application" in text_lower or "online form" in text_lower:
            return "Form Open"
        
        # ===== Check if we have a valid date
        if not last_date_str or last_date_str in ['Check official notification', 'Check official website']:
            # If no date, check if notification exists
            if "notification released" in text_lower or "notification out" in text_lower:
                return "Coming Soon"
            return "Coming Soon"
        
        # ===== Try to parse the date
        try:
            today = datetime.now().date()
            
            date_formats = [
                '%d %B %Y',
                '%d-%m-%Y',
                '%d/%m/%Y',
                '%d %b %Y',
                '%d.%m.%Y',
            ]
            
            deadline = None
            for fmt in date_formats:
                try:
                    deadline = datetime.strptime(last_date_str.strip(), fmt).date()
                    break
                except:
                    pass
            
            # If we can't parse the date
            if deadline is None:
                # Check for "notification released" signal
                if "notification released" in text_lower or "notification out" in text_lower:
                    return "Coming Soon"
                return "Coming Soon"
            
            # Calculate days left
            days_left = (deadline - today).days
            
            # ===== If deadline has CLEARLY passed → Closed
            if days_left < 0:
                return "Closed"
            
            # ===== If deadline is today or in future → Form Open
            if days_left >= 0:
                return "Form Open"
            
            return "Coming Soon"
            
        except Exception as e:
            logger.warning(f"Error determining job status: {e}")
            # Default to Coming Soon for safety
            if "notification released" in text_lower:
                return "Coming Soon"
            return "Coming Soon"
    
    def filter_jobs(self, jobs: List[Dict], user_data: Dict) -> List[Dict]:
        """
        Filter jobs based on STRICT eligibility matching
        
        Args:
            jobs: All jobs
            user_data: User age, qualification, state, category
            
        Returns:
            Filtered eligible jobs ONLY
        """
        user_age = int(user_data.get('age', 0))
        user_qualification = user_data.get('qualification', '').strip().lower()
        
        logger.info(f"\n🔍 FILTERING JOBS FOR: Age={user_age}, Qual={user_qualification}")
        
        filtered_jobs = []
        
        for job in jobs:
            eligible = True
            reasons = []
            
            # ❌ RULE 1: Skip expired jobs
            if self.is_job_expired(job.get('last_date', '')):
                continue
            
            # ❌ RULE 2: Check age eligibility
            age_limit = job.get('age_limit', '').strip()
            if age_limit and age_limit != 'Check official website':
                try:
                    age_parts = re.findall(r'\d+', age_limit)
                    if len(age_parts) >= 2:
                        min_age = int(age_parts[0])
                        max_age = int(age_parts[1])
                        
                        if not (min_age <= user_age <= max_age):
                            eligible = False
                            reasons.append(f"Age {user_age} not in {min_age}-{max_age}")
                except Exception as e:
                    logger.warning(f"Age parsing error: {e}")
            
            # ❌ RULE 3: Check qualification eligibility (STRICT)
            job_qual = job.get('qualification', '').strip().lower()
            if job_qual and job_qual != 'check official website' and user_qualification:
                is_eligible_qual = False
                
                if user_qualification == '10th':
                    is_eligible_qual = '10th' in job_qual or 'tenth' in job_qual
                elif user_qualification == '12th':
                    is_eligible_qual = any(q in job_qual for q in ['10th', '12th', 'senior secondary'])
                elif user_qualification == 'graduate':
                    is_eligible_qual = any(q in job_qual for q in ['10th', '12th', 'graduate', 'bachelor', 'degree'])
                elif user_qualification == 'post graduate':
                    is_eligible_qual = True  # Highest
                
                if not is_eligible_qual:
                    eligible = False
                    reasons.append(f"Requires {job_qual}")
            
            if eligible:
                filtered_jobs.append(job)
                logger.info(f"✅ {job['title']}")
        
        logger.info(f"Filtered: {len(filtered_jobs)} eligible jobs\n")
        return filtered_jobs
    
    def search_jobs(self, user_data: Dict) -> List[Dict]:
        """
        Main production-ready search function
        
        Args:
            user_data: User search criteria
            
        Returns:
            List of verified, eligible government jobs ONLY
        """
        # Step 1: Load all verified jobs from trusted sources
        all_jobs = self.get_all_trusted_jobs()
        
        # Step 2: Filter by user eligibility
        eligible_jobs = self.filter_jobs(all_jobs, user_data)
        
        # Step 3: Add countdown information and intelligent status
        for job in eligible_jobs:
            days_left = self.get_days_until_deadline(job.get('last_date', ''))
            if days_left is not None:
                job['days_until_deadline'] = days_left
                if days_left == 0:
                    job['countdown_text'] = 'Closing today!'
                elif days_left == 1:
                    job['countdown_text'] = 'Apply within 1 day'
                elif days_left <= 7:
                    job['countdown_text'] = f'Apply within {days_left} days ⚠️'
                else:
                    job['countdown_text'] = f'Apply within {days_left} days'
            else:
                job['countdown_text'] = '📋 Check notification for deadline'
            
            # Add intelligent job status using both date + content analysis
            job_content = f"{job.get('title', '')} {job.get('description', '')} {job.get('content', '')}"
            job['status'] = self.get_job_status(job.get('last_date', ''), job_content, days_left)
        
        # Step 4: Remove duplicates
        unique_jobs = []
        seen_titles = set()
        
        for job in eligible_jobs:
            if job['title'] not in seen_titles:
                unique_jobs.append(job)
                seen_titles.add(job['title'])
        
        logger.info(f"✅ FINAL: {len(unique_jobs)} verified government jobs found\n")
        
        # Return top 20
        return unique_jobs[:20]


# =============================================
# MULTI-SITE SCRAPER
# =============================================

class MultiSiteScraper:
    """
    Scrapes jobs from multiple official government sources
    Maintains HIGH accuracy using strict validation
    Only targets .gov.in and .nic.in domains
    """
    
    # Trusted sources with URLs to scrape
    SCRAPE_SOURCES = {
        "ssc": {
            "name": "Staff Selection Commission (SSC)",
            "domain": "ssc.nic.in",
            "urls": [
                "https://ssc.nic.in",
                "https://ssc.nic.in/notices",
            ],
            "keywords": ["recruitment", "cgl", "chsl", "notification", "exam"],
        },
        "upsc": {
            "name": "Union Public Service Commission (UPSC)",
            "domain": "upsc.gov.in",
            "urls": [
                "https://upsc.gov.in",
                "https://upsc.gov.in/announcements",
            ],
            "keywords": ["civil services", "nda", "exam", "recruitment", "notification"],
        },
        "rrb": {
            "name": "Railway Recruitment Board (RRB)",
            "domain": "rrbcdg.gov.in",
            "urls": [
                "https://rrbcdg.gov.in",
                "https://rrbcdg.gov.in/notice",
            ],
            "keywords": ["ntpc", "groupd", "je", "recruitment", "notification"],
        },
        "railway": {
            "name": "Indian Railways",
            "domain": "indianrailways.gov.in",
            "urls": [
                "https://indianrailways.gov.in",
            ],
            "keywords": ["recruitment", "notification", "vacancy"],
        },
        "army": {
            "name": "Indian Army",
            "domain": "joinindianarmy.nic.in",
            "urls": [
                "https://joinindianarmy.nic.in",
            ],
            "keywords": ["recruitment", "soldier", "officer", "notification"],
        },
        "navy": {
            "name": "Indian Navy",
            "domain": "indiannavy.nic.in",
            "urls": [
                "https://indiannavy.nic.in",
            ],
            "keywords": ["recruitment", "sailor", "officer", "notification"],
        },
    }
    
    def __init__(self):
        self.session = requests.Session()
        self.session.timeout = 10
        self.jobs_found = []
    
    def is_valid_job_link(self, text: str, keywords: List[str]) -> bool:
        """
        Check if link text contains relevant job keywords
        
        Args:
            text: Link text to check
            keywords: Keywords to match against
            
        Returns:
            True if text contains job-related keywords
        """
        text_lower = text.lower()
        return any(kw in text_lower for kw in keywords)
    
    def scrape_source(self, source_key: str) -> List[Dict]:
        """
        Scrape jobs from a single government source
        Includes PDF detection, date extraction, and pagination support
        
        Args:
            source_key: Key in SCRAPE_SOURCES dict
            
        Returns:
            List of jobs found from this source
        """
        if not BS4_SUPPORT:
            logger.warning("⚠️ BeautifulSoup4 not installed, skipping multi-site scraping")
            return []
        
        if source_key not in self.SCRAPE_SOURCES:
            return []
        
        source = self.SCRAPE_SOURCES[source_key]
        jobs = []
        
        logger.info(f"\n🌐 Scraping: {source['name']}")
        logger.info(f"   Domain: {source['domain']}")
        
        for url in source['urls']:
            try:
                logger.info(f"   📄 Scanning: {url[:50]}...")
                
                # Fetch page with timeout (increased for slow government sites)
                response = self.session.get(url, timeout=15, verify=False)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find all links on page
                links = soup.find_all('a', href=True)
                
                for link in links:
                    text = link.get_text(strip=True).strip()
                    href = link.get('href', '').strip()
                    
                    # Skip empty links
                    if not text or not href:
                        continue
                    
                    # Check if link is about jobs
                    if self.is_valid_job_link(text, source['keywords']):
                        # Get full URL (handle relative URLs)
                        full_url = urljoin(url, href)
                        
                        # Verify it's from official domain
                        if source['domain'] in full_url or '.gov.in' in full_url or '.nic.in' in full_url:
                            job = {
                                'title': text[:100],  # Limit title length
                                'apply_link': full_url,
                                'source': source['domain'],
                                'source_name': source['name'],
                                'age_limit': 'Check official website',
                                'qualification': 'Check official website',
                                'last_date': 'Check official notification',
                                'description': f'Recruitment from {source["name"]}',
                                'verified': True,
                                'job_type': 'Government',
                                'is_official': True,
                                'scraped_from': url
                            }
                            
                            # Try to extract date if it's a PDF
                            if full_url.lower().endswith('.pdf'):
                                try:
                                    extracted_date = extract_last_date_from_pdf(full_url)
                                    if extracted_date:
                                        job['last_date'] = extracted_date
                                except Exception as e:
                                    logger.debug(f"Error extracting PDF date: {e}")
                            else:
                                # Try to extract date from the link text
                                extracted_date = extract_last_date_from_html(text)
                                if extracted_date:
                                    job['last_date'] = extracted_date
                            
                            # Only add if job is recent (within 60 days)
                            if is_job_recent(job):
                                jobs.append(job)
                                logger.info(f"      ✅ Found: {text[:50]}...")
                
            except requests.exceptions.Timeout:
                logger.warning(f"   ⏱️ Timeout: {url}")
            except requests.exceptions.RequestException as e:
                logger.warning(f"   ⚠️ Error scraping {url}: {str(e)[:50]}")
            except Exception as e:
                logger.warning(f"   ❌ Error processing {url}: {str(e)[:50]}")
        
        logger.info(f"   Total from this source: {len(jobs)}")
        return jobs
    
    def scrape_all_sources(self) -> List[Dict]:
        """
        Scrape jobs from all configured sources (PARALLEL execution)
        
        Returns:
            Combined list of jobs from all sources
        """
        all_jobs = []
        
        logger.info("=" * 70)
        logger.info("MULTI-SITE SCRAPING: Official Government Sources (Parallel)")
        logger.info("=" * 70)
        
        # Use ThreadPoolExecutor to scrape sources in parallel
        with ThreadPoolExecutor(max_workers=4) as executor:
            # Submit all scraping tasks
            future_to_source = {
                executor.submit(self.scrape_source, source_key): source_key 
                for source_key in self.SCRAPE_SOURCES.keys()
            }
            
            # Collect results as they complete
            for future in as_completed(future_to_source):
                source_key = future_to_source[future]
                try:
                    source_jobs = future.result()
                    all_jobs.extend(source_jobs)
                except Exception as e:
                    logger.error(f"Error scraping {source_key}: {e}")
        
        logger.info(f"\n✅ Total jobs scraped: {len(all_jobs)}")
        return all_jobs
    
    def remove_duplicates(self, jobs: List[Dict]) -> List[Dict]:
        """
        Remove duplicate jobs based on title similarity
        
        Args:
            jobs: List of jobs to deduplicate
            
        Returns:
            Deduplicated job list
        """
        unique_jobs = []
        seen_titles = {}
        
        for job in jobs:
            title = job.get('title', '').strip().lower()
            
            # Check if similar title exists
            is_duplicate = False
            for seen_title in seen_titles.keys():
                if title == seen_title or (len(title) > 20 and title in seen_title or seen_title in title):
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                unique_jobs.append(job)
                seen_titles[title] = True
        
        logger.info(f"📋 Removed {len(jobs) - len(unique_jobs)} duplicates")
        return unique_jobs


def search_government_jobs(user_data: Dict) -> List[Dict]:
    """
    PUBLIC API - Search for government jobs
    Combines PREDEFINED trusted sources + MULTI-SITE scraping
    Returns ONLY verified, trusted government jobs with safe data
    Filters for recent jobs (last 60 days)
    
    Args:
        user_data: Dictionary with age, qualification, state, category
        
    Returns:
        List of verified government job dictionaries
    """
    logger.info("\n" + "=" * 70)
    logger.info("🔍 COMPREHENSIVE JOB SEARCH")
    logger.info("=" * 70)
    
    all_jobs = []
    user_state = user_data.get('state', '').strip()
    
    # Step 1: Get predefined jobs from trusted sources
    logger.info("\n📌 STEP 1: Loading predefined jobs...")
    predefined_scraper = GovJobScraper()
    predefined_jobs = predefined_scraper.get_all_trusted_jobs()
    logger.info(f"✅ Loaded: {len(predefined_jobs)} predefined jobs")
    all_jobs.extend(predefined_jobs)
    
    # Step 2: Scrape live jobs from official sources
    logger.info("\n🌐 STEP 2: Scraping live jobs from official sources...")
    try:
        multi_scraper = MultiSiteScraper()
        scraped_jobs = multi_scraper.scrape_all_sources()
        logger.info(f"✅ Scraped: {len(scraped_jobs)} jobs from official sources")
        
        # Remove duplicates from scraped jobs
        scraped_jobs = multi_scraper.remove_duplicates(scraped_jobs)
        logger.info(f"✅ After dedup: {len(scraped_jobs)} unique jobs")
        
        all_jobs.extend(scraped_jobs)
    except Exception as e:
        logger.error(f"⚠️ Scraping error: {e}")
        logger.info("Continuing with predefined jobs only...")
    
    # Step 3: Deduplicate combined list
    logger.info(f"\n📋 STEP 3: Deduplicating {len(all_jobs)} total jobs...")
    unique_jobs = []
    seen_titles = set()
    
    for job in all_jobs:
        title = job.get('title', '').strip().lower()
        
        if title not in seen_titles:
            unique_jobs.append(job)
            seen_titles.add(title)
    
    logger.info(f"✅ After final dedup: {len(unique_jobs)} unique jobs")
    
    # Step 4: Filter by recency (last 60 days)
    logger.info(f"\n⏰ STEP 4: Filtering for recent jobs (last 60 days)...")
    recent_jobs = [job for job in unique_jobs if is_job_recent(job)]
    logger.info(f"✅ Recent jobs: {len(recent_jobs)} jobs")
    
    # Step 5: Filter by user eligibility
    logger.info(f"\n🎯 STEP 5: Filtering by user eligibility...")
    final_scraper = GovJobScraper()
    eligible_jobs = final_scraper.filter_jobs(recent_jobs, user_data)
    logger.info(f"✅ Eligible: {len(eligible_jobs)} jobs match criteria")
    
    # Step 6: Add countdown information
    logger.info(f"\n⏱️ STEP 6: Calculating countdowns...")
    for job in eligible_jobs:
        days_left = final_scraper.get_days_until_deadline(job.get('last_date', ''))
        if days_left is not None:
            job['days_until_deadline'] = days_left
            job['countdown_text'] = _generate_countdown_text(days_left)
        else:
            job['countdown_text'] = '📋 Check notification for deadline'
    
    # Step 7: Sort by days remaining (urgent first)
    logger.info(f"\n📊 STEP 7: Sorting by urgency...")
    eligible_jobs.sort(key=lambda x: (
        x.get('days_until_deadline') is None,  # None values last
        x.get('days_until_deadline', float('inf'))  # Then by days
    ))
    
    logger.info(f"\n✅ FINAL: {len(eligible_jobs)} verified government jobs")
    logger.info("=" * 70 + "\n")
    
    # Return top 20 jobs
    return eligible_jobs[:20]


def _generate_countdown_text(days_left: Optional[int]) -> str:
    """Helper to generate countdown text based on days remaining"""
    if days_left is None:
        return '📋 Check notification for deadline'
    elif days_left == 0:
        return 'Closing today!'
    elif days_left == 1:
        return 'Apply within 1 day'
    elif days_left <= 7:
        return f'Apply within {days_left} days ⚠️'
    else:
        return f'Apply within {days_left} days'


def is_job_recent(job: Dict) -> bool:
    """
    Check if job is from the last 60 days
    Uses last_date if available, otherwise checks posted_date
    
    Args:
        job: Job dictionary
        
    Returns:
        True if job posted within last 60 days
    """
    try:
        today = datetime.now()
        cutoff_date = today - timedelta(days=60)
        
        # Try to parse last_date
        last_date_str = job.get('last_date', '')
        if last_date_str and last_date_str != 'Check official notification':
            try:
                # Try various date formats
                for fmt in [
                    '%d %B %Y',
                    '%d-%m-%Y',
                    '%d/%m/%Y',
                    '%B %d, %Y',
                    '%Y-%m-%d'
                ]:
                    try:
                        last_date = datetime.strptime(last_date_str.strip(), fmt)
                        # Job is recent if its deadline is in the future
                        return last_date > cutoff_date
                    except ValueError:
                        continue
            except Exception as e:
                logger.debug(f"Error parsing date: {e}")
        
        # If no date found, assume it's recent (since it came from live scraping)
        return True
        
    except Exception as e:
        logger.debug(f"Error checking job recency: {e}")
        return True  # Keep job if we can't determine
