"""
Application Configuration
Centralized settings for the Flask app
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Base configuration"""
    
    # Flask Settings
    DEBUG = False
    TESTING = False
    ENV = os.getenv('FLASK_ENV', 'production')
    
    # Server Settings
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # Scraping Settings
    SCRAPER_TIMEOUT = int(os.getenv('SCRAPER_TIMEOUT', 10))
    SCRAPER_MAX_RESULTS = int(os.getenv('SCRAPER_MAX_RESULTS', 10))
    GOOGLE_SEARCH_RESULTS = int(os.getenv('GOOGLE_SEARCH_RESULTS', 5))
    
    # Rate Limiting
    RATE_LIMIT_ENABLED = True
    REQUESTS_PER_MINUTE = 5
    
    # Job Search Parameters
    MIN_AGE = 18
    MAX_AGE = 65
    VALID_QUALIFICATIONS = ['10th', '12th', 'Graduate', 'Post Graduate']
    VALID_CATEGORIES = ['General', 'OBC', 'SC', 'ST']
    
    # UI Settings
    RESULTS_PER_PAGE = 10
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False
    ENV = 'development'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    ENV = 'production'


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    ENV = 'testing'
    SCRAPER_TIMEOUT = 5
    SCRAPER_MAX_RESULTS = 3


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config():
    """Get configuration based on environment"""
    env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
