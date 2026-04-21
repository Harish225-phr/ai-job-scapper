from dynamic_scraper import DynamicJobScraper

scraper = DynamicJobScraper()

# Test some URLs
test_urls = [
    "https://upsc.gov.in/examination",
    "https://upsc.gov.in",
    "http://example.com",
    "https://ssc.nic.in",
    "#main-content",
    "javascript:void(0)"
]

print("Testing URL filtering:")
for url in test_urls:
    result = scraper._is_official_link(url)
    print(f"  {url}: {result}")
