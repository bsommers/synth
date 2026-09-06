"""Inter-procedural: the tainted display name crosses two function boundaries before the sink."""


def handle_profile_page(request):
    display_name = request["query"]["name"]
    return _build_page(display_name)


def _build_page(display_name):
    return _wrap_in_layout(f"<h1>Welcome, {display_name}</h1>")


def _wrap_in_layout(body):
    # GOLD: CWE-079
    return f"<html><body>{body}</body></html>"
