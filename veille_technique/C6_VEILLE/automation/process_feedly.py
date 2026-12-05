
import json
import re
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

from logger_config import logger

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "articles_feedly.json"
ALL_FILE = BASE_DIR / "articles_enriched.json"
RELEVANT_FILE = BASE_DIR / "articles_relevant.json"


KEYWORDS = {
    "Multi-Object Tracking": [
        "multi-object tracking",
        "multiple object tracking",
        "multi object tracking",
        "multi-target tracking",
        "multi target tracking",
        "visual object tracking",
        "single-object tracking",
        "single object tracking",
        "object tracking",
        "multi-object fusion",
        "data association",
        "identity tracking",
    ],
    "Temporal Analysis et Temporal Features": [
        "trajectory analysis",
        "trajectory modeling",
        "trajectory modelling",
        "trajectory forecasting",
        "temporal analysis",
        "temporal features",
        "spatio-temporal features",
        "spatiotemporal features",
        "temporal modeling",
        "temporal modelling",
        "temporal dynamics",
        "motion patterns",
        "object trajectories",
        "trajectory representation",
        "motion analysis",
    ],
    "Motion Prediction": [
        "motion prediction",
        "human motion prediction",
        "trajectory prediction",
        "motion forecasting",
        "human trajectory prediction",
        "pose forecasting",
        "motion anticipation",
        "future trajectory",
        "future motion",
        "trajectory forecasting",
        "movement prediction",
    ],
}


def classify_article(article):
    text = (
        article.get("title", "") + " "
        + article.get("abstract", "")
    ).lower()

    return [
        category
        for category, keywords in KEYWORDS.items()
        if any(keyword in text for keyword in keywords)
    ]



def extract_article(article):
    response = requests.get(
        article["link"],
        headers={"User-Agent": "DiplomeVeille/1.0"},
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    title_tag = soup.select_one("h1.title")
    abstract_tag = soup.select_one("blockquote.abstract")

    title = (
        title_tag.get_text(" ", strip=True)
        if title_tag else article["title"]
    )
    abstract = (
        abstract_tag.get_text(" ", strip=True)
        if abstract_tag else ""
    )

    title = re.sub(r"^Title:\s*", "", title)
    abstract = re.sub(r"^Abstract:\s*", "", abstract)

    return {
        "title": title,
        "link": article["link"],
        "abstract": abstract,
    }



def main():
    articles = [
        article
        for article in json.loads(
            INPUT_FILE.read_text(encoding="utf-8")
        )
        if article["category"] == "MOT"
    ]
    enriched = []

    for article in articles:
        try:
            result = extract_article(article)
            result["topics"] = classify_article(result)
            enriched.append(result)
        except requests.RequestException as error:
            logger.warning(f"Erreur arXiv {article['link']}: {error}")

        time.sleep(1)

    relevant = [article for article in enriched if article["topics"]]

    ALL_FILE.write_text(
        json.dumps(enriched, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    RELEVANT_FILE.write_text(
        json.dumps(relevant, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
