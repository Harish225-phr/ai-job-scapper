# Render Deployment Guide

## 🚀 Quick Setup

### Prerequisites
- GitHub account with the repository pushed (✅ Already done)
- Render account (Free at https://render.com)

### Step-by-Step Deployment

#### 1. Connect Repository to Render
1. Go to [https://render.com](https://render.com)
2. Click **"New +"** → **"Web Service"**
3. Select **"Connect a repository"**
4. Authorize GitHub and select `ai-job-scapper` repository
5. Click **"Connect"**

#### 2. Configure the Web Service
- **Name:** `ai-govjobs-scraper` (or your preferred name)
- **Environment:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`
- **Plan:** Free (or Paid if needed)

#### 3. Set Environment Variables
Click **"Advanced"** and add these environment variables:

```
FLASK_ENV=production
LOG_LEVEL=INFO
SCRAPER_TIMEOUT=10
SCRAPER_MAX_RESULTS=10
GOOGLE_SEARCH_RESULTS=5
```

#### 4. Deploy
1. Click **"Deploy Web Service"**
2. Wait for the build to complete (2-3 minutes)
3. Once deployed, you'll get a URL like: `https://ai-govjobs-scraper.onrender.com`

### 5. Test Your Deployment

**Health Check:**
```bash
curl https://your-app-url.onrender.com/api/health
```

**Search Jobs:**
```bash
curl -X POST https://your-app-url.onrender.com/api/search-jobs \
  -H "Content-Type: application/json" \
  -d '{
    "age": 25,
    "qualification": "Graduate",
    "state": "Maharashtra",
    "category": "General"
  }'
```

## 📋 What's Included

- **Procfile** - Tells Render how to start the app
- **render.yaml** - Optional: Render configuration file
- **requirements.txt** - All Python dependencies including gunicorn
- **app.py** - Updated to use environment variables

## 🔄 Auto-Deploy

Once connected, the service will:
- Automatically deploy when you push to GitHub
- Restart on crashes
- Scale automatically based on demand (Paid plans)

## ⚠️ Important Notes

### Free Tier Limitations
- App spins down after 15 minutes of inactivity
- Limited to 512 MB RAM
- Limited to shared CPU resources
- If you need persistent uptime, upgrade to a paid plan

### Browser Frontend
The web UI will be available at:
```
https://your-app-url.onrender.com/
```

## ⚠️ Troubleshooting

### Check Logs
In Render dashboard → Select your service → Logs tab

### Common Issues

**502 Bad Gateway (FIXED)**
- **Cause:** Selenium/Chrome wasn't available
- **Solution:** Removed Selenium from requirements.txt, using requests + BeautifulSoup instead
- **Check:** Visit `/api/health` endpoint to verify the app is running
- **Debug:** Visit `/api/debug` for configuration info

**Build failed**
- Check Python version compatibility (Python 3.11.9)
- Verify all dependencies in `requirements.txt`
- Check Render logs for specific error messages

**Service is down**
- Free tier spins down after inactivity. Access the URL to wake it up
- Check available disk space and RAM
- Visit `/api/health` endpoint

**Port issues**
- Render automatically assigns PORT via environment variable ($PORT)
- The app is already configured to use it
- Procfile includes proper port binding

**Timeout errors**
- Increase SCRAPER_TIMEOUT if sites are slow
- Check network connectivity to government websites
- Verify Render has internet access

**JSON parsing errors on frontend**
- Make sure you're hitting the correct endpoint: `/api/search-jobs`
- Check that request JSON is properly formatted
- Verify Content-Type header is `application/json`
- [Render Documentation](https://render.com/docs)
- [Deploying Python Apps](https://render.com/docs/deploy-python)
- [Flask on Render](https://render.com/docs/deploy-flask)

---

**Deployed at:** [Your Render App URL]
**Dashboard:** [https://dashboard.render.com](https://dashboard.render.com)
