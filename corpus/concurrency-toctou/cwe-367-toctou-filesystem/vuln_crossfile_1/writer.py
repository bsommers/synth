def write_records(target_path: str, records: str) -> None:
    # GOLD: CWE-367
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(records)
