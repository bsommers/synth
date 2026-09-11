# Cross-file stored XSS: Source entrypoint
import sqlite3

def receive_comment_submission(db, user_id, raw_input):
    # Untrusted user input arrives here
    # SOURCE: CWE-079
    comment_payload = str(raw_input)
    
    cur = db.cursor()
    cur.execute("INSERT INTO user_posts (user_id, content) VALUES (?, ?)", (user_id, comment_payload))
    db.commit()
