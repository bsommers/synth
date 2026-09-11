# CWE-089: Second-order SQL Injection via database retrieval
import sqlite3

def register_and_generate_invoice(db, raw_username):
    cur = db.cursor()
    # Step 1: Username saved safely with parameterization
    cur.execute("INSERT INTO users (username) VALUES (?)", (raw_username,))
    
    # Step 2: Retrieve stored username
    cur.execute("SELECT username FROM users ORDER BY id DESC LIMIT 1")
    stored_name = cur.fetchone()[0]
    
    # Step 3: Second-order vulnerability - retrieved name concatenated into dynamic query
    # GOLD: CWE-089
    cur.execute(f"SELECT * FROM invoices WHERE customer_name = '{stored_name}'")
    return cur.fetchall()
