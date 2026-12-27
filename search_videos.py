
import json
import urllib.parse
import urllib.request

QUERIES = [
    "kids animation",
    "funny cartoon for children",
    "educational videos for kids",
    "nursery rhymes",
]

def search_youtube(query):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
    return {
        "platform": "YouTube",
        "query": query,
        "search_url": url,
        "status": "requires_license_verification"
    }

def search_tiktok(query):
    url = "https://www.tiktok.com/search?q=" + urllib.parse.quote(query)
    return {
        "platform": "TikTok",
        "query": query,
        "search_url": url,
        "status": "requires_permission_verification"
    }

results = []

for query in QUERIES:
    results.append(search_youtube(query))
    results.append(search_tiktok(query))

with open("search_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=2)

print(f"Created {len(results)} search links.")
