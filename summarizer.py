import re
import time
from google import genai
from google.genai import errors
from config import log


def clean_html_output(raw_text: str) -> str:
    """Verwijdert eventuele ```html ... ``` codeblokken rond het antwoord van het model."""
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(?:html)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def generate_digest_html(
    api_key: str,
    models: list[str],
    articles: list[str],
    mode: str,
    max_rounds: int = 10,
    wait_seconds: int = 60,
) -> tuple[str, str]:
    """Geeft (body_html, gebruikt_model) terug."""
    client = genai.Client(api_key=api_key)
    timeframe = "afgelopen 24 uur" if mode == "daily" else "afgelopen week"
    news_blob = "\n".join(articles)

    prompt = f"""
Je bent een senior tech-analist. Maak op basis van onderstaande nieuwsitems uit de {timeframe} een overzicht voor een software developer in drie categorieën:
1. Software Development
2. Cybersecurity
3. Tech Algemeen

Kies per categorie de 3-5 belangrijkste items.
Lever het antwoord uitsluitend als nette HTML-fragmenten (zonder ```html codeblokken en zonder <html>/<body> tags).

Gebruik deze structuur voor elke categorie:
- Een categorie-kop met `<h2 style="margin:24px 0 12px 0; font-size:17px; color:#0f172a; border-bottom:2px solid #e2e8f0; padding-bottom:6px;">Categorienaam</h2>`
- Voor elk nieuwsitem een blok met:
  `<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #2563eb; border-radius:6px;">`
  met daarin:
  `<div style="font-weight:700; font-size:15px; color:#111827; margin-bottom:4px;">Titel</div>`
  `<div style="font-size:14px; color:#374151; margin-bottom:6px;">Samenvatting in 2 zinnen waarom dit relevant is voor een developer.</div>`
  `<a href="URL" style="font-size:13px; color:#2563eb; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>`
  `</div>`

Gebruik alleen echte URL's uit de aangeleverde lijst. Schrijf de teksten in het Nederlands (behoud gangbare Engelse vaktermen).

Nieuwsitems:
{news_blob}
"""

    for round_num in range(1, max_rounds + 1):
        for model_name in models:
            try:
                log(f"Ronde {round_num}/{max_rounds}: verzoek sturen naar {model_name}...")
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )
                log(f"Gelukt met {model_name}!")
                return clean_html_output(response.text), model_name
            except errors.APIError as e:
                log(f"Fout bij {model_name} (code {e.code}): {e.message}")
                if e.code in (404, 429, 500, 502, 503, 504):
                    continue
                raise

        if round_num < max_rounds:
            log(f"Alle modellen bezet of gelimiteerd. Wacht {wait_seconds}s voor ronde {round_num + 1}...")
            time.sleep(wait_seconds)

    log("ERROR: Geen enkel model gaf een bruikbaar antwoord.")
    raise RuntimeError("Geen van de modellen was beschikbaar na meerdere pogingen.")