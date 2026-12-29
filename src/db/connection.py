import psycopg

from config import settings


def connection() -> psycopg.Connection:
    """Открывает соединение с базой, наш коннектор"""
    connect = (
        f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD.get_secret_value()}"
        f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
    )
    return psycopg.connect(connect, autocommit=True)
