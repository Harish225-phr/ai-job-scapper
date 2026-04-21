import requests
from bs4 import BeautifulSoup
import urllib3

urllib3.disable_warnings()

url = "https://upsc.gov.in"

print(f"Testing {url}")
print("=" * 60)

try:
    # Try without SSL verification
    response = requests.get(url, timeout=10, verify=False)
    print(f"Status: {response.status_code}")
    
    soup = BeautifulSoup(response.content, 'html.parser')
    all_links = soup.find_all('a', href=True)
    
    print(f"Total links found: {len(all_links)}")
    
    if len(all_links) > 0:
        print("\nFirst 10 links:")
        for i, link in enumerate(all_links[:10], 1):
            text = link.get_text(strip=True)[:50]
            href = link.get('href', '')[:60]
            print(f"{i}. {text}")
            if href:
                print(f"   -> {href}")
    else:
        print("\nNo links found!")
        print(f"Content length: {len(response.content)} bytes")
        print(f"Content preview: {response.text[:300]}")

except Exception as e:
    print(f"Error: {e}")
