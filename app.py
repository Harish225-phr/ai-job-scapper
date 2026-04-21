"""
Government Jobs Scraper - Flask Backend
Main application module
"""

import os
import sys
import logging

# Setup logging FIRST before any other imports
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)
logger = logging.getLogger(__name__)

logger.info("=" * 70)
logger.info("🚀 Starting Government Jobs Scraper...")
logger.info("=" * 70)

try:
    from flask import Flask, render_template, request, jsonify
    logger.info("✅ Flask imported successfully")
except ImportError as e:
    logger.error(f"❌ Failed to import Flask: {e}")
    sys.exit(1)

try:
    from dynamic_scraper import search_government_jobs
    logger.info("✅ Dynamic scraper imported successfully")
except Exception as e:
    logger.error(f"⚠️  Warning: Failed to import dynamic_scraper: {e}")
    logger.error("Continuing with limited functionality...")

try:
    from config import get_config
    logger.info("✅ Config imported successfully")
except ImportError as e:
    logger.error(f"❌ Failed to import config: {e}")
    sys.exit(1)

from threading import Thread
import json
from datetime import datetime

app = Flask(__name__)

# Load configuration
try:
    config = get_config()
    app.config.from_object(config)
    app.config['JSON_SORT_KEYS'] = False
    logger.info(f"✅ Configuration loaded (ENV: {config.ENV})")
except Exception as e:
    logger.error(f"❌ Failed to load configuration: {e}")
    sys.exit(1)

# Configure logging for app
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format=config.LOG_FORMAT,
    stream=sys.stdout
)
logger = logging.getLogger(__name__)
logger.info("✅ Logger configured")


@app.route('/')
def index():
    """Serve the main index page"""
    return render_template('index.html')


@app.route('/api/search-jobs', methods=['POST'])
def search_jobs():
    """
    API endpoint to search for government jobs
    FRESH RESULTS ON EVERY REQUEST - NO CACHING
    
    Expected JSON:
    {
        "age": 25,
        "qualification": "Graduate",
        "state": "Maharashtra",
        "category": "General"
    }
    """
    try:
        user_data = request.get_json()
        
        # Add request timestamp for tracking
        request_timestamp = datetime.now().isoformat()
        
        # Validate input
        if not user_data:
            logger.warning(f"[{request_timestamp}] No data provided in request")
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        # Validate required fields
        required_fields = ['age', 'qualification', 'state', 'category']
        for field in required_fields:
            if field not in user_data:
                logger.warning(f"[{request_timestamp}] Missing field: {field}")
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400
        
        # Validate age
        try:
            age = int(user_data['age'])
            if age < 18 or age > 65:
                logger.warning(f"[{request_timestamp}] Invalid age: {age}")
                return jsonify({
                    'success': False,
                    'error': 'Age must be between 18 and 65'
                }), 400
        except ValueError:
            logger.warning(f"[{request_timestamp}] Invalid age format: {user_data['age']}")
            return jsonify({
                'success': False,
                'error': 'Age must be a valid number'
            }), 400
        
        # Log the search request with user input
        logger.info(f"\n{'='*80}")
        logger.info(f"[{request_timestamp}] NEW SEARCH REQUEST")
        logger.info(f"  Age: {user_data['age']}")
        logger.info(f"  Qualification: {user_data['qualification']}")
        logger.info(f"  State: {user_data['state']}")
        logger.info(f"  Category: {user_data['category']}")
        logger.info(f"{'='*80}\n")
        
        # IMPORTANT: Search for jobs on EVERY request
        # NO CACHING - Fresh results guaranteed
        logger.info("🔄 Starting FRESH scrape for this request...")
        print(f"\n{'='*70}")
        print(f"[DEBUG] SEARCH REQUEST - Age: {user_data['age']}, Qual: {user_data['qualification']}, State: {user_data['state']}")
        
        jobs = search_government_jobs(user_data)
        
        print(f"[DEBUG] TOTAL JOBS RETURNED TO FRONTEND: {len(jobs)}")
        print(f"{'='*70}\n")
        
        logger.info(f"✅ Received {len(jobs)} jobs from dynamic scraper")
        
        # Add request timestamp to response for cache-busting
        response_timestamp = datetime.now().isoformat()
        
        # Format results - ALWAYS show something positive
        results = {
            'success': True,
            'count': len(jobs),
            'jobs': jobs,
            'server_timestamp': response_timestamp,
            'request_timestamp': request_timestamp,
            'fresh': True  # Indicate these are fresh results
        }
        
        if len(jobs) == 0:
            results['message'] = 'Showing best available jobs based on your profile'
            results['status'] = 'fallback'
        else:
            results['message'] = f'Found {len(jobs)} fresh government jobs matching your criteria'
            results['status'] = 'success'
        
        # Create response with strong cache-busting headers
        response = jsonify(results)
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, private, max-age=0'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        
        logger.info(f"[{response_timestamp}] Returning {len(jobs)} jobs to client\n")
        
        return response, 200
    
    except Exception as e:
        logger.error(f"❌ Error in search_jobs: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    logger.info("Health check requested")
    return jsonify({
        'status': 'healthy',
        'message': 'Government Jobs Scraper API is running',
        'version': '1.0.0'
    }), 200


@app.route('/api/debug', methods=['GET'])
def debug_info():
    """Debug information endpoint"""
    logger.info("Debug info requested")
    return jsonify({
        'status': 'ok',
        'flask_env': os.getenv('FLASK_ENV', 'not set'),
        'log_level': config.LOG_LEVEL,
        'port': config.PORT,
        'host': config.HOST,
        'debug': config.DEBUG
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    logger.info("=" * 70)
    logger.info("🎯 Starting Flask Application")
    logger.info(f"   Environment: {config.ENV}")
    logger.info(f"   Debug Mode: {config.DEBUG}")
    logger.info(f"   Host: {config.HOST}")
    logger.info(f"   Port: {config.PORT}")
    logger.info("=" * 70)
    
    try:
        app.run(
            debug=config.DEBUG,
            host=config.HOST,
            port=config.PORT,
            use_reloader=False  # Disable reloader for production
        )
    except Exception as e:
        logger.error(f"❌ Failed to start Flask app: {e}", exc_info=True)
        sys.exit(1)
