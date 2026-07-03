import requests
from bs4 import BeautifulSoup


def fetch_web_page(url):
    """Fetches raw text content from a given URL, stripping HTML tags."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        
        for element in soup(["script", "style", "header", "footer", "nav"]):
            element.extract()

        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        print(f"Scraping Error: {e}")
        return None