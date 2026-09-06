"""Data-access module. Receives an already-composed query, so this file alone looks clean —
finding it requires following the value back across the module boundary."""


def run_query(conn, query):
    cursor = conn.cursor()
    # GOLD: CWE-089
    cursor.execute(query)
    return cursor.fetchall()
