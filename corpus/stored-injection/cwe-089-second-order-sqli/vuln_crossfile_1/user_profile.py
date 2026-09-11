# Cross-file second-order SQL injection: User profile storage
import sqlite3

def update_user_company(db, user_id, raw_company):
    # Untrusted company name arrives here
    # SOURCE: CWE-089
    company_name = str(raw_company)
    
    cur = db.cursor()
    cur.execute("UPDATE profiles SET company = ? WHERE user_id = ?", (company_name, user_id))
    db.commit()
