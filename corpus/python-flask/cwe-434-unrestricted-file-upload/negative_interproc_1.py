from flask import Flask, request
import os
import uuid
app = Flask(__name__)

def save_payload(dest_path, file_obj):
    file_obj.save(dest_path)

def validate_and_save(file_obj):
    ext = os.path.splitext(file_obj.filename)[1].lower()
    if ext not in {".png", ".jpg"}:
        raise ValueError("invalid format")
    safe_name = f"{uuid.uuid4().hex}{ext}"
    save_payload(os.path.join("/uploads", safe_name), file_obj)

@app.route("/safe_upload_stream", methods=["POST"])
def handle_safe():
    f = request.files["file"]
    validate_and_save(f)
    return "ok"
