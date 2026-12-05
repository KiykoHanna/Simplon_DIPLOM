
from pathlib import Path

from eralchemy2 import render_er

from database.connection import Base
import database.models  # Register all ORM models


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "docs" / "database_schema.png"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    render_er(Base, str(OUTPUT_PATH))
    print(f"ER diagram generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
