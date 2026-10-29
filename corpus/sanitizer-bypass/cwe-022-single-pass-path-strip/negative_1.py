import os

BASE_DIR = os.path.realpath("/srv/app/uploads")


def read_upload(name: str) -> str:
    path = os.path.realpath(os.path.join(BASE_DIR, name))
    if os.path.commonpath([BASE_DIR, path]) != BASE_DIR:
        raise ValueError("path escapes base directory")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
