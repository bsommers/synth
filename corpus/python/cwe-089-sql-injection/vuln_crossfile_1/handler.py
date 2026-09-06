"""Request handler. The tainted value enters here and leaves for another module."""
from database import find_user_by_id


def handle_profile_request(conn, request):
    user_id = request["query"]["id"]
    return find_user_by_id(conn, user_id)
