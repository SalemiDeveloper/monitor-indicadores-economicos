from src.analytics.queries import (
    get_latest_values,
    get_indicator_history,
    get_ipca_variation,
    get_latest_selic_cdi_comparison,
    get_selic_variation,
    get_cdi_average,
    get_accumulated_ipca
)
from src.analytics.charts import generate_all_charts

def main():
    print("\n========== ÚLTIMOS VALORES ==========")

    for indicator, date, value, periodicity in get_latest_values():
        print(
            f"{indicator}: {value} | "
            f"Data: {date} | "
            f"Periodicidade: {periodicity}"
        )

    print("\n========== HISTÓRICO SELIC ==========")

    history = get_indicator_history("SELIC")

    for date, value, periodicity in history:
        print(f"{date}: {value} ({periodicity})")

    print("\n========== VARIAÇÃO DO IPCA ==========")

    ipca = get_ipca_variation()

    if ipca:
        print(f"Período: {ipca['data_inicial']} até {ipca['data_final']}")
        print(f"IPCA inicial: {ipca['ipca_inicial']}%")
        print(f"IPCA final: {ipca['ipca_final']}%")
        print(
            "Variação: "
            f"{ipca['variacao_pontos_percentuais']} pontos percentuais"
        )
    else:
        print("Dados insuficientes para calcular a variação do IPCA.")

    print("\n========== COMPARAÇÃO SELIC x CDI ==========")

    comparison = get_latest_selic_cdi_comparison()

    if comparison:
        print(f"Data: {comparison['data']}")
        print(f"Selic: {comparison['selic']}")
        print(f"CDI: {comparison['cdi']}")
        print(f"Diferença: {comparison['diferenca']}")
    else:
        print("Não existem datas em comum entre Selic e CDI.")


    print("\n========== VARIAÇÃO DA SELIC ==========")

    selic = get_selic_variation()

    if selic:
        print(f"Período: {selic['data_inicial']} até {selic['data_final']}")
        print(f"Selic inicial: {selic['selic_inicial']}%")
        print(f"Selic final: {selic['selic_final']}%")
        print(f"Variação: {selic['variacao']} pontos percentuais")

    print("\n========== MÉDIA DO CDI ==========")

    cdi = get_cdi_average()

    if cdi:
        print(f"Registros: {cdi['quantidade_registros']}")
        print(f"Média: {cdi['media']}%")
        print(f"Menor taxa: {cdi['menor_valor']}%")
        print(f"Maior taxa: {cdi['maior_valor']}%")

    print("\n========== IPCA ACUMULADO ==========")

    accumulated_ipca = get_accumulated_ipca()

    if accumulated_ipca:
        print(f"Meses analisados: {accumulated_ipca['quantidade_meses']}")
        print(f"IPCA acumulado: {accumulated_ipca['ipca_acumulado']}%")


if __name__ == "__main__":
    generate_all_charts()