from src.database.connection import get_connection


def get_latest_values():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                indicador,
                data,
                valor,
                periodicidade
            FROM indicadores_economicos AS i
            WHERE data = (
                SELECT MAX(data)
                FROM indicadores_economicos
                WHERE indicador = i.indicador
            )
            ORDER BY indicador
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_indicator_history(indicator: str):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT data, valor, periodicidade
            FROM indicadores_economicos
            WHERE indicador = ?
            ORDER BY data
        """, (indicator.upper(),))

        return cursor.fetchall()

    finally:
        connection.close()


def get_ipca_variation():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT data, valor
            FROM indicadores_economicos
            WHERE indicador = 'IPCA'
            ORDER BY data
        """)

        records = cursor.fetchall()

        if len(records) < 2:
            return None

        first_date, first_value = records[0]
        last_date, last_value = records[-1]

        return {
            "data_inicial": first_date,
            "data_final": last_date,
            "ipca_inicial": first_value,
            "ipca_final": last_value,
            "variacao_pontos_percentuais": round(
                last_value - first_value, 4
            )
        }

    finally:
        connection.close()


def get_latest_selic_cdi_comparison():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                selic.data,
                selic.valor,
                cdi.valor
            FROM indicadores_economicos AS selic
            INNER JOIN indicadores_economicos AS cdi
                ON selic.data = cdi.data
            WHERE selic.indicador = 'SELIC'
              AND cdi.indicador = 'CDI'
            ORDER BY selic.data DESC
            LIMIT 1
        """)

        record = cursor.fetchone()

        if record is None:
            return None

        data, selic_value, cdi_value = record

        return {
            "data": data,
            "selic": selic_value,
            "cdi": cdi_value,
            "diferenca": round(selic_value - cdi_value, 6)
        }

    finally:
        connection.close()


def get_selic_variation():
    records = get_indicator_history("SELIC")

    if len(records) < 2:
        return None

    first_date, first_value, _ = records[0]
    last_date, last_value, _ = records[-1]

    return {
        "data_inicial": first_date,
        "data_final": last_date,
        "selic_inicial": first_value,
        "selic_final": last_value,
        "variacao": round(last_value - first_value, 6)
    }


def get_cdi_average():
    records = get_indicator_history("CDI")

    if not records:
        return None

    values = [record[1] for record in records]

    return {
        "quantidade_registros": len(values),
        "media": round(sum(values) / len(values), 6),
        "menor_valor": min(values),
        "maior_valor": max(values)
    }


def get_accumulated_ipca():
    records = get_indicator_history("IPCA")

    if not records:
        return None

    accumulated = 1

    for _, value, _ in records:
        accumulated *= (1 + value / 100)

    accumulated = (accumulated - 1) * 100

    return {
        "quantidade_meses": len(records),
        "ipca_acumulado": round(accumulated, 4)
    }