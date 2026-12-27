
import json
import os
from pathlib import Path
from yt_dlp import YoutubeDL

INPUT_FILE = "search_results.json"
OUTPUT_DIR = Path("downloads")
MIN_DURATION = 15
MAX_DURATION = 180

OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError("search_results.json not found")

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    videos = data.get("results", [])
    youtube_videos = [
        item for item in videos
        if item.get("platform") == "YouTube"
        and item.get("url")
        and MIN_DURATION <= (item.get("duration") or 0) <= MAX_DURATION
    ]

    options = {
        "format": "best[height<=1080]/best",
        "outtmpl": str(OUTPUT_DIR / "%(id)s.%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": False,
        "ignoreerrors": True,
        "continuedl": True,
        "retries": 3,
    }

    successful = 0
    failed = 0

    with YoutubeDL(options) as ydl:
        for video in youtube_videos:
            url = video["url"]
            video_id = url.split("v=")[-1].split("&")[0]
            print(f"Downloading: {video.get('title', video_id)}")

            try:
                result = ydl.download([url])
                if result == 0:
                    successful += 1
                else:
                    failed += 1
            except Exception as error:
                print(f"Download failed: {error}")
                failed += 1

    report = {
        "total": len(youtube_videos),
        "successful": successful,
        "failed": failed,
    }

    with open("download_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)

    print("Download process finished.")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
