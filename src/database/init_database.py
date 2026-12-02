
from src.database.connection import get_connection


def create_tables():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS indicadores_economicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                indicador TEXT NOT NULL,
                data TEXT NOT NULL,
                valor REAL NOT NULL,
                periodicidade TEXT NOT NULL,

                UNIQUE (indicador, data)
            )
        """)

        connection.commit()

        print("Tabela criada com sucesso!")

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
