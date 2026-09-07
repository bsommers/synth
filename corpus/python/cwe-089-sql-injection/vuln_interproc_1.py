"""Inter-procedural: the tainted user id crosses two function boundaries before the sink."""


def handle_profile_request(conn, request):
    # SOURCE: CWE-089
    user_id = request["query"]["id"]
    return _lookup(conn, user_id)


def _lookup(conn, user_id):
    return _run_query(conn, f"SELECT * FROM users WHERE id = {user_id}")


def _run_query(conn, query):
    cursor = conn.cursor()
    # GOLD: CWE-089
    cursor.execute(query)
    return cursor.fetchall()
