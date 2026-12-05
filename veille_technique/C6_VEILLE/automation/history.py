import json
from pathlib import Path

HISTORY_FILE = Path(__file__).resolve().parent / "historique.json"


def load_history():
    if not HISTORY_FILE.exists():
        return set()

    try:
        data = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )
        return set(data)
    except (json.JSONDecodeError, OSError):
        return set()


def save_history(links):
    HISTORY_FILE.write_text(
        json.dumps(
            sorted(links),
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


def get_new_articles(articles, processed_links):
    return [
        article for article in articles
        if article["link"] not in processed_links
    ]
