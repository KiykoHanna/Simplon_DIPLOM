
import re

import requests
from bs4 import BeautifulSoup

from logger_config import logger

HEADERS = {"User-Agent": "DiplomeVeille/1.0"}

KEYWORDS = {
    "Intelligence artificielle": [
        "intelligence artificielle",
        "système d'ia",
        "systèmes d'ia",
        "ia générative",
        "apprentissage automatique",
        "machine learning",
        "deep learning",
    ],
    "Video surveillance": [
        "vidéosurveillance",
        "vidéoprotection",
        "caméra intelligente",
        "caméras intelligentes",
        "analyse vidéo",
        "analyse d'images",
        "reconnaissance faciale",
        "reconnaissance d'images",
    ],
    "Biométrie": [
        "données biométriques",
        "biométrie",
        "identification biométrique",
        "authentification biométrique",
    ],
    "RGPD et IA": [
        "rgpd",
        "ai act",
        "règlement sur l'intelligence artificielle",
        "règlement européen sur l'ia",
    ],
}


def is_relevant(article):
    title = article["title"].lower()
    text = article["summary"].lower()

    direct_terms = (
        KEYWORDS["Intelligence artificielle"]
        + KEYWORDS["Video surveillance"]
        + KEYWORDS["Biométrie"]
    )

    if any(term in title for term in direct_terms):
        return True

    regulatory_terms = KEYWORDS["RGPD et IA"]
    technical_terms = direct_terms

    has_regulation = any(term in text for term in regulatory_terms)
    has_technical_topic = any(term in text for term in technical_terms)

    return has_regulation and has_technical_topic


def extract_article(article, session):
    response = session.get(article["link"], timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    main = soup.find("main")

    if not main:
        raise ValueError("Conteneur main introuvable")

    for tag in main.select("nav, footer, script, style"):
        tag.decompose()

    title_tag = main.find("h1")
    title = (
        title_tag.get_text(" ", strip=True)
        if title_tag else article["title"]
    )

    content = main.get_text(" ", strip=True)
    content = re.sub(r"\s+", " ", content)

    return {
        "title": title,
        "link": article["link"],
        "category": "RGPD",
        "summary": content,
    }


def process_cnil(articles):
    session = requests.Session()
    session.headers.update(HEADERS)

    enriched = []

    for article in articles:
        try:
            enriched.append(extract_article(article, session))
        except (requests.RequestException, ValueError) as error:
            logger.warning(f"Erreur CNIL {article['link']}: {error}")

    return [article for article in enriched if is_relevant(article)]
