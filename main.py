import os
from config import (
    FEEDS,
    HOURS_BACK,
    MAX_ITEMS_PER_FEED,
    MAX_RETRY_ROUNDS,
    MAX_TOTAL_ARTICLES,
    MODE,
    MODELS,
    RETRY_WAIT_SECONDS,
    USE_MOCK_DATA,
    log,
)
from feeds import fetch_recent_articles
from mailer import send_digest_email
from mock_data import MOCK_ARTICLE_COUNT, MOCK_BODY_HTML, MOCK_MODEL_NAME
from summarizer import generate_digest_html


def main() -> None:
    log(f"Start digest (mode={MODE}, mock={USE_MOCK_DATA})")

    if USE_MOCK_DATA:
        log("TESTMODUS ACTIEF: mock_data wordt gebruikt (0 AI-tokens verbruikt).")
        body_html = MOCK_BODY_HTML
        model_used = MOCK_MODEL_NAME
        article_count = MOCK_ARTICLE_COUNT
    else:
        articles = fetch_recent_articles(
            feeds=FEEDS,
            hours_back=HOURS_BACK,
            max_per_feed=MAX_ITEMS_PER_FEED,
            max_total=MAX_TOTAL_ARTICLES,
        )
        article_count = len(articles)

        body_html, model_used = generate_digest_html(
            api_key=os.environ["GEMINI_API_KEY"],
            models=MODELS,
            articles=articles,
            mode=MODE,
            max_rounds=MAX_RETRY_ROUNDS,
            wait_seconds=RETRY_WAIT_SECONDS,
        )

    is_daily = MODE == "daily"
    prefix = "[TEST] " if USE_MOCK_DATA else ""
    subject = f"{prefix}{'Ochtendbriefing' if is_daily else 'Weekoverzicht'} — Dev, Security & Tech"
    subtitle = "Dagelijkse Briefing (24u)" if is_daily else "Wekelijks Overzicht (7d)"

    send_digest_email(
        sender=os.environ["GMAIL_USER"],
        password=os.environ["GMAIL_APP_PASSWORD"],
        recipient=os.environ["RECIPIENT_EMAIL"],
        subject=subject,
        subtitle=subtitle,
        body_html=body_html,
        model_used=model_used,
        article_count=article_count,
    )


if __name__ == "__main__":
    main()