import re
import time
from collections import Counter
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
        cleaned_text = cleaner(text)
        page[current_url] = cleaned_text
        
        tokens = get_token_words(text)
        print(tokens)

        for link in internal_links:
            if link in queue or link in visited:
                continue

            queue.append(link)

        time.sleep(1)
    return page


def cleaner(text):
    cleaned_text = re.sub(r"[^\w\s]", "", text)
    cleaned_text = re.sub(r"\s+", " ", cleaned_text).strip()
    return cleaned_text.lower()

def get_token_words(text):
    STOP_WORDS = {
        # Articles, conjunctions & prepositions
        "a", "an", "the", "and", "but", "or", "nor", "for", "yet", "so",
        "in", "on", "at", "to", "from", "by", "with", "about", "against",
        "between", "into", "through", "during", "before", "after", "above",
        "below", "up", "down", "of", "off", "over", "under", "again", "further",
        "then", "once", "as", "until", "while",

        # Pronouns
        "i", "me", "my", "myself", "we", "our", "ours", "ourselves",
        "you", "your", "yours", "yourself", "yourselves",
        "he", "him", "his", "himself", "she", "her", "hers", "herself",
        "it", "its", "itself", "they", "them", "their", "theirs", "themselves",
        "what", "which", "who", "whom", "this", "that", "these", "those",

        # Auxiliary & common verbs
        "am", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "having", "do", "does", "did", "doing",
        "can", "could", "will", "would", "shall", "should", "may", "might", "must",

        # Common adverbs, negations & contractions (with and without apostrophes)
        "not", "no", "very", "too", "also", "just", "only", "own", "same",
        "than", "now", "here", "there", "when", "where", "why", "how",
        "all", "any", "both", "each", "few", "more", "most", "other", "some", "such",
        "dont", "don't", "doesnt", "doesn't", "didnt", "didn't",
        "isnt", "isn't", "arent", "aren't", "wasnt", "wasn't", "werent", "weren't",
        "havent", "haven't", "hasnt", "hasn't", "hadnt", "hadn't",
        "wont", "won't", "wouldnt", "wouldn't", "cant", "can't", "couldnt", "couldn't",
        "shouldnt", "shouldn't", "im", "i'm", "youre", "you're", "hes", "he's",
        "shes", "she's", "it's", "we're", "theyre", "they're",
        "ive", "i've", "youve", "you've", "weve", "we've", "theyve", "they've"
    }
    cleaned_word = cleaner(text)
    tokens = [word for word in cleaned_word.split() if word not in STOP_WORDS]
    word_count = Counter(tokens)
    return word_count


if __name__ == "__main__":
    url = "https://webscraper.io/test-sites"
    pages = crawl(url,1)

    # print("\n==========================")
    # print("     Scraping Result")
    # print("==========================")

    # for i, (url, text) in enumerate(pages.items(), start=1):
    #     print(f"({i}). Url: {url} \nText: {text.strip()}\n")

    # data = fetch(url)
    # soup = BeautifulSoup(data, "lxml")

    # internal_links, external_links = get_links(soup, url)

    # print("\nInternal Links.")
    # for link in internal_links:
    #     print(link)

    # print("\nExternal Links")
    # for link in external_links:
    #     print(link)
