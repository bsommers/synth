import os

BASE_DIR = os.path.realpath("/srv/app/uploads")


def resolve_inside_base(name: str) -> str:
    path = os.path.realpath(os.path.join(BASE_DIR, name))
    if os.path.commonpath([BASE_DIR, path]) != BASE_DIR:
        raise ValueError("path escapes base directory")
    return path


def load_document(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def handle_request(query: dict) -> str:
    return load_document(resolve_inside_base(query["file"]))
