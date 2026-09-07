"""Request handler. Composes the tainted query here, then hands it to another module."""
from database import run_query


def handle_profile_request(conn, request):
    # SOURCE: CWE-089
    user_id = request["query"]["id"]
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return run_query(conn, query)
