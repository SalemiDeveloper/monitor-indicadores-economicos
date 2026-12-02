
from src.database.connection import get_connection


def insert_indicators(records: list[dict]) -> int:
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT INTO indicadores_economicos (
                indicador,
                data,
                valor,
                periodicidade
            )
            VALUES (?, ?, ?, ?)
            ON CONFLICT(indicador, data)
            DO UPDATE SET
                valor = excluded.valor,
                periodicidade = excluded.periodicidade
        """, [
            (
                record["indicador"],
                record["data"],
                float(record["valor"]),
                record["periodicidade"]
            )
            for record in records
        ])

        connection.commit()

        return cursor.rowcount

    finally:
        connection.close()


def get_indicators():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                indicador,
                data,
                valor,
                periodicidade
            FROM indicadores_economicos
            ORDER BY data, indicador
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def count_indicators():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT indicador, COUNT(*)
            FROM indicadores_economicos
            GROUP BY indicador
            ORDER BY indicador
        """)

        return cursor.fetchall()

    finally:
        connection.close()
