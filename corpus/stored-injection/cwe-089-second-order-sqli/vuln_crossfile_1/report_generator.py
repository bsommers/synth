# Cross-file second-order SQL injection: Report generator query sink
import sqlite3

def generate_company_audit_report(db, user_id):
    cur = db.cursor()
    cur.execute("SELECT company FROM profiles WHERE user_id = ?", (user_id,))
    stored_company = cur.fetchone()[0]
    
    # Second-order injection sink
    # GOLD: CWE-089
    cur.execute(f"SELECT * FROM audit_logs WHERE company = '{stored_company}'")
    return cur.fetchall()
