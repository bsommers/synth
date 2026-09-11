# Safe Second-order Query: Enforces parameterized query on retrieved records
import sqlite3

def register_and_generate_invoice_safe(db, raw_username):
    cur = db.cursor()
    cur.execute("INSERT INTO users (username) VALUES (?)", (raw_username,))
    
    cur.execute("SELECT username FROM users ORDER BY id DESC LIMIT 1")
    stored_name = cur.fetchone()[0]
    
    # Safe parameterization on retrieved value
    cur.execute("SELECT * FROM invoices WHERE customer_name = ?", (stored_name,))
    return cur.fetchall()
