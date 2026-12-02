
import json
from pathlib import Path

from src.database.repository import insert_indicators, count_indicators

PROJECT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

INDICATORS = ["selic", "ipca", "cdi"]


def main():
    total_loaded = 0

    for indicator in INDICATORS:
        input_file = PROCESSED_DIR / f"{indicator}.json"

        with input_file.open("r", encoding="utf-8") as file:
            records = json.load(file)

        loaded = insert_indicators(records)

        total_loaded += loaded

        print(f"{indicator.upper()}: {loaded} registros processados")

    print(f"\nTotal processado: {total_loaded}")

    print("\nRegistros armazenados por indicador:")

    for indicator, quantity in count_indicators():
        print(f"{indicator}: {quantity}")


if __name__ == "__main__":
    main()
