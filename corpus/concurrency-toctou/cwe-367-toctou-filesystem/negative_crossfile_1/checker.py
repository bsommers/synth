import os
from writer import write_records_safe


def check_and_record_safe(target_path: str, records: str) -> None:
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(target_path, flags, 0o600)
    write_records_safe(fd, records)
