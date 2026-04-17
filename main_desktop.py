
import os
import time
import requests
from secrets import YOUTUBE_API_KEY

CHANNEL_ID = "UCnKJ-ERcOd3wTpG7gA5OI_g"
POLL_INTERVAL = 10

def check_status() -> bool:
    if not YOUTUBE_API_KEY:
        raise RuntimeError("YOUTUBE_API_KEY is not set in the environment.")

    response = requests.get(
        "https://www.googleapis.com/youtube/v3/search",
        params={
            "part": "snippet",
            "channelId": CHANNEL_ID,
            "eventType": "live",
            "type": "video",
            "maxResults": 1,
            "key": YOUTUBE_API_KEY,
        },
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    items = data.get("items", [])
    if items:
        latest = items[0]
        title = latest.get("snippet", {}).get("title", "<untitled>")
        video_id = latest.get("id", {}).get("videoId")
        print(f"[{time.strftime('%H:%M:%S')}] STATUS: LIVE! - {title}")
        # if video_id:
        #     print(f"https://www.youtube.com/watch?v={video_id}")
        return True

    print(f"[{time.strftime('%H:%M:%S')}] STATUS: Offline")
    return False


def main() -> None:
    print(f"Starting poll for channel {CHANNEL_ID} every {POLL_INTERVAL}s...")
    while True:
        try:
            check_status()
        except requests.HTTPError as exc:
            body = exc.response.text if exc.response is not None else str(exc)
            print(f"API error: {body}")
        except Exception as exc:
            print(f"Error: {exc}")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
