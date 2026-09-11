# Safe cross-file second-order query: Parameterized report generator
import sqlite3

def generate_company_audit_report_safe(db, user_id):
    cur = db.cursor()
    cur.execute("SELECT company FROM profiles WHERE user_id = ?", (user_id,))
    stored_company = cur.fetchone()[0]
    
    # Safe parameterized query on retrieved data
    cur.execute("SELECT * FROM audit_logs WHERE company = ?", (stored_company,))
    return cur.fetchall()
