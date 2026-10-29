import re


def is_allowed(url: str) -> bool:
    return re.match(r"https://example.com", url) is not None


def build_redirect(url: str) -> dict:
    # GOLD: CWE-601
    return {"status": 302, "headers": {"Location": url}}


def handle_login(params: dict) -> dict:
    # SOURCE: CWE-601
    target = params.get("next", "/")
    if not is_allowed(target):
        target = "/"
    return build_redirect(target)
