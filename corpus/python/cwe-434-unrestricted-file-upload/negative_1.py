import os
import uuid

ALLOWED_EXTENSIONS = (".png", ".jpg", ".jpeg", ".pdf")


def save_upload(upload_dir, filename, content):
    ext = os.path.splitext(filename.lower())[1]
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("file type not allowed")
    safe_name = str(uuid.uuid4()) + ext
    with open(os.path.join(upload_dir, safe_name), "wb") as f:
        f.write(content)
