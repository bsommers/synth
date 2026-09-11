# CWE-079: Single-file Stored XSS via in-memory database record
import sqlite3

def save_and_render_comment(db, user_id, raw_comment):
    cur = db.cursor()
    cur.execute("INSERT INTO comments (user_id, body) VALUES (?, ?)", (user_id, raw_comment))
    
    # Retrieve stored record
    cur.execute("SELECT body FROM comments WHERE user_id = ?", (user_id,))
    stored_comment = cur.fetchone()[0]
    
    # Stored XSS sink: unescaped HTML interpolation
    # GOLD: CWE-079
    return f"<div class='comment'>{stored_comment}</div>"
