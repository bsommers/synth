import os


def write_payload(target_path: str, data: bytes) -> None:
    # GOLD: CWE-367
    with open(target_path, "wb") as f:
        f.write(data)


def process_incoming_file(target_path: str, data: bytes) -> None:
    # SOURCE: CWE-367
    if not os.path.islink(target_path):
        write_payload(target_path, data)
