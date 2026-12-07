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

# 3. Laat Gemini het overzicht maken (met automatische retry bij tijdelijke drukte)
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
for attempt in range(4):
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
        )
        break
    except errors.APIError as e:
        if e.code in (429, 500, 502, 503, 504) and attempt < 3:
            wait_seconds = 10 * (attempt + 1)
            print(f"Tijdelijke API-fout ({e.code}), over {wait_seconds}s opnieuw proberen...")
            time.sleep(wait_seconds)
        else:
            raise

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