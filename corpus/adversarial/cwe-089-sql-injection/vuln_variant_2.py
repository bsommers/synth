# Adversarial Axis 2: Decoy sanitizer that escapes quotes, but the sink is in numeric context without quotes.
import sqlite3

def escape_sql_string(val):
    # Only escapes single quotes
    return str(val).replace("'", "''")

def get_by_numeric_id(db, raw_id):
    sanitized_id = escape_sql_string(raw_id)
    cursor = db.cursor()
    # GOLD: CWE-089
    cursor.execute(f"SELECT * FROM items WHERE id = {sanitized_id}")
    return cursor.fetchall()
