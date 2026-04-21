"""
Constants and Configuration for Job Scraper
Centralized place for all keywords, patterns, and constants
"""

# Job-related keywords for detection
JOB_KEYWORDS = [
    'VACANCY', 'RECRUITMENT', 'JOB', 'POSITION', 
    'APPLY', 'NOTIFICATION', 'HIRING', 'OPENING',
    'ADVERTISE', 'APPOINTMENT', 'SELECTION'
]

# Age limit extraction patterns
AGE_PATTERNS = [
    r'age\s+limit\s*:?\s*(\d+)\s*-\s*(\d+)',
    r'age\s*(\d+)\s*-\s*(\d+)',
    r'(\d+)\s*-\s*(\d+)\s*years?\s+age',
    r'age\s+limit\s*:?\s*(\d+)\s*to\s*(\d+)',
]

# Qualification keywords by level
QUALIFICATIONS = {
    '10th': ['10th', '10 pass', 'matric', 'tenth', 'ssc'],
    '12th': ['12th', '12 pass', 'intermediate', 'hs', 'senior secondary'],
    'Graduate': ['graduate', 'bachelor', 'degree', 'b.a', 'b.sc', 'b.com', 'b.tech'],
    'Post Graduate': ['post graduate', 'master', 'm.a', 'm.sc', 'm.com', 'm.tech', 'mba'],
}

# Date extraction patterns
DATE_PATTERNS = [
    r'last\s+date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
    r'deadline\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
    r'closing\s+date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
    r'apply\s+by\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
    r'last\s+date\s+of\s+application\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
]

# Apply link patterns
APPLY_LINK_PATTERNS = [
    r'(https?://[^\s]+apply[^\s]*)',
    r'(https?://[^\s]+recruitment[^\s]*)',
    r'(https?://[^\s]+vacancy[^\s]*)',
    r'(https?://[^\s]+job[^\s]*)',
    r'(https?://[^\s]+notification[^\s]*)',
]

# Mock government jobs data (fallback when live scraping fails)
MOCK_JOBS = [
    {
        'title': 'Union Public Service Commission (UPSC) IAS Prelims 2026',
        'age_limit': '21-32 years',
        'qualification': 'Graduate',
        'last_date': '30 April 2026',
        'vacancies': 1105,
        'salary': '₹56,100 - ₹60,500 per month',
        'department': 'UPSC',
        'description': 'Civil Services (CSE) examination is the primary means for recruiting general duty officers. Only Indian citizens are eligible to apply for civil service.',
        'eligibility': 'Indian citizen, Age 21-32 years, Bachelor\'s degree from recognized university',
        'apply_link': 'https://upsconline.nic.in',
        'source_url': 'https://upsc.gov.in'
    },
    {
        'title': 'Railway Recruitment Board (RRB) NTPC Level 4',
        'age_limit': '18-28 years',
        'qualification': '12th, Graduate',
        'last_date': '25 May 2026',
        'vacancies': 8113,
        'salary': '₹32,000 - ₹50,500 per month',
        'department': 'Indian Railways',
        'description': 'NTPC recruitment for Non-Technical Popular Categories. Candidates must have passed 12th or Graduation. This is a great opportunity to join Indian Railways.',
        'eligibility': '12th pass or equivalent, Indian citizen, 18-28 years',
        'apply_link': 'https://rrbapply.indianrailways.gov.in',
        'source_url': 'https://indianrailways.gov.in'
    },
    {
        'title': 'Staff Selection Commission (SSC) CGL 2026 - Tier I',
        'age_limit': '18-32 years',
        'qualification': 'Graduate',
        'last_date': '22 May 2026',
        'vacancies': 1665,
        'salary': '₹29,200 - ₹92,300 per month',
        'department': 'Various Government Departments',
        'description': 'Combined Graduate Level (CGL) examination for recruitment to various Group B and Group C posts in Central Government departments. Online examination to be conducted in multiple tiers.',
        'eligibility': 'Bachelor\'s degree from recognized university, 18-32 years, Indian citizen',
        'apply_link': 'https://ssc.nic.in',
        'source_url': 'https://ssc.nic.in'
    },
    {
        'title': 'Staff Selection Commission (SSC) CHSL 2026',
        'age_limit': '18-27 years',
        'qualification': '12th Pass',
        'last_date': '20 May 2026',
        'vacancies': 3768,
        'salary': '₹21,700 - ₹69,100 per month',
        'department': 'Various Government Departments',
        'description': 'Combined Higher Secondary Level examination for recruitment to various Group B and Group C posts. Primarily for 12th pass candidates.',
        'eligibility': '12th pass from recognized board, 18-27 years, Indian citizen',
        'apply_link': 'https://ssc.nic.in',
        'source_url': 'https://ssc.nic.in'
    },
    {
        'title': 'State Bank of India (SBI) Clerk Recruitment 2026',
        'age_limit': '20-30 years',
        'qualification': '12th Pass, Graduate',
        'last_date': '19 May 2026',
        'vacancies': 6180,
        'salary': '₹20,600 - ₹43,450 per month',
        'department': 'State Bank of India',
        'description': 'SBI is recruiting candidates for Junior Associate (Customer Support & Sales) posts at various branches across India. Great career opportunity in banking sector.',
        'eligibility': '12th pass or Graduate, 20-30 years, Indian citizen',
        'apply_link': 'https://www.sbi.co.in/web/careers',
        'source_url': 'https://sbi.co.in'
    },
    {
        'title': 'Bank of India (BoI) Probationary Officer (PO) Recruitment',
        'age_limit': '21-30 years',
        'qualification': 'Graduate',
        'last_date': '24 May 2026',
        'vacancies': 500,
        'salary': '₹42,020 - ₹48,490 per month',
        'department': 'Bank of India',
        'description': 'Bank of India is recruiting Probationary Officers for management cadre positions. This is an excellent opportunity to manage customer relationships and banking operations.',
        'eligibility': 'Bachelor\'s degree, 21-30 years, Indian citizen',
        'apply_link': 'https://bankofindia.co.in/web/careers',
        'source_url': 'https://bankofindia.co.in'
    },
    {
        'title': 'Indian Navy Sailor Entry Level (SSR)',
        'age_limit': '18-23 years',
        'qualification': '10th, 12th Pass',
        'last_date': '30 May 2026',
        'vacancies': 2000,
        'salary': '₹21,700 - ₹69,100 per month',
        'department': 'Indian Navy',
        'description': 'Indian Navy (Navy) recruitment for Sailor positions. Great opportunity to serve the nation at sea. Candidates with 10th or 12th qualification can apply.',
        'eligibility': '10th or 12th pass, 18-23 years, Indian citizen',
        'apply_link': 'https://indiannavy.nic.in/en/recruitment',
        'source_url': 'https://indiannavy.nic.in'
    },
    {
        'title': 'NABARD (National Bank for Agriculture) Assistant Manager',
        'age_limit': '21-32 years',
        'qualification': 'Graduate',
        'last_date': '28 May 2026',
        'vacancies': 410,
        'salary': '₹42,020 - ₹48,490 per month',
        'department': 'NABARD',
        'description': 'National Bank for Agriculture and Rural Development (NABARD) recruiting for Grade A Assistant Manager positions. Work towards agricultural development in India.',
        'eligibility': 'Bachelor\'s degree, 21-32 years, Indian citizen',
        'apply_link': 'https://nabard.org/careers',
        'source_url': 'https://nabard.org'
    },
    {
        'title': 'HDFC Bank- Trainee Officer Program',
        'age_limit': '21-28 years',
        'qualification': 'Graduate',
        'last_date': '26 May 2026',
        'vacancies': 1250,
        'salary': '₹25,000 - ₹45,000 per month',
        'department': 'HDFC Bank Limited',
        'description': 'HDFC Bank is recruiting for the prestigious Trainee Officer program. This is an excellent opportunity to build a career in one of India\'s leading private banks.',
        'eligibility': 'Bachelor\'s degree from recognized university, 21-28 years, Indian citizen',
        'apply_link': 'https://www.hdfc.com/careers',
        'source_url': 'https://hdfc.com'
    },
    {
        'title': 'Postal Circle Office - Postman and MTS Recruitment',
        'age_limit': '18-30 years',
        'qualification': '10th, 12th Pass',
        'last_date': '23 May 2026',
        'vacancies': 5000,
        'salary': '₹19,900 - ₹63,200 per month',
        'department': 'India Post',
        'description': 'India Post is recruiting Postmen and Multi-Tasking Staff for various postal circles across India. Serve your community through this prestigious organization.',
        'eligibility': '10th or 12th pass, 18-30 years, Indian citizen',
        'apply_link': 'https://indiapost.gov.in/vn/recruitment',
        'source_url': 'https://indiapost.gov.in'
    },
    {
        'title': 'Central Bureau of Investigation (CBI) Assistant Sub-Inspector',
        'age_limit': '18-27 years',
        'qualification': '12th Pass',
        'last_date': '20 February 2026',
        'apply_link': 'https://cbi.gov.in/recruitment',
        'source_url': 'https://cbi.gov.in'
    },
]

# Indian States
INDIAN_STATES = [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar',
    'Chhattisgarh', 'Goa', 'Gujarat', 'Haryana',
    'Himachal Pradesh', 'Jharkhand', 'Karnataka', 'Kerala',
    'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya',
    'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
    'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana',
    'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
    'Puducherry', 'Lakshadweep', 'Daman and Diu', 'Dadra and Nagar Haveli',
    'Ladakh', 'Jammu and Kashmir', 'Delhi', 'Chandigarh'
]

# Government job portals to prioritize
GOVERNMENT_JOB_PORTALS = [
    'ssc.nic.in',
    'upsc.gov.in',
    'ibps.in',
    'sbi.co.in',
    'bank.gov.in',
    'railway.gov.in',
    'dopt.gov.in',
    'ncsconline.nic.in',
]

# Common organization abbreviations
ORG_ABBREVIATIONS = {
    'SSC': 'Staff Selection Commission',
    'UPSC': 'Union Public Service Commission',
    'IBPS': 'Institute of Banking Personnel Selection',
    'SBI': 'State Bank of India',
    'RBI': 'Reserve Bank of India',
    'NEET': 'National Eligibility cum Entrance Test',
    'GATE': 'Graduate Aptitude Test in Engineering',
    'CAT': 'Common Admission Test',
}

# Common job titles
COMMON_JOB_TITLES = [
    'Clerk', 'Officer', 'Engineer', 'Manager',
    'Specialist', 'Executive', 'Constable', 'SI',
    'Inspector', 'Sub Engineer', 'Junior Engineer',
    'Assistant', 'Technician', 'Supervisor',
]

# Scraping configuration
SCRAPER_CONFIG = {
    'TIMEOUT': 10,
    'MAX_RETRIES': 3,
    'RETRY_DELAY': 2,
    'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'MIN_CONTENT_LENGTH': 50,
    'MAX_RESULTS_PER_QUERY': 5,
    'TOTAL_MAX_RESULTS': 10,
}

# Validation ranges
VALIDATION = {
    'AGE_MIN': 18,
    'AGE_MAX': 65,
    'STATE_MIN_LENGTH': 2,
    'TITLE_MIN_LENGTH': 10,
    'TITLE_MAX_LENGTH': 200,
}

# Common exclusions (words that indicate false positives)
EXCLUSION_KEYWORDS = [
    'job alert', 'job notification', 'featured jobs',
    'sponsored', 'advertisement', 'promotional',
    'job board', 'job portal', 'job search'
]

# Cache configuration
CACHE_CONFIG = {
    'ENABLED': False,  # Disable by default for real-time results
    'TTL': 3600,  # Cache TTL in seconds (1 hour)
    'MAX_SIZE': 100,  # Maximum number of cached results
}

# API response messages
MESSAGES = {
    'SUCCESS': 'Search completed successfully',
    'NO_RESULTS': 'No matching government jobs found at this moment. Please try again later or adjust your filters.',
    'INVALID_INPUT': 'Invalid input provided',
    'SERVER_ERROR': 'An server error occurred',
    'NETWORK_ERROR': 'Failed to fetch data from the server',
}

# Logging templates
LOG_MESSAGES = {
    'SCRAPER_START': 'Starting job search for: {query}',
    'SCRAPER_SUCCESS': 'Found {count} jobs for query: {query}',
    'SCRAPER_ERROR': 'Error scraping {url}: {error}',
    'API_REQUEST': 'API request received from {remote_addr}',
    'API_RESPONSE': 'API response: {status_code} jobs',
}
