from googleapiclient.discovery import build
from google.cloud import pubsub_v1
import json
import time
from datetime import datetime

API_KEY = "YOUR_YOUTUBE_API_KEY"
PROJECT_ID = "your-gcp-project"
TOPIC_ID = "youtube-analytics-topic"
VIDEO_ID = "VIDEO_ID"

youtube = build('youtube', 'v3', developerKey=API_KEY)
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

def fetch_video_stats():
    request = youtube.videos().list(
        part="statistics",
        id=VIDEO_ID
    )
    response = request.execute()
    stats = response['items'][0]['statistics']

    return {
        "video_id": VIDEO_ID,
        "views": int(stats.get("viewCount", 0)),
        "likes": int(stats.get("likeCount", 0)),
        "comments": int(stats.get("commentCount", 0)),
        "fetched_at": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    while True:
        data = fetch_video_stats()
        publisher.publish(topic_path, json.dumps(data).encode("utf-8"))
        print("Published:", data)
        time.sleep(1800)
