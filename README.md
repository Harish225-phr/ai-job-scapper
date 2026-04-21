# 🚀 Government Jobs Finder - AI-Powered Job Search

A lightweight web application that dynamically searches and scrapes the latest government job postings from the web based on user eligibility.

## 📋 Features

✅ **Smart Search**: Dynamically generates search queries based on user input  
✅ **Web Scraping**: Uses BeautifulSoup and Selenium to extract job data  
✅ **Intelligent Filtering**: Matches jobs based on age, qualification, and state  
✅ **Real-time Results**: No database - everything is searched in real-time  
✅ **Responsive UI**: Works seamlessly on desktop and mobile devices  
✅ **Apply Links**: Direct links to official job postings  
✅ **Error Handling**: Graceful error messages and fallbacks  
✅ **Production-Ready**: Clean, modular, and optimized code  

## 🎯 Requirements

### User Input
- **Age**: 18-65 years
- **Qualification**: 10th, 12th, Graduate, Post Graduate
- **State**: Any Indian state
- **Category**: General, OBC, SC, ST

## 🛠️ Tech Stack

### Backend
- **Flask** - Lightweight Python web framework
- **requests** - HTTP library for web scraping
- **BeautifulSoup4** - HTML parsing
- **Selenium** - JavaScript-heavy page automation
- **Python 3.8+**

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with animations
- **Vanilla JavaScript** - No frameworks, pure JS
- **Fetch API** - Asynchronous requests

## 📦 Installation & Setup

### 1. Clone/Download the Project

```bash
cd ai-govjobs-scapper
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download ChromeDriver (for Selenium)

1. Download from: https://chromedriver.chromium.org/
2. Place in project root or add to PATH
3. Ensure it matches your Chrome version

### 5. Run the Application

```bash
python app.py
```

The app will start at: **http://localhost:5000**

## 🚀 Usage

1. **Open Browser**: Navigate to `http://localhost:5000`
2. **Enter Details**:
   - Select your age
   - Choose your qualification
   - Enter your state
   - Select your category
3. **Search**: Click "Search Jobs"
4. **View Results**: See matching jobs with eligibility info
5. **Apply**: Click "Apply Now" to visit official job posting

## 📁 Project Structure

```
ai-govjobs-scapper/
├── app.py                      # Flask application & API
├── scraper.py                  # Web scraping logic
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   └── index.html             # Frontend HTML
└── static/
    ├── css/
    │   └── style.css          # Frontend styles
    └── js/
        └── script.js          # Frontend JavaScript
```

## 🔍 How It Works

### 1. User Submits Form
User enters age, qualification, state, and category

### 2. Backend Processes Request
- Flask receives JSON data
- Validates input parameters
- Initializes GovJobScraper

### 3. Smart Search Query Generation
Creates queries like:
- "latest govt jobs 2026 India graduate apply online"
- "government jobs maharashtra 2026"
- "12th pass govt jobs India 2026"

### 4. Search & Scraping
- Extracts top 5-10 Google search results
- Visits each link
- Parses job data using BeautifulSoup

### 5. Intelligent Parsing
Uses keyword matching to extract:
- **Job Title**: From page heading
- **Age Limit**: Regex pattern "age limit: X-Y"
- **Qualification**: Matches degree level
- **Last Date**: Regex pattern for dates
- **Apply Link**: Direct application URL

### 6. Smart Filtering
- Validates user's age against job age limit
- Matches qualification requirements
- Filters by state relevance
- Removes duplicate postings

### 7. Response Format
Returns JSON with eligible jobs:
```json
{
  "success": true,
  "count": 5,
  "jobs": [
    {
      "title": "SSC CGL 2026",
      "age_limit": "18-32 years",
      "qualification": "Graduate",
      "last_date": "20 Feb 2026",
      "apply_link": "https://..."
    }
  ]
}
```

## 🧠 Smart Parsing Algorithm

The scraper uses **keyword-based parsing** instead of fixed HTML structures:

```python
# Example extraction patterns
Age Pattern:      r'age\s+limit\s*:?\s*(\d+)\s*-\s*(\d+)'
Date Pattern:     r'last\s+date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})'
Qualification:    Matches '10th', 'graduate', 'degree', etc.
Apply Link:       Finds URLs containing 'apply', 'recruitment'
```

## ⚡ Performance Optimizations

✅ **Threading**: Parallel search query processing  
✅ **Caching**: Deduplication of job results  
✅ **Timeout Limits**: 10-second timeouts per request  
✅ **Result Limiting**: Returns top 10 jobs only  
✅ **Lazy Loading**: Frontend loads results progressively  
✅ **Asynchronous**: Non-blocking JavaScript operations  

## ⚙️ API Endpoints

### GET /
Serves the main index page

**Response**: HTML page

---

### POST /api/search-jobs
Search for government jobs

**Request Body**:
```json
{
  "age": 25,
  "qualification": "Graduate",
  "state": "Maharashtra",
  "category": "General"
}
```

**Success Response** (200):
```json
{
  "success": true,
  "count": 5,
  "jobs": [...]
}
```

**Error Response** (400/500):
```json
{
  "success": false,
  "error": "Error message"
}
```

---

### GET /api/health
Health check endpoint

**Response**:
```json
{
  "status": "healthy",
  "message": "Government Jobs Scraper API is running"
}
```

## 🔒 Error Handling

### Validation Errors
- Empty fields → "Please fill in all required fields"
- Invalid age → "Age must be between 18 and 65"
- Network errors → "Network error: Please check your connection"

### No Results
- Shows friendly message: "No matching government jobs found"
- Suggests adjusting search filters
- Recommends checking back later

### Scraping Errors
- Gracefully skips problematic websites
- Continues searching other sources
- Logs errors for debugging

## 🚨 Important Notes

### Legal Disclaimer
- ⚠️ Only scrapes publicly available data
- ⚠️ Respects robots.txt and rate limits
- ⚠️ Always verify information on official websites
- ⚠️ Not affiliated with government agencies

### Limitations
- Depends on external websites availability
- Results may vary daily
- Some websites may block scraping
- JavaScript-heavy sites require Selenium

### Best Practices
- Run during off-peak hours
- Don't make excessive requests
- Always cite source websites
- Verify job information independently

## 🐛 Troubleshooting

### Port Already in Use
```bash
# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### Chrome Driver Issues
```bash
# Make sure ChromeDriver is in PATH
# Or place in project root
# Version must match your Chrome version
```

### Import Errors
```bash
# Reinstall requirements
pip install --upgrade -r requirements.txt
```

### No Jobs Found
- Try adjusting state name
- Check if jobs are actually available
- Try with different qualification level
- Wait a moment and try again

## 📊 Logging

Enable detailed logging by modifying `app.py`:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 🌍 Deployment

### Using Gunicorn (Production)
```bash
pip install gunicorn
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

### Using Docker (Optional)
Create `Dockerfile`:
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t govjobs-finder .
docker run -p 5000:5000 govjobs-finder
```

## 📈 Future Enhancements

- [ ] Database caching for faster results
- [ ] User preferences and saved searches
- [ ] Email notifications for new jobs
- [ ] Advanced filtering (salary, location, etc.)
- [ ] Government job portal integrations
- [ ] Machine learning for better matching
- [ ] Mobile app (React Native/Flutter)
- [ ] Job analytics and statistics

## 📝 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests
- Improve documentation

## 📧 Support

For issues or questions:
1. Check troubleshooting section
2. Review logs for errors
3. Verify all dependencies are installed
4. Ensure network connectivity

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [BeautifulSoup Guide](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Selenium Docs](https://selenium-python.readthedocs.io/)
- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

---

**Happy Job Hunting! 🎯**

*Last Updated: 2026*
