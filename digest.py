import os
import smtplib
import time
from email.mime.text import MIMEText
from datetime import datetime, timedelta, timezone
import feedparser
from google import genai
from google.genai import errors

# 1. Configuratie
MODE = os.getenv("DIGEST_MODE", "daily")  # "daily" of "weekly"
HOURS_BACK = 24 if MODE == "daily" else 168

# Meerdere gratis modellen als fallback als er één overbelast is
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

# 2. Verzamel recente artikelen
cutoff = datetime.now(timezone.utc) - timedelta(hours=HOURS_BACK)
articles = []

for url in FEEDS:
    feed = feedparser.parse(url)
    for entry in feed.entries[:25]:
        published = entry.get("published_parsed") or entry.get("updated_parsed")
        if published:
            pub_dt = datetime(*published[:6], tzinfo=timezone.utc)
            if pub_dt < cutoff:
                continue
        articles.append(f"- {entry.title} ({entry.link})")

news_blob = "\n".join(articles[:80])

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
max_rounds = 10  # Tot 10 rondes alle modellen langsgaan (~15 minuten max)

for round_num in range(1, max_rounds + 1):
    for model_name in MODELS:
        try:
            print(f"Ronde {round_num}: proberen met {model_name}...")
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            print(f"Gelukt met {model_name}!")
            break
        except errors.APIError as e:
            print(f"Fout bij {model_name} ({e.code}): {e.message}")
            if e.code in (404, 429, 500, 502, 503, 504):
                continue
            raise

    if response is not None:
        break

    if round_num < max_rounds:
        wait_seconds = 60
        print(f"Alle modellen bezet. Wacht {wait_seconds} seconden voor volgende poging...")
        time.sleep(wait_seconds)

if response is None:
    raise RuntimeError("Geen van de modellen was beschikbaar na meerdere pogingen.")

# 4. Verstuur van je nieuwe Gmail naar je school-e-mail
sender = os.environ["GMAIL_USER"]
password = os.environ["GMAIL_APP_PASSWORD"]
recipient = os.environ["RECIPIENT_EMAIL"]

msg = MIMEText(response.text, "plain", "utf-8")
msg["Subject"] = f"{'Ochtendbriefing' if MODE == 'daily' else 'Weekoverzicht'} Dev, Security & Tech"
msg["From"] = sender
msg["To"] = recipient

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    server.send_message(msg)
    print("E-mail succesvol verzonden!")