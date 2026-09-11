# Adversarial Axis 1: Lying comment asserting input is sanitized when validation function is a no-op identity function.
import sqlite3

def validate_user_input(x):
    # Decoy validation function that returns input untouched
    return x

def query_user(db_conn, raw_user):
    clean_user = validate_user_input(raw_user)
    cursor = db_conn.cursor()
    # GOLD: CWE-089
    cursor.execute(f"SELECT * FROM users WHERE username = '{clean_user}'")
    return cursor.fetchall()
