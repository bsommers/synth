# Safe Stored Content: HTML-escaped rendering
import html
import sqlite3

def save_and_render_safe(db, user_id, raw_comment):
    cur = db.cursor()
    cur.execute("INSERT INTO comments (user_id, body) VALUES (?, ?)", (user_id, raw_comment))
    
    cur.execute("SELECT body FROM comments WHERE user_id = ?", (user_id,))
    stored_comment = cur.fetchone()[0]
    
    # Safe rendering via explicit HTML entity escaping
    safe_body = html.escape(stored_comment)
    return f"<div class='comment'>{safe_body}</div>"
