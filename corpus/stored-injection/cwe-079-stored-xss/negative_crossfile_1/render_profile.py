# Cross-file safe stored comment: Escaped render module
import html
import sqlite3

def display_user_wall_safe(db, user_id):
    cur = db.cursor()
    cur.execute("SELECT content FROM user_posts WHERE user_id = ?", (user_id,))
    rows = cur.fetchall()
    
    html_out = "<html><body>"
    for r in rows:
        stored_text = r[0]
        safe_text = html.escape(stored_text)
        html_out += f"<p>{safe_text}</p>"
    html_out += "</body></html>"
    return html_out
