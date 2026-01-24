from os import getenv


DB_HOST = getenv("DB_HOST", "localhost")
DB_PORT: int = int(getenv("DB_PORT", 5432))

DB_USER = getenv("DB_USER", "admin")
DB_PASSWORD = getenv("DB_PASSWORD", "admin")

DB_NAME = getenv("DB_NAME", "database")
DB_SCHEMA = getenv("DB_SCHEMA", "public")
