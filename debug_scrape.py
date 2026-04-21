"""
Debug script to test website scraping and link extraction
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import logging
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def test_scrape():
    urls = [
        "https://www.mpsc.gov.in",
        "https://www.ssc.nic.in",
        "https://upsc.gov.in"
    ]
    
    for url in urls:
        print(f"\n{'='*70}")
        print(f"Testing: {url}")
        print('='*70)
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, timeout=10, headers=headers, verify=False)
            print(f"Status: {response.status_code}")
            print(f"Content length: {len(response.content)}")
            print(f"Content-Type: {response.headers.get('Content-Type', 'N/A')}")
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                links = soup.find_all('a')
                
                print(f"Links found: {len(links)}")
                
                if len(links) == 0:
                    # Check what's in the page
                    print("Sample of HTML content (first 500 chars):")
                    print(response.text[:500])
                else:
                    print("\nFirst 10 links:")
                    for i, link in enumerate(links[:10], 1):
                        text = link.get_text(strip=True)[:50]
                        href = link.get('href', '')[:70]
                        if text:
                            print(f"  {i}. {text}")
                            if href:
                                print(f"     {href}")
                        
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    test_scrape()


