
import json
import urllib.parse
from datetime import datetime, timezone

from yt_dlp import YoutubeDL

QUERIES = [
    "funny cartoon for kids",
    "educational videos for children",
    "animal videos for kids",
    "kids animation stories",
    "funny family friendly videos",
]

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
                f"ytsearch10:{query}",
                download=False
            )

        for item in data.get("entries", []):
            if not item:
                continue

            video_id = item.get("id")
            if not video_id:
                continue

            results.append({
                "platform": "YouTube",
                "title": item.get("title"),
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "duration": item.get("duration"),
                "license_status": "unverified",
                "permission": "not_confirmed",
            })

    except Exception as error:
        print(f"YouTube search error: {error}")

    return results


def tiktok_search_link(query):
    return {
        "platform": "TikTok",
        "query": query,
        "search_url": (
            "https://www.tiktok.com/search?q="
            + urllib.parse.quote(query)
        ),
        "license_status": "unverified",
        "permission": "not_confirmed",
    }


def main():
    all_results = []

    for query in QUERIES:
        print(f"Searching: {query}")

        all_results.extend(search_youtube(query))
        all_results.append(tiktok_search_link(query))

    output = {
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "total_results": len(all_results),
        "results": all_results,
    }

    with open(
        "search_results.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            output,
            file,
            ensure_ascii=False,
            indent=2
        )

    print(f"Finished. Results: {len(all_results)}")


if __name__ == "__main__":
    main()
