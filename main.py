import json
from bs4 import BeautifulSoup
import requests
from urllib.parse import urldefrag, urljoin, urlparse
""" 
OODLESBOT PYTHON 1.0

Copyright Stenoip Company 2026, All rights reserved
"""
url = [
    "https://stenoip.com",
    "https://quotes.toscrape.com",
    "https://books.toscrape.com",
    "https://scrapethissite.com",
    "https://webscraper.io",
    "https://kinsta.com/blog/crawler-list/#1-googlebot"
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

    
            
            search_results["items"].append({
                "title": str(title),
                "url": page_url,
                "snippet": page_text.strip().replace("\n", " ")[:150] + "..."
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

    # print(index)

    
    for i in range(len(index["items"])):
        print(" ")
        page_title = index["items"][i]["title"]
    
        
        if question.lower() in page_title.lower():
            print("Found it at!")
            print(page_title)
            
           
            
        else:
            print(" ")
    
    
        






search()