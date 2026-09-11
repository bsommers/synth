"""Database persistence module for runnable test application."""
import sqlite3
from pathlib import Path


def init_db(db_path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path, check_same_thread=False)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            role TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            content TEXT
        )
        """
    )
    # Seed data
    cur.execute("INSERT OR IGNORE INTO users (id, username, role) VALUES (1, 'admin', 'administrator')")
    cur.execute("INSERT OR IGNORE INTO users (id, username, role) VALUES (2, 'alice', 'user')")
    conn.commit()
    return conn
