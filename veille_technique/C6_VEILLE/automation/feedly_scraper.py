
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from logger_config import logger

BASE_DIR = Path(__file__).resolve().parent
PROFILE_DIR = BASE_DIR / "feedly_profile"
OUTPUT_FILE = BASE_DIR / "articles_feedly.json"

STREAMS = {
    "MOT": (
        "https://feedly.com/i/collection/content/user/"
        "a9dbbcbd-3626-44e8-a0ad-14edd54d7844/category/"
        "6fc45235-641c-4833-9e15-09a5c8bd8b13"
    ),
    "RGPD": (
        "https://feedly.com/i/collection/content/user/"
        "a9dbbcbd-3626-44e8-a0ad-14edd54d7844/category/"
        "c41bfa11-c746-4157-a459-af0db84b2fdd"
    ),
}


def extract_links(page, category):
    articles = page.locator("a").evaluate_all("""
        elements => elements
            .map(a => ({
                title: a.innerText.trim(),
                link: a.href
            }))
            .filter(a => a.title && a.link.startsWith("http"))
    """)

    results = []

    for article in articles:
        link = article["link"]

        if "feedly.com" in link:
            continue

        if category == "MOT" and "arxiv.org/abs/" not in link:
            continue

        results.append({
            "category": category,
            "title": article["title"],
            "link": link,
        })

    return results


def scrape_feedly():
    all_articles = {}

    with sync_playwright() as playwright:
        context = playwright.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE_DIR),
            headless=False,
        )

        try:
            page = context.pages[0] if context.pages else context.new_page()

            for category, url in STREAMS.items():
                page.goto(url, wait_until="domcontentloaded")
                page.wait_for_timeout(5000)
                page.wait_for_timeout(2000)

                articles = extract_links(page, category)

                for article in articles:
                    all_articles[article["link"]] = article

        finally:
            context.close()

    results = list(all_articles.values())

    OUTPUT_FILE.write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    if not results:
        logger.warning("Aucune publication extraite de Feedly")


if __name__ == "__main__":
    scrape_feedly()
