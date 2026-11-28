import json
from bs4 import BeautifulSoup
import requests
from urllib.parse import urldefrag, urljoin, urlparse
""" 
Crawler 2.0

Copyright Gadget Studios 2026, All rights reserved
"""
url = [
    "https://stenoip.com",
    "https://quotes.toscrape.com",
    "https://books.toscrape.com",
    "https://scrapethissite.com",
    "https://webscraper.io",
    # "https://kinsta.com/blog/crawler-list/#1-googlebot",
    "https://wikipedia.org"
]



print("Search anything in Oodles")
question = input("Search:")

def crawl_and_index():
    # Define headers with a standard browser User-Agent string
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    
        
        search_results = {
            "total": 0,
            "page": 1,
            "pageSize": 10,
            "items": []
        }
        max_links_per_page = 200
        max_depth = 1
        crawl_queue = [(urldefrag(page_url).url, 0) for page_url in url]
        queued_urls = {page_url for page_url, _ in crawl_queue}

        for page_url, depth in crawl_queue:

            # Pass the headers dictionary into requests.get
            result = requests.get(page_url, headers=headers)


            doc = BeautifulSoup(result.text, "html.parser")
            
            title = doc.title
            page_text = doc.get_text()
            
            if depth < max_depth:
                links = doc.find_all("a", href=True)
                current_host = urlparse(page_url).netloc.lower()
                links_added = 0
                for i in range(len(links)):
                    if links_added >= max_links_per_page:
                        break

                    link = links[i]
                    sub_url = urldefrag(urljoin(page_url, link["href"])).url
                    parsed_sub_url = urlparse(sub_url)
                    if (
                        parsed_sub_url.scheme in ("http", "https")
                        and parsed_sub_url.netloc.lower() == current_host
                        and sub_url not in queued_urls
                    ):
                        url.append(sub_url)
                        crawl_queue.append((sub_url, depth + 1))
                        queued_urls.add(sub_url)
                        links_added += 1

    
            
            clean_title = doc.title.string.strip() if doc.title and doc.title.string else "Untitled"

            search_results["items"].append({
                "title": clean_title,
                "url": page_url,
                "snippet": page_text.strip().replace("\n", " ")[:150] + "...",
                "full_text": " ".join(page_text.lower().split())
            })

            # Increment the total count using simple addition
            search_results["total"] = search_results["total"] + 1

               
            print("Saved and crawled " + str(title) + "!")
    
        # Save the completed dictionary into index.json after the loop finishes
        with open("index.json", "w") as f:
            json.dump(search_results, f, indent=4)
            print("\nResults successfully saved to index.json!")

        

        

# crawl_and_index();

def search():
    with open("index.json", "r") as json_file:
        index = json.load(json_file)

    query_words = question.lower().split()
    buckets = {}

    for i in range(len(index["items"])):
        item = index["items"][i]
        text = (item["title"] + " " + item["snippet"]).lower()
        words = text.replace("<title>", "").replace("</title>", "").split()

        count = 0
        for q in range(len(query_words)):
            for w in range(len(words)):
                if query_words[q] == words[w]:
                    count += 1
                    break

        if count != 0:
            if count not in buckets:
                buckets[count] = []
            buckets[count].append(item)

    if len(buckets) == 0:
        print("No results found.")
        return

    scores = sorted(buckets.keys(), reverse=True)
    for s in range(len(scores)):
        score = scores[s]
        for j in range(len(buckets[score])):
            item = buckets[score][j]
            print("[" + str(score) + " matches] " + item["title"] + " - " + item["url"])


    
    
        






search()