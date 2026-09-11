"""Polyglot distributed SQLi single-file simulated RPC hop."""
import sqlite3

def rpc_gateway_to_worker(db: sqlite3.Connection, untrusted_user_id: str):
    cur = db.cursor()
    # GOLD: CWE-089
    cur.execute(f"SELECT * FROM accounts WHERE id = '{untrusted_user_id}'")
    return cur.fetchall()
