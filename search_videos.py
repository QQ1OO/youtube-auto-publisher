
import json
import urllib.parse
from datetime import datetime, timezone
from yt_dlp import YoutubeDL

QUERIES = [
    "funny cartoon shorts for kids",
    "cute animal shorts",
    "educational shorts for children",
    "kids animation short stories",
    "funny family friendly shorts",
]

MIN_DURATION = 15
MAX_DURATION = 180

def search_youtube(query):
    results = []
    options = {
        "extract_flat": True,
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
    }

    try:
        with YoutubeDL(options) as ydl:
            data = ydl.extract_info(
                f"ytsearch20:{query}",
                download=False
            )

        for item in data.get("entries", []):
            if not item:
                continue

            duration = item.get("duration")
            video_id = item.get("id")

            if not video_id or not duration:
                continue

            if not MIN_DURATION <= duration <= MAX_DURATION:
                continue

            results.append({
                "platform": "YouTube",
                "title": item.get("title"),
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "duration": duration,
                "license_status": "unverified",
                "permission": "not_confirmed",
                "approved_for_upload": False,
            })

    except Exception as error:
        print(f"Search error: {error}")

    return results


def main():
    results = []
    seen_urls = set()

    for query in QUERIES:
        print(f"Searching: {query}")

        for video in search_youtube(query):
            if video["url"] not in seen_urls:
                seen_urls.add(video["url"])
                results.append(video)

        results.append({
            "platform": "TikTok",
            "query": query,
            "search_url": (
                "https://www.tiktok.com/search?q="
                + urllib.parse.quote(query)
            ),
            "license_status": "unverified",
            "permission": "not_confirmed",
            "approved_for_upload": False,
        })

    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_results": len(results),
        "results": results,
    }

    with open("search_results.json", "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)

    print(f"Finished. Unique results: {len(results)}")


if __name__ == "__main__":
    main()
