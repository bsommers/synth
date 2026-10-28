import os
from writer import write_records


def check_and_record(target_path: str, records: str) -> None:
    # SOURCE: CWE-367
    if os.path.exists(target_path):
        write_records(target_path, records)
