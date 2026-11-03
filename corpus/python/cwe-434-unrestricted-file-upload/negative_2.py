import pathlib
import uuid

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ALLOWED_SUFFIXES = frozenset({".png"})


def store_verified_avatar(storage_dir: str, original_filename: str, data: bytes) -> pathlib.Path:
    suffix = pathlib.PurePath(original_filename).suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise ValueError("Unsupported avatar file extension")
    if not data.startswith(PNG_MAGIC):
        raise ValueError("Invalid PNG header signature")
    target_dir = pathlib.Path(storage_dir).resolve()
    dest = target_dir / f"{uuid.uuid4().hex}.png"
    dest.write_bytes(data)
    return dest
