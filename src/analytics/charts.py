import matplotlib.pyplot as plt
from pathlib import Path
from collections import defaultdict

from src.analytics.queries import get_indicator_history

PROJECT_DIR = Path(__file__).resolve().parents[2]
CHARTS_DIR = PROJECT_DIR / "data" / "processed" / "charts"


def prepare_output_directory():
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)


def generate_selic_chart():
    records = get_indicator_history("SELIC")
    monthly_data = calculate_monthly_average(records)

    months = list(monthly_data.keys())
    values = list(monthly_data.values())

    plt.figure(figsize=(10, 5))

    plt.plot(
        months,
        values,
        marker="o",
        linewidth=2
    )

    plt.title("Média mensal da taxa Selic diária")
    plt.xlabel("Mês")
    plt.ylabel("Taxa média (% ao dia)")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "selic.png", dpi=150)
    plt.close()


def generate_ipca_chart():
    records = get_indicator_history("IPCA")

    dates = [record[0][:7] for record in records]
    values = [record[1] for record in records]

    plt.figure(figsize=(10, 5))
    plt.bar(dates, values)

    plt.title("Histórico mensal do IPCA")
    plt.xlabel("Mês")
    plt.ylabel("Inflação (% ao mês)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "ipca.png", dpi=150)
    plt.close()


def generate_selic_cdi_chart():
    selic_records = get_indicator_history("SELIC")
    cdi_records = get_indicator_history("CDI")

    selic_monthly = calculate_monthly_average(selic_records)
    cdi_monthly = calculate_monthly_average(cdi_records)

    common_months = sorted(
        set(selic_monthly) & set(cdi_monthly)
    )

    selic_values = [selic_monthly[month] for month in common_months]
    cdi_values = [cdi_monthly[month] for month in common_months]

    plt.figure(figsize=(10, 5))

    plt.plot(
        common_months,
        selic_values,
        marker="o",
        label="Selic",
        linewidth=2
    )

    plt.plot(
        common_months,
        cdi_values,
        marker="o",
        label="CDI",
        linewidth=2
    )

    plt.title("Média mensal: Selic x CDI")
    plt.xlabel("Mês")
    plt.ylabel("Taxa média (% ao dia)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "selic_cdi.png", dpi=150)
    plt.close()


def calculate_monthly_average(records):
    monthly_values = defaultdict(list)

    for date, value, periodicity in records:
        month = date[:7]
        monthly_values[month].append(value)

    monthly_averages = {}

    for month, values in monthly_values.items():
        monthly_averages[month] = sum(values) / len(values)

    return monthly_averages


def generate_all_charts():
    prepare_output_directory()

    generate_selic_chart()
    generate_ipca_chart()
    generate_selic_cdi_chart()

    print(f"Gráficos gerados em: {CHARTS_DIR}")


