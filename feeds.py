from datetime import datetime, timedelta, timezone
import re
import feedparser
from config import log


def _clean_text(raw: str) -> str:
    text = re.sub(r"<[^>]+>", " ", raw or "")
    return re.sub(r"\s+", " ", text).strip()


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

            title = _clean_text(entry.get("title", ""))
            link = (entry.get("link") or "").strip()
            summary = _clean_text(entry.get("summary", ""))
            extra = f" | info: {summary[:160]}" if summary else ""

            articles.append(f"- {title} ({link}){extra}")
            added_for_feed += 1

        log(f"  -> {added_for_feed} recente items gevonden")

    selected = articles[:max_total]
    log(f"Totaal {len(selected)} items geselecteerd voor samenvatting")
    return selected