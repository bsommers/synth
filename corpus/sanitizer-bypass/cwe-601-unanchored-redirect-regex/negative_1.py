from urllib.parse import urlparse

ALLOWED_HOSTS = {"example.com"}


def login_redirect(next_url: str) -> dict:
    parsed = urlparse(next_url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        next_url = "/"
    return {"status": 302, "headers": {"Location": next_url}}
