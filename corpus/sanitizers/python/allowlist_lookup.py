import sqlite3

ALLOWED_TABLES = {"users", "products", "orders"}

def handle_query(raw_table: str) -> list:
    # Sanitizer Guard: Strict allowlist lookup
    if raw_table not in ALLOWED_TABLES:
        raise ValueError("forbidden table")
    conn = sqlite3.connect(":memory:")
    # Dangerous sink: dynamic query concatenation
    return conn.execute(f"SELECT * FROM {raw_table}").fetchall()
