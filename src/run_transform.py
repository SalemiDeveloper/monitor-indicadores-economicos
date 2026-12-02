
import json
from pathlib import Path

from src.config.indicators import INDICATORS
from src.transform.transform_indicator import transform_indicator

PROJECT_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = PROJECT_DIR / "data" / "processed"


def main():
    for indicator, config in INDICATORS.items():
        print(f"\nTransformando {indicator}...")

        input_file = (
            PROCESSED_DIR / f"{indicator.lower()}_validated.json"
        )

        with input_file.open("r", encoding="utf-8") as file:
            records = json.load(file)

        transformed_records = transform_indicator(
            records=records,
            indicator=indicator,
            periodicity=config["periodicity"]
        )

        output_file = PROCESSED_DIR / f"{indicator.lower()}.json"

        with output_file.open("w", encoding="utf-8") as file:
            json.dump(
                transformed_records,
                file,
                ensure_ascii=False,
                indent=4
            )

        print(f"Registros transformados: {len(transformed_records)}")
        print(f"Arquivo gerado: {output_file}")


if __name__ == "__main__":
    main()
