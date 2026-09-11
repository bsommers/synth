# Cross-file safe stored comment: Store module
import sqlite3

def receive_comment_submission(db, user_id, raw_input):
    comment_payload = str(raw_input)
    cur = db.cursor()
    cur.execute("INSERT INTO user_posts (user_id, content) VALUES (?, ?)", (user_id, comment_payload))
    db.commit()
