import os
from pathlib import Path

import psycopg

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")

MIGRATIONS_DIR = Path(__file__).parent / "migrations"


def run_migrations():
    with psycopg.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    ) as conn:

        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version VARCHAR(255) PRIMARY KEY,
                    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            for migration_file in sorted(MIGRATIONS_DIR.glob("V*.sql")):
                version = migration_file.name

                cur.execute(
                    "SELECT 1 FROM schema_migrations WHERE version = %s",
                    (version,),
                )

                if cur.fetchone():
                    print(f"Already applied: {version}")
                    continue

                sql = migration_file.read_text()
                cur.execute(sql)

                cur.execute(
                    "INSERT INTO schema_migrations (version) VALUES (%s)",
                    (version,),
                )

                print(f"Applied: {version}")


if __name__ == "__main__":
    run_migrations()
