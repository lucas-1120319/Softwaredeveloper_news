import os
import smtplib
import time
from email.mime.text import MIMEText
from datetime import datetime, timedelta, timezone
import feedparser
from google import genai
from google.genai import errors


def log(message: str) -> None:
    timestamp = datetime.now(timezone.utc).strftime("%H:%M:%S")
    print(f"[{timestamp} UTC] {message}", flush=True)


# 1. Configuratie
MODE = os.getenv("DIGEST_MODE", "daily")  # "daily" of "weekly"
HOURS_BACK = 24 if MODE == "daily" else 168

MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
]

FEEDS = [
    "https://hnrss.org/frontpage",
    "https://lobste.rs/rss",
    "https://www.bleepingcomputer.com/feed/",
    "https://feeds.feedburner.com/TheHackersNews",
    "https://feeds.feedburner.com/tweakers/mixed",
]

log(f"Start digest (mode={MODE}, hours_back={HOURS_BACK})")

# 2. Verzamel recente artikelen
cutoff = datetime.now(timezone.utc) - timedelta(hours=HOURS_BACK)
articles = []

for url in FEEDS:
    log(f"Feed ophalen: {url}")
    feed = feedparser.parse(url)
    added_for_feed = 0
    for entry in feed.entries[:25]:
        published = entry.get("published_parsed") or entry.get("updated_parsed")
        if published:
            pub_dt = datetime(*published[:6], tzinfo=timezone.utc)
            if pub_dt < cutoff:
                continue
        articles.append(f"- {entry.title} ({entry.link})")
        added_for_feed += 1
    log(f"  -> {added_for_feed} recente items gevonden")

selected_articles = articles[:80]
log(f"Totaal {len(selected_articles)} items geselecteerd voor samenvatting")

news_blob = "\n".join(selected_articles)

# 3. Laat Gemini het overzicht maken (met model-fallback en geduldige retry)
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

timeframe = "afgelopen 24 uur" if MODE == "daily" else "afgelopen week"
prompt = f"""
Je bent een senior tech-analist. Maak op basis van onderstaande nieuwsitems uit de {timeframe} een overzicht voor een software developer in drie categorieën:
1. Software Development
2. Cybersecurity
3. Tech Algemeen

Kies per categorie de 3-5 belangrijkste items. Geef per item een vetgedrukte titel, een korte samenvatting (2 zinnen) waarom dit relevant is voor een developer, en de link. Schrijf in het Nederlands.

Nieuwsitems:
{news_blob}
"""

response = None
max_rounds = 10

for round_num in range(1, max_rounds + 1):
    for model_name in MODELS:
        try:
            log(f"Ronde {round_num}/{max_rounds}: verzoek sturen naar {model_name}...")
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            log(f"Gelukt met {model_name}!")
            break
        except errors.APIError as e:
            log(f"Fout bij {model_name} (code {e.code}): {e.message}")
            if e.code in (404, 429, 500, 502, 503, 504):
                continue
            raise

    if response is not None:
        break

    if round_num < max_rounds:
        wait_seconds = 60
        log(f"Alle modellen bezet of gelimiteerd. Wacht {wait_seconds}s voor ronde {round_num + 1}...")
        time.sleep(wait_seconds)

if response is None:
    log("ERROR: Geen enkel model gaf een bruikbaar antwoord.")
    raise RuntimeError("Geen van de modellen was beschikbaar na meerdere pogingen.")

# 4. Verstuur van je nieuwe Gmail naar je school-e-mail
sender = os.environ["GMAIL_USER"]
password = os.environ["GMAIL_APP_PASSWORD"]
recipient = os.environ["RECIPIENT_EMAIL"]

log(f"E-mail voorbereiden voor {recipient}...")
msg = MIMEText(response.text, "plain", "utf-8")
msg["Subject"] = f"{'Ochtendbriefing' if MODE == 'daily' else 'Weekoverzicht'} Dev, Security & Tech"
msg["From"] = sender
msg["To"] = recipient

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    log("Inloggen op Gmail SMTP...")
    server.login(sender, password)
    log("E-mail verzenden...")
    server.send_message(msg)
    log("E-mail succesvol verzonden!")