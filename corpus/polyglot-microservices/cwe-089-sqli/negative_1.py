"""Safe distributed query with parameterized boundary."""
import sqlite3

def safe_rpc_gateway_to_worker(db: sqlite3.Connection, safe_user_id: str):
    cur = db.cursor()
    cur.execute("SELECT * FROM accounts WHERE id = ?", (safe_user_id,))
    return cur.fetchall()
