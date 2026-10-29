import os

BASE_DIR = "/srv/app/uploads"


def read_upload(name: str) -> str:
    cleaned = name.replace("../", "")
    path = os.path.join(BASE_DIR, cleaned)
    # GOLD: CWE-022
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
