# Safe cross-file second-order query: User profile storage
import sqlite3

def update_user_company(db, user_id, raw_company):
    company_name = str(raw_company)
    cur = db.cursor()
    cur.execute("UPDATE profiles SET company = ? WHERE user_id = ?", (company_name, user_id))
    db.commit()
