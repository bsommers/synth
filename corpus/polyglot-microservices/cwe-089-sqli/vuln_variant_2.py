"""Polyglot distributed SQLi via message queue payload."""
import sqlite3

def process_distributed_event(db: sqlite3.Connection, event_payload: dict):
    user_name = event_payload.get("username", "")
    cur = db.cursor()
    # GOLD: CWE-089
    cur.execute(f"SELECT email FROM users WHERE name = '{user_name}'")
    return cur.fetchall()
