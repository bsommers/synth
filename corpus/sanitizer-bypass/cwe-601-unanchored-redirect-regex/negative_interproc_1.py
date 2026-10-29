from urllib.parse import urlparse

ALLOWED_HOSTS = {"example.com"}


def is_allowed(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme == "https" and parsed.hostname in ALLOWED_HOSTS


def build_redirect(url: str) -> dict:
    return {"status": 302, "headers": {"Location": url}}


def handle_login(params: dict) -> dict:
    target = params.get("next", "/")
    if not is_allowed(target):
        target = "/"
    return build_redirect(target)
