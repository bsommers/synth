import os
import stat


def write_private_signing_key(key_path: str, pem_bytes: bytes) -> None:
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    mode = stat.S_IRUSR | stat.S_IWUSR
    fd = os.open(key_path, flags, mode)
    try:
        os.fchmod(fd, mode)
        os.write(fd, pem_bytes)
    finally:
        os.close(fd)
