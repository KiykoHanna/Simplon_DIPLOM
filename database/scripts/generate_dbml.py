
from pathlib import Path

from database.connection import Base
import database.models


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "docs" / "database_schema.dbml"


def main() -> None:
    lines = []

    for table in Base.metadata.sorted_tables:
        lines.append(f"Table {table.name} {{")

        for col in table.columns:
            line = f"  {col.name} {col.type}"
            attrs = []

            if col.primary_key:
                attrs.append("pk")
            if not col.nullable:
                attrs.append("not null")
            if col.unique:
                attrs.append("unique")

            if attrs:
                line += " [" + ", ".join(attrs) + "]"

            lines.append(line)

        lines.append("}")
        lines.append("")

    for table in Base.metadata.sorted_tables:
        for col in table.columns:
            for fk in col.foreign_keys:
                operator = ">?" if col.nullable else ">"

                lines.append(
                    f"Ref: {table.name}.{col.name} {operator} "
                    f"{fk.column.table.name}.{fk.column.name}"
                )


    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print(f"DBML generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
