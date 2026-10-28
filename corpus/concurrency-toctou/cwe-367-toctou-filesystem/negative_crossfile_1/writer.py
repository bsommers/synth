import os


def write_records_safe(fd: int, records: str) -> None:
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(records)
