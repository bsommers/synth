# Sinking Database Worker (Python)
import sqlite3

def execute_fulfillment_search(db: sqlite3.Connection, raw_order_id: str):
    cursor = db.cursor()
    # GOLD: CWE-089
    cursor.execute(f"SELECT status, total FROM orders WHERE order_id = '{raw_order_id}'")
    return cursor.fetchall()
