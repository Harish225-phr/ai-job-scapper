# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Step 1: Navigate to Project Directory
```bash
cd d:\Python\ai-govjobs-scapper
```

### Step 2: Run the Application

#### Windows Users
```bash
run.bat
```

#### macOS/Linux Users
```bash
bash run.sh
```

#### Manual Setup (All Platforms)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install r requirements.txt

# Run Flask app
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

### Step 4: Search for Jobs
1. Enter your age (18-65)
2. Select your qualification level
3. Enter your state name
4. Select your category
5. Click "Search Jobs"
6. View results and apply!

---

## 📁 Project Files

| File | Purpose |
|------|---------|
| `app.py` | Flask backend application |
| `scraper.py` | Job scraping logic |
| `config.py` | Configuration settings |
| `constants.py` | Keywords and patterns |
| `templates/index.html` | Frontend HTML |
| `static/css/style.css` | Styling |
| `static/js/script.js` | Frontend logic |
| `requirements.txt` | Dependencies |
| `test_app.py` | Unit tests |

---

## ⚙️ Configuration

Edit `.env` file to customize:
```ini
FLASK_ENV=development
PORT=5000
SCRAPER_TIMEOUT=10
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change port in .env
PORT=5001
```

### Python Not Found
```bash
# Use python3 instead
python3 app.py
```

### Module Not Found
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Slow Scraping
- Check internet connection
- Try again later
- Some sources may be slow

---

## 📊 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Home page |
| `/api/search-jobs` | POST | Search jobs |
| `/api/health` | GET | Health check |

---

## 📖 Documentation

- **README.md** - Complete documentation
- **FRONTEND_API.md** - JavaScript API reference
- **This file** - Quick start guide

---

## 🎯 Next Steps

1. ✅ Install and run the app
2. Try searching with your details
3. Explore the code
4. Read full documentation
5. Customize as needed

---

## 📞 Need Help?

1. Check README.md for detailed guide
2. Review FRONTEND_API.md for JavaScript
3. Check browser console (F12) for errors
4. Look at Flask logs in terminal

---

## 🚀 Advanced Usage

### Run Tests
```bash
pip install pytest
pytest test_app.py -v
```

### Production Deployment
```bash
pip install gunicorn
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

### Customize Scraping
Edit `scraper.py` to:
- Add more search queries
- Modify filtering logic
- Add new job sources

---

**Happy job hunting! 🎯**
