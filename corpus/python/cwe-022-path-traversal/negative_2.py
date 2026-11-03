import pathlib
import tarfile


def extract_verified_bundle(archive_path: str, dest_dir: str) -> list[str]:
    root = pathlib.Path(dest_dir).resolve()
    extracted: list[str] = []
    with tarfile.open(archive_path, "r:*") as archive:
        for member in archive.getmembers():
            if not member.isfile():
                continue
            candidate = (root / member.name).resolve()
            if not candidate.is_relative_to(root):
                raise PermissionError(f"Unsafe archive member blocked: {member.name}")
        archive.extractall(path=root, filter="data")
    return extracted
