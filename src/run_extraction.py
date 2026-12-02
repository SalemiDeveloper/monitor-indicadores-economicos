
from datetime import date, timedelta

from src.config.indicators import INDICATORS
from src.extract.extract_bcb import extract_indicator, save_raw_data


def main():
    end_date = date.today()
    start_date = end_date - timedelta(days=90)

    for indicator, config in INDICATORS.items():
        print(f"\nExtraindo {indicator}...")

        try:
            records = extract_indicator(
                indicator=indicator,
                series_code=config["code"],
                start_date=start_date,
                end_date=end_date
            )

            save_raw_data(indicator, records)

            print(f"Registros recebidos: {len(records)}")

        except Exception as error:
            print(f"Erro ao extrair {indicator}: {error}")


if __name__ == "__main__":
    main()
