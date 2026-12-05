
import json
import time
from pathlib import Path

from analyzer import analyze_article, analyze_cnil_article
from history import load_history, save_history, get_new_articles
from logger_config import logger
from process_cnil import process_cnil

BASE_DIR = Path(__file__).resolve().parent
MOT_FILE = BASE_DIR / "articles_relevant.json"
INPUT_FILE = BASE_DIR / "articles_feedly.json"
OUTPUT_FILE = BASE_DIR / "analyses_veille.json"


def analyze_articles(articles, analyzer, category):
    results = []

    for article in articles:
        analysis = analyzer(article)

        if analysis is None:
            continue

        results.append({**article, "analysis": analysis})
        time.sleep(1)

    logger.info(f"{category}: {len(results)} analyses réussies")
    return results


def main():
    processed_links = load_history()

    mot_articles = json.loads(MOT_FILE.read_text(encoding="utf-8"))
    mot_new = get_new_articles(mot_articles, processed_links)

    feedly_articles = json.loads(INPUT_FILE.read_text(encoding="utf-8"))
    cnil_articles = [
        article for article in feedly_articles
        if article["category"] == "RGPD"
    ]
    cnil_new = get_new_articles(cnil_articles, processed_links)

    mot_results = analyze_articles(mot_new, analyze_article, "MOT")

    cnil_relevant = process_cnil(cnil_new)
    cnil_results = analyze_articles(
        cnil_relevant, analyze_cnil_article, "CNIL"
    )

    new_results = mot_results + cnil_results

    if OUTPUT_FILE.exists():
        previous_results = json.loads(
            OUTPUT_FILE.read_text(encoding="utf-8")
        )
    else:
        previous_results = []

    previous_by_link = {
        article["link"]: article for article in previous_results
    }

    for article in new_results:
        previous_by_link[article["link"]] = article

    all_results = list(previous_by_link.values())

    OUTPUT_FILE.write_text(
        json.dumps(all_results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    successful_links = {article["link"] for article in new_results}
    processed_links.update(successful_links)
    save_history(processed_links)

    logger.info(
        f"Veille terminée : {len(new_results)} nouvelles analyses, "
        f"{len(all_results)} au total"
    )


if __name__ == "__main__":
    main()
