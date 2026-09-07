"""Inter-procedural: the tainted filename crosses two function boundaries before the sink."""


def handle_download_request(request):
    # SOURCE: CWE-022
    filename = request["query"]["file"]
    return _resolve_and_read("/var/www/documents", filename)


def _resolve_and_read(base_dir, filename):
    return _read_file(base_dir + "/" + filename)


def _read_file(path):
    # GOLD: CWE-022
    with open(path) as f:
        return f.read()
