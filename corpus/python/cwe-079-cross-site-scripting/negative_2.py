import html
import urllib.parse

ALLOWED_SCHEMES = frozenset({"https", "http"})


def render_external_bookmark(raw_url: str, raw_title: str) -> str:
    parsed = urllib.parse.urlsplit(raw_url.strip())
    if parsed.scheme.lower() not in ALLOWED_SCHEMES or not parsed.netloc:
        raise ValueError("Disallowed bookmark URL scheme")
    safe_href = html.escape(urllib.parse.urlunsplit(parsed), quote=True)
    safe_label = html.escape(raw_title, quote=True)
    return f'<a href="{safe_href}" rel="noopener noreferrer">{safe_label}</a>'
