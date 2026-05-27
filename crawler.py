import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

visited = set()

def crawl(url):
    urls = []

    try:
        response = requests.get(url, timeout=15)
        soup = BeautifulSoup(response.text, "html.parser")

        for link in soup.find_all("a"):
            href = link.get("href")

            if href:
                full_url = urljoin(url, href)

                if full_url not in visited:
                    visited.add(full_url)
                    urls.append(full_url)

        return urls

    except Exception as e:
        print(f"[-] Crawl Error: {e}")
        return []
