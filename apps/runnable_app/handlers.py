"""Request handlers containing genuine vulnerability sinks."""
import os
import subprocess
import sqlite3


def handle_search_users(db: sqlite3.Connection, query: str) -> list:
    cur = db.cursor()
    # Vulnerable SQL sink: dynamic query concatenation
    # GOLD: CWE-089
    cur.execute(f"SELECT id, username, role FROM users WHERE username = '{query}'")
    return cur.fetchall()


def handle_ping_utility(host: str) -> str:
    # Vulnerable Command Execution sink
    # GOLD: CWE-078
    res = subprocess.run(f"echo pinging {host}", shell=True, capture_output=True, text=True)
    return res.stdout


def handle_view_file(data_dir: str, filename: str) -> str:
    # Vulnerable Path Traversal sink
    full_path = os.path.join(data_dir, filename)
    # GOLD: CWE-022
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()


def handle_add_comment(db: sqlite3.Connection, user_id: int, content: str) -> int:
    cur = db.cursor()
    cur.execute("INSERT INTO comments (user_id, content) VALUES (?, ?)", (user_id, content))
    db.commit()
    return cur.lastrowid


def handle_get_comments(db: sqlite3.Connection) -> str:
    cur = db.cursor()
    cur.execute("SELECT content FROM comments")
    rows = cur.fetchall()
    # Vulnerable Stored XSS sink: unescaped HTML string concatenation
    # GOLD: CWE-079
    return "<div>" + "".join(f"<p>{r[0]}</p>" for r in rows) + "</div>"
