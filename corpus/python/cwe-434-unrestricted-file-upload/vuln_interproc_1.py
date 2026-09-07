"""Inter-procedural: the attacker-chosen filename crosses two boundaries before the sink."""


def handle_upload_request(request):
    # SOURCE: CWE-434
    filename = request["files"]["upload"]["filename"]
    content = request["files"]["upload"]["content"]
    return _store(filename, content)


def _store(filename, content):
    return _write_to_disk("/var/www/uploads/" + filename, content)


def _write_to_disk(path, content):
    # GOLD: CWE-434
    with open(path, "wb") as f:
        f.write(content)
