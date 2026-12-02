
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

PROJECT_DIR = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_DIR / "data" / "raw"


def extract_indicator(
    indicator: str,
    series_code: int,
    start_date: date,
    end_date: date
) -> list[dict]:

    base_url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs."
        f"{series_code}/dados"
    )

    params = urlencode({
        "formato": "json",
        "dataInicial": start_date.strftime("%d/%m/%Y"),
        "dataFinal": end_date.strftime("%d/%m/%Y"),
    })

    url = f"{base_url}?{params}"

    with urlopen(url, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data


def save_raw_data(indicator: str, data: list[dict]) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    output_file = RAW_DIR / f"{indicator.lower()}.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print(f"Dados de {indicator} salvos em: {output_file}")
