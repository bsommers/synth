"""Path-sanitized: the tainted display name is HTML-escaped one function before the sink."""
import html


def handle_profile_page(request):
    display_name = request["query"]["name"]
    return _escape_and_build(display_name)


def _escape_and_build(display_name):
    safe_name = html.escape(display_name)  # sanitizer: neutralizes markup
    return _render(safe_name)


def _render(safe_name):
    return f"<html><body><h1>Welcome, {safe_name}</h1></body></html>"
