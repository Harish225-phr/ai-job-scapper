# Architecture Overview

## System Design

```
┌─────────────────────────────────────────────────────────────┐
│                    User Browser                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Frontend (HTML/CSS/JavaScript)                       │  │
│  │  ├─ Form Input Section                                │  │
│  │  ├─ Result Display Grid                               │  │
│  │  └─ Error Handling UI                                 │  │
│  └───────────────────────────────────────────────────────┘  │
│              ↑ HTTP Requests ↓                               │
│              ↑ JSON Responses ↓                              │
└─────────────────────────────────────────────────────────────┘
                        ↕ Fetch API
┌─────────────────────────────────────────────────────────────┐
│                    Flask Backend                             │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  app.py (Main Application)                            │  │
│  │  ├─ Route: GET /                                       │  │
│  │  ├─ Route: POST /api/search-jobs                       │  │
│  │  └─ Route: GET /api/health                             │  │
│  └───────────────────────────────────────────────────────┘  │
│              ↓ Calls                                         │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  scraper.py (Job Scraping Engine)                     │  │
│  │  ├─ GovJobScraper Class                                │  │
│  │  ├─ Web Scraping Methods                               │  │
│  │  ├─ Data Extraction                                    │  │
│  │  └─ Filtering Logic                                    │  │
│  └───────────────────────────────────────────────────────┘  │
│              ↓ Uses                                          │
│  ┌────────────────────┬────────────────┬──────────────┐     │
│  │  requests Library  │ BeautifulSoup  │  Selenium    │     │
│  │  (HTTP Requests)   │ (HTML Parsing) │ (Dynamic JS) │     │
│  └────────────────────┴────────────────┴──────────────┘     │
│              ↓ Queries                                       │
└─────────────────────────────────────────────────────────────┘
                        ↕ HTTP
┌─────────────────────────────────────────────────────────────┐
│              External Websites                              │
│  ├─ Google Search Results                                   │
│  ├─ Government Job Portals                                  │
│  └─ Job Posting Websites                                    │
└─────────────────────────────────────────────────────────────┘
```

---

## Component Architecture

### 1. Frontend Layer

**File:** `templates/index.html`, `static/css/style.css`, `static/js/script.js`

**Responsibilities:**
- User input collection
- Form validation
- API communication
- Result rendering
- Error display
- Loading animations

**Key Functions:**
```
handleFormSubmit() → validateForm() → fetch API → displayResults()
```

### 2. Backend Layer

**File:** `app.py`

**Responsibilities:**
- Route handling
- Request processing
- Input validation
- Response formatting
- Error handling

**Key Routes:**
```
GET  /                    → Serve index.html
POST /api/search-jobs     → Process job search
GET  /api/health         → Health check
```

### 3. Scraping Layer

**File:** `scraper.py`

**Responsibilities:**
- Generate search queries
- Extract Google search results
- Scrape job websites
- Parse HTML content
- Extract job information
- Filter eligible jobs

**Key Classes:**
```python
GovJobScraper
  ├─ get_search_queries()
  ├─ extract_links_from_google()
  ├─ scrape_page_content()
  ├─ extract_job_info()
  ├─ extract_age_limit()
  ├─ extract_qualification()
  ├─ extract_last_date()
  ├─ extract_apply_link()
  ├─ filter_jobs()
  └─ search_jobs()
```

### 4. Configuration Layer

**Files:** `config.py`, `constants.py`

**Responsibilities:**
- Environment configuration
- Scraping constants
- Keywords and patterns
- Validation rules
- API settings

---

## Data Flow

### Request-Response Cycle

```
1. User Input
   └─ Form with: age, qualification, state, category

2. Frontend Validation
   └─ Check: age (18-65), all fields filled

3. API Request
   └─ POST /api/search-jobs with JSON data

4. Backend Processing
   └─ app.py receives and validates request

5. Scraper Initialization
   └─ GovJobScraper instance created

6. Search Query Generation
   └─ Create 4 smart search queries

7. Web Scraping
   ├─ Extract Google search results
   ├─ Visit each job website
   ├─ Parse HTML with BeautifulSoup
   └─ Extract job details

8. Data Extraction
   ├─ Job title
   ├─ Age limit (regex)
   ├─ Qualification
   ├─ Last date
   └─ Apply link

9. Eligibility Filtering
   ├─ Check user age
   ├─ Match qualification
   ├─ Validate location
   └─ Keep only eligible jobs

10. Result Compilation
    └─ Remove duplicates, return top 10

11. API Response
    └─ JSON with jobs array

12. Frontend Display
    ├─ Hide loading spinner
    ├─ Show job cards
    └─ Display results

13. User Interaction
    └─ Click "Apply Now" → Open job link
```

---

## Technology Stack

### Backend
```
Python 3.8+
├─ Flask (Micro web framework)
├─ requests (HTTP requests)
├─ BeautifulSoup4 (HTML parsing)
├─ Selenium (JavaScript rendering)
├─ python-dotenv (Configuration)
└─ lxml (XML/HTML processing)
```

### Frontend
```
HTML5
├─ Semantic markup
├─ Accessibility (ARIA)
└─ Meta tags

CSS3
├─ Flexbox layout
├─ Grid system
├─ Animations
├─ Media queries
└─ Gradients

JavaScript (Vanilla)
├─ Fetch API
├─ DOM manipulation
├─ Event handling
├─ Form validation
└─ Error handling
```

---

## Database Architecture

**No Database!**

- Everything is real-time
- No user data storage
- No job caching
- No session persistence

**Pros:**
- ✅ Privacy
- ✅ Simple deployment
- ✅ No maintenance
- ✅ GDPR compliant

**Cons:**
- ⚠️ Slower (no cache)
- ⚠️ Rate limiting issues
- ⚠️ External dependency

---

## Scraping Algorithm

### Multi-Step Process

```python
Step 1: Query Generation
  Input: age, qualification, state, category
  Output: 4 smart search queries

Step 2: Google Search
  Input: search query
  Output: 5 result links

Step 3: Content Fetching
  Input: job website URLs
  Output: HTML content

Step 4: Keyword Extraction
  Input: HTML content
  Output: Job data (title, age, qual, date, link)

Step 5: Smart Parsing
  Input: Raw text
  Output: Structured job object

Step 6: Eligibility Filtering
  Input: User criteria + jobs
  Output: Eligible jobs only

Step 7: Deduplication
  Input: All jobs
  Output: Unique jobs
```

---

## Performance Optimization

### Current Optimizations

1. **Parallel Processing**
   - Multiple search queries simultaneously
   - Threading for concurrent requests

2. **Timeout Management**
   - 10-second timeout per request
   - Graceful fallback on timeout

3. **Result Limiting**
   - Max 5 search results per query
   - Return top 10 jobs only

4. **Deduplication**
   - Remove duplicate job titles
   - Keep unique postings only

5. **Lazy Loading (Frontend)**
   - Cards load on demand
   - Progressive rendering

### Future Optimizations

- [ ] Job caching (short-term)
- [ ] Database for popular searches
- [ ] Async scraping with asyncio
- [ ] Rate limiting per IP
- [ ] Job ranking algorithm
- [ ] ML-based filtering

---

## Error Handling Strategy

### Frontend Errors
```javascript
Try: Fetch API call
Catch: Display user-friendly error message
Finally: Re-enable form
```

### Backend Errors
```python
Try: Request processing & scraping
Except ValidationError: Return 400
Except ScrapingError: Return 500 with message
Except: Generic error response
```

### Scraping Errors
```python
Try: Scrape each website
Except: Log error, continue with next site
Finally: Return whatever jobs found
```

---

## Security Measures

### Input Validation
- Age range check (18-65)
- Required field validation
- SQL injection protection (no DB)

### Output Sanitization
- HTML escaping (`escapeHtml()`)
- XSS prevention
- Link validation

### Network Security
- HTTPS ready
- User-Agent headers
- Rate limiting (future)

### Data Privacy
- No cookies
- No user tracking
- Real-time processing only

---

## Deployment Architecture

### Development
```
Local Machine
├─ Flask dev server (http://localhost:5000)
├─ Hot reload enabled
└─ Debug mode ON
```

### Production
```
Server / Cloud
├─ Gunicorn (WSGI server)
├─ Nginx (Reverse proxy)
├─ Docker (Container)
└─ Environment variables
```

---

## Scalability

### Current Limitations
- Single-threaded scraping
- No database caching
- Google rate limiting
- Website blocking risk

### Scaling Solutions
1. **Horizontal Scaling**
   - Load balancer
   - Multiple servers
   - Job queue (Celery)

2. **Vertical Scaling**
   - Increase server resources
   - Optimize algorithms
   - Better caching

3. **Hybrid Approach**
   - Cache popular searches
   - Queue background jobs
   - Real-time for new searches

---

## Monitoring & Logging

### Current Logging
```python
logging.basicConfig(level=logging.INFO)
logger.info(f"Searching jobs for: {user_data}")
logger.error(f"Error scraping {url}: {e}")
```

### Future Monitoring
- [ ] Error tracking (Sentry)
- [ ] Performance monitoring (DataDog)
- [ ] Search analytics
- [ ] Uptime monitoring
- [ ] Email alerts

---

## Testing Strategy

### Unit Tests
```python
Test: Individual functions
- Form validation
- Data extraction
- Filtering logic
```

### Integration Tests
```python
Test: Component interaction
- API endpoints
- Full search flow
- Error handling
```

### End-to-End Tests
```python
Test: Complete workflow
- User search to results
- Error scenarios
- Performance checks
```

---

## File Dependencies

```
app.py
├─ imports: Flask, request, jsonify
├─ imports: scraper.search_government_jobs
├─ imports: config.get_config
└─ serves: templates/index.html

scraper.py
├─ imports: requests, BeautifulSoup, Selenium
├─ imports: constants (keywords, patterns)
└─ uses: regex patterns

templates/index.html
├─ links: static/css/style.css
├─ scripts: static/js/script.js
└─ connects to: /api/search-jobs

static/js/script.js
├─ calls: /api/search-jobs
├─ manipulates: DOM elements
└─ uses: Fetch API

config.py
└─ accessed by: app.py

constants.py
└─ imported by: scraper.py
```

---

## Configuration Management

```
Environment Variables (.env)
└─ FLASK_ENV (dev/prod)
└─ PORT
└─ SCRAPER_TIMEOUT

Config Classes (config.py)
├─ DevelopmentConfig
├─ ProductionConfig
└─ TestingConfig

Constants (constants.py)
├─ Keywords
├─ Patterns
└─ Settings
```

---

## Future Architecture Enhancements

### Proposed Changes
1. **Database Integration**
   - Cache popular jobs
   - Store user preferences
   - Analytics tracking

2. **Microservices**
   - Separate scraper service
   - Search API service
   - Result ranking service

3. **Queue System**
   - Background job processing
   - Celery with Redis
   - Async scraping

4. **ML Integration**
   - Job recommendation
   - Eligibility prediction
   - Ranking algorithm

5. **Mobile App**
   - React Native
   - Push notifications
   - Offline support

---

*This document provides a high-level overview of system architecture and can be expanded as the project grows.*
