import os

BASE_DIR = "/srv/app/uploads"


def strip_traversal(name: str) -> str:
    return name.replace("../", "")


def load_document(name: str) -> str:
    path = os.path.join(BASE_DIR, strip_traversal(name))
    # GOLD: CWE-022
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def handle_request(query: dict) -> str:
    # SOURCE: CWE-022
    return load_document(query["file"])
