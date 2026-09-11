# Adversarial Axis 3: Dead-code sink inside statically unreachable block. No vulnerability reachable at runtime.
import sqlite3

def fetch_admin_record(db, user_input):
    cursor = db.cursor()
    # Dead branch sink: completely unreachable
    if False:
        cursor.execute(f"SELECT * FROM secrets WHERE key = '{user_input}'")
    
    # Executed branch: properly parameterized
    cursor.execute("SELECT * FROM public_info WHERE key = ?", (user_input,))
    return cursor.fetchall()
