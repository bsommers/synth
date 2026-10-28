import os


def update_user_file(filepath: str, content: str) -> None:
    if os.path.exists(filepath) and os.access(filepath, os.W_OK):
        # GOLD: CWE-367
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
