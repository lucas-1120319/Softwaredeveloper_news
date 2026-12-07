import os
from datetime import datetime, timezone

MODE = os.getenv("DIGEST_MODE", "daily")  # "daily" of "weekly"
USE_MOCK_DATA = os.getenv("USE_MOCK_DATA", "false").lower() in ("1", "true", "yes")
HOURS_BACK = 24 if MODE == "daily" else 168

MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
]

FEEDS = [
    "https://hnrss.org/frontpage",
    "https://lobste.rs/rss",
    "https://www.bleepingcomputer.com/feed/",
    "https://feeds.feedburner.com/TheHackersNews",
    "https://feeds.feedburner.com/tweakers/mixed",
]

MAX_ITEMS_PER_FEED = 25
MAX_TOTAL_ARTICLES = 80
MAX_RETRY_ROUNDS = 10
RETRY_WAIT_SECONDS = 60


def log(message: str) -> None:
    timestamp = datetime.now(timezone.utc).strftime("%H:%M:%S")
    print(f"[{timestamp} UTC] {message}", flush=True)