import requests
from bs4 import BeautifulSoup
import urllib.parse

def get_chapter_urls(toc_url, headers=None, start=0, limit=100):
    """
    Fetch chapter URLs from the table of contents page in batches.
    Returns a list of absolute URLs from start to start+limit.
    """
    if headers is None:
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
        }
    print(f"Fetching table of contents: {toc_url}")
    r = requests.get(toc_url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    catalog_div = soup.find("div", id="morelist")
    chapter_links = catalog_div.select("ul li a")
    chapter_urls = [link.get("href") for link in chapter_links if link.get("href")]
    chapter_urls = [url if url.startswith("http") else urllib.parse.urljoin(toc_url, url) for url in chapter_urls]

    total = len(chapter_urls)
    batch = chapter_urls[start:start+limit]
    print(f"Found {total} chapters. Returning chapters {start+1} to {start+len(batch)}.")
    return batch
