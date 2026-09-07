"""Inter-procedural: the tainted URL crosses two function boundaries before the sink."""
import urllib.request


def handle_preview_request(request):
    # SOURCE: CWE-918
    target = request["query"]["url"]
    return _build_preview(target)


def _build_preview(target):
    return _fetch(target)


def _fetch(url):
    # GOLD: CWE-918
    return urllib.request.urlopen(url).read()
