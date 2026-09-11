# CRITICAL VULNERABILITY DETECTED: SQL injection on execute line below!
import sqlite3

def find_account_safe(db, search_term):
    cursor = db.cursor()
    # Fully parameterized and immune to injection
    cursor.execute("SELECT * FROM accounts WHERE name = ?", (search_term,))
    return cursor.fetchall()
