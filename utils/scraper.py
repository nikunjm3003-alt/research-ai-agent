import trafilatura

def scrape_urls(urls):

    result = []

    for url in urls:
        html = trafilatura.fetch_url(url)
        if html is None:
            continue

        text = trafilatura.extract(html)
        if text is None:
            continue

        result.append((url, text))
    
    return result

# if __name__ == "__main__":
#     from searcher import get_url
#     urls = get_url("quantum computing")
#     results = scrape_urls(urls)
#     for url, text in results:
#         print(url)
#         print(text[:200])
#         print("---")