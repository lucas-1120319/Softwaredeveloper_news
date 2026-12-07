from datetime import datetime, timedelta, timezone
import feedparser
from config import log


def fetch_recent_articles(
    feeds: list[str],
    hours_back: int,
    max_per_feed: int = 25,
    max_total: int = 80,
) -> list[str]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours_back)
    articles: list[str] = []

    for url in feeds:
        log(f"Feed ophalen: {url}")
        feed = feedparser.parse(url)
        added_for_feed = 0

        for entry in feed.entries[:max_per_feed]:
            published = entry.get("published_parsed") or entry.get("updated_parsed")
            if published:
                pub_dt = datetime(*published[:6], tzinfo=timezone.utc)
                if pub_dt < cutoff:
                    continue

            articles.append(f"- {entry.title} ({entry.link})")
            added_for_feed += 1

        log(f"  -> {added_for_feed} recente items gevonden")

    selected = articles[:max_total]
    log(f"Totaal {len(selected)} items geselecteerd voor samenvatting")
    return selected