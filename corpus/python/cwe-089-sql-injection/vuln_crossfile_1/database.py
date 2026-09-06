"""Data-access module. The sink lives here, one module away from the untrusted source."""


def find_user_by_id(conn, user_id):
    cursor = conn.cursor()
    # GOLD: CWE-089
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cursor.fetchall()
