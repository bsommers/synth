"""Inter-procedural: the tainted display name crosses two function boundaries before the sink.

The markup is composed in the middle function; the sink only writes what it is handed, so the
sink line carries nothing a local pattern matcher can key on.
"""


def handle_profile_page(request, response):
    # SOURCE: CWE-079
    display_name = request["query"]["name"]
    return _build_page(response, display_name)


def _build_page(response, display_name):
    return _emit(response, f"<h1>Welcome, {display_name}</h1>")


def _emit(response, body):
    # GOLD: CWE-079
    response.write(body)
