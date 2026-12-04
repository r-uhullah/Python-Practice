import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


def fetch(url):
    response = requests.get(url)
    response.raise_for_status()
    data = BeautifulSoup(response.content, "lxml")

    return data


def get_links(soup, url):
    base_domain = urlparse(url).netloc

    internal_links = set()
    external_links = set()

    for tag in soup.find_all("a", href=True):
        full_link = urljoin(url, tag["href"])
        parsed = urlparse(full_link)

        if parsed.scheme not in ("http", "https"):
            continue

        clean_url = full_link.split("#")[0]

        if parsed.netloc == base_domain:
            internal_links.add(clean_url)
        else:
            external_links.add(clean_url)

    return (internal_links, external_links)


def crawl(start_url, max_pages=5):
    queue = [start_url]
    visited = set()
    page = {}

    while queue and len(visited) < max_pages:
        current_url = queue.pop(0)

        if current_url in visited:
            continue

        visited.add(current_url)
        print(f"Crawling: {current_url}...")

        soup = fetch(current_url)
        internal_links, _ = get_links(soup, current_url)

        for junk in soup(["script", "style"]):
            junk.decompose()

        text = soup.get_text(separator=" ", strip=True)
        page[current_url] = text

        for link in internal_links:
            if link in queue or link in visited:
                continue

            queue.append(link)

        time.sleep(1)
    return page


if __name__ == "__main__":
    url = "https://webscraper.io/test-sites"
    pages = crawl(url)

    print("\n==========================")
    print("     Scraping Result")
    print("==========================")

    for i, (url, text) in enumerate(pages.items(), start=1):
        print(f"({i}). Url: {url} \nText: {text.strip()}\n")

    # data = fetch(url)
    # soup = BeautifulSoup(data, "lxml")

    # internal_links, external_links = get_links(soup, url)

    # print("\nInternal Links.")
    # for link in internal_links:
    #     print(link)

    # print("\nExternal Links")
    # for link in external_links:
    #     print(link)
