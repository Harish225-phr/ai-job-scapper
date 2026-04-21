"""
Unit Tests for Government Jobs Finder
Run with: pytest test_app.py -v
"""

import pytest
import json
from app import app
from scraper import GovJobScraper


@pytest.fixture
def client():
    """Create a Flask test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestAPI:
    """Test API endpoints"""
    
    def test_index_page(self, client):
        """Test if index page loads"""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Government Jobs Finder' in response.data
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
    
    def test_search_jobs_empty(self, client):
        """Test search with missing fields"""
        response = client.post('/api/search-jobs', 
                              json={})
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] == False
    
    def test_search_jobs_invalid_age(self, client):
        """Test search with invalid age"""
        response = client.post('/api/search-jobs',
                              json={
                                  'age': 10,
                                  'qualification': 'Graduate',
                                  'state': 'Maharashtra',
                                  'category': 'General'
                              })
        assert response.status_code == 400
    
    def test_search_jobs_valid(self, client):
        """Test valid search request"""
        response = client.post('/api/search-jobs',
                              json={
                                  'age': 25,
                                  'qualification': 'Graduate',
                                  'state': 'Maharashtra',
                                  'category': 'General'
                              })
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'success' in data
        assert 'jobs' in data
        assert 'count' in data
    
    def test_404_error(self, client):
        """Test 404 error handling"""
        response = client.get('/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['success'] == False


class TestScraper:
    """Test scraper functionality"""
    
    def test_scraper_initialization(self):
        """Test scraper initialization"""
        scraper = GovJobScraper()
        assert scraper is not None
        assert scraper.TIMEOUT == 10
    
    def test_search_query_generation(self):
        """Test search query generation"""
        scraper = GovJobScraper()
        user_data = {
            'qualification': 'Graduate',
            'state': 'Delhi'
        }
        queries = scraper.get_search_queries(user_data)
        assert len(queries) > 0
        assert isinstance(queries, list)
    
    def test_age_limit_extraction(self):
        """Test age limit extraction"""
        scraper = GovJobScraper()
        
        test_texts = [
            "Age limit: 18-32 years",
            "age 25-40",
            "18-65 years age"
        ]
        
        for text in test_texts:
            result = scraper.extract_age_limit(text)
            assert result != ""
    
    def test_qualification_extraction(self):
        """Test qualification extraction"""
        scraper = GovJobScraper()
        
        test_texts = {
            "Must have 12th pass": "12th",
            "Graduate or higher": "Graduate",
            "For 10th passed candidates": "10th",
            "Master's degree required": "Post Graduate"
        }
        
        for text, expected in test_texts.items():
            result = scraper.extract_qualification(text)
            assert expected.lower() in result.lower()
    
    def test_date_extraction(self):
        """Test date extraction"""
        scraper = GovJobScraper()
        
        test_texts = {
            "Last date: 20-02-2026": "20-02",
            "Deadline: 15/03/2026": "15/03",
            "Closing date: 10-05-2026": "10-05"
        }
        
        for text, expected in test_texts.items():
            result = scraper.extract_last_date(text)
            assert expected in result or result != ""
    
    def test_job_filtering(self):
        """Test job filtering logic"""
        scraper = GovJobScraper()
        
        mock_jobs = [
            {
                'title': 'SSC CGL',
                'age_limit': '18-32 years',
                'qualification': 'Graduate'
            },
            {
                'title': 'Bank PO',
                'age_limit': '20-30 years',
                'qualification': 'Graduate'
            }
        ]
        
        user_data = {
            'age': 25,
            'qualification': 'Graduate',
            'state': 'Delhi',
            'category': 'General'
        }
        
        filtered = scraper.filter_jobs(mock_jobs, user_data)
        assert len(filtered) > 0
        assert isinstance(filtered, list)


class TestValidation:
    """Test input validation"""
    
    def test_age_validation(self, client):
        """Test age validation"""
        invalid_ages = [10, 70, -5, 0, 'abc']
        
        for age in invalid_ages:
            response = client.post('/api/search-jobs',
                                  json={
                                      'age': age,
                                      'qualification': 'Graduate',
                                      'state': 'Maharashtra',
                                      'category': 'General'
                                  })
            # Should either be 400 or 500 depending on type
            assert response.status_code in [400, 500]
    
    def test_missing_fields(self, client):
        """Test missing required fields"""
        incomplete_data = {
            'age': 25,
            'qualification': 'Graduate'
            # Missing state and category
        }
        
        response = client.post('/api/search-jobs', json=incomplete_data)
        assert response.status_code == 400


class TestIntegration:
    """Integration tests"""
    
    def test_full_search_flow(self, client):
        """Test complete search flow"""
        # Make a valid request
        response = client.post('/api/search-jobs',
                              json={
                                  'age': 28,
                                  'qualification': 'Graduate',
                                  'state': 'Karnataka',
                                  'category': 'OBC'
                              })
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Validate response structure
        assert 'success' in data
        assert 'count' in data
        assert 'jobs' in data
        
        # Validate job structure if jobs found
        if data['count'] > 0:
            job = data['jobs'][0]
            assert 'title' in job
            assert 'apply_link' in job


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
