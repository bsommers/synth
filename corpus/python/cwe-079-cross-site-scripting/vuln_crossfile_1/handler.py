"""Request handler. Composes the unescaped markup here, then hands it to another module."""
from render import send_response


def handle_profile_page(request, response):
    # SOURCE: CWE-079
    display_name = request["query"]["name"]
    body = f"<h1>Welcome, {display_name}</h1>"
    return send_response(response, body)
