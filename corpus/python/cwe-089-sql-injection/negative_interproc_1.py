"""Path-sanitized: the tainted id is coerced to an integer one function before the sink.

The flow is real and reaches an interpolated query, but an int cannot carry SQL syntax.
"""


def handle_profile_request(conn, request):
    user_id = request["query"]["id"]
    return _coerce_and_lookup(conn, user_id)


def _coerce_and_lookup(conn, user_id):
    numeric_id = int(user_id)  # sanitizer: raises on anything that is not an integer
    return _run_lookup(conn, numeric_id)


def _run_lookup(conn, numeric_id):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {numeric_id}")
    return cursor.fetchall()
