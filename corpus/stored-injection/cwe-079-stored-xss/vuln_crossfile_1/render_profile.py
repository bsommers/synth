# Cross-file stored XSS: Sink render point
import sqlite3

def display_user_wall(db, user_id):
    cur = db.cursor()
    cur.execute("SELECT content FROM user_posts WHERE user_id = ?", (user_id,))
    rows = cur.fetchall()
    
    html_out = "<html><body>"
    for r in rows:
        stored_text = r[0]
        # GOLD: CWE-079
        html_out += f"<p>{stored_text}</p>"
    html_out += "</body></html>"
    return html_out
