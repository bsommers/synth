# CWE-089: Second-order SQL Injection via session dictionary persistence
import sqlite3

def handle_user_preferences(db, session_state, user_theme):
    session_state["theme_pref"] = user_theme
    
    # Later request reads cached preference
    theme = session_state.get("theme_pref", "default")
    
    cur = db.cursor()
    # GOLD: CWE-089
    cur.execute(f"SELECT * FROM theme_configs WHERE name = '{theme}'")
    return cur.fetchall()
