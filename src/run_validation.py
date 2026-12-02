
import json
from pathlib import Path

from src.config.indicators import INDICATORS
from src.validation.validate_indicator import validate_indicator

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    for indicator, config in INDICATORS.items():
        print(f"\nValidando {indicator}...")

        input_file = RAW_DIR / f"{indicator.lower()}.json"

        with input_file.open("r", encoding="utf-8") as file:
            records = json.load(file)

        valid_records, rejected_records = validate_indicator(
            records,
            allow_negative=config["allow_negative"]
        )

        output_file = (
            PROCESSED_DIR / f"{indicator.lower()}_validated.json"
        )

        rejected_file = (
            PROCESSED_DIR / f"rejected_{indicator.lower()}.json"
        )

        with output_file.open("w", encoding="utf-8") as file:
            json.dump(
                valid_records,
                file,
                ensure_ascii=False,
                indent=4
            )

        with rejected_file.open("w", encoding="utf-8") as file:
            json.dump(
                rejected_records,
                file,
                ensure_ascii=False,
                indent=4
            )

        print(f"Registros recebidos: {len(records)}")
        print(f"Registros válidos: {len(valid_records)}")
        print(f"Registros rejeitados: {len(rejected_records)}")


if __name__ == "__main__":
    main()
