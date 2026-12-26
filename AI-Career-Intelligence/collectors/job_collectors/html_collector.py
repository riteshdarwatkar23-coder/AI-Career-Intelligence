import requests
from bs4 import BeautifulSoup

def collect_jobs():
    url = "https://example.com"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    html = response.text
    soup = BeautifulSoup(html, "html.parser")
    page_title = soup.title.get_text(strip=True)
    return page_title


