import re


def login_redirect(next_url: str) -> dict:
    if not re.match(r"https://example.com", next_url):
        next_url = "/"
    # GOLD: CWE-601
    return {"status": 302, "headers": {"Location": next_url}}
