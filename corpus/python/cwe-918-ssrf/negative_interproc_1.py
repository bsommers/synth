"""Path-sanitized: the tainted host is checked against an allowlist one function before the sink."""
import urllib.parse
import urllib.request

ALLOWED_HOSTS = frozenset({"images.example.com", "cdn.example.com"})


def handle_preview_request(request):
    target = request["query"]["url"]
    return _check_and_fetch(target)


def _check_and_fetch(target):
    host = urllib.parse.urlparse(target).hostname
    if host not in ALLOWED_HOSTS:  # sanitizer: rejects any host outside the allowlist
        raise ValueError("host not permitted")
    return _fetch(target)


def _fetch(url):
    return urllib.request.urlopen(url).read()
