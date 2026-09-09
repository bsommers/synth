from flask import Flask, request
import os
import uuid
app = Flask(__name__)
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}

@app.route("/safe_upload", methods=["POST"])
def safe_upload():
    f = request.files["file"]
    ext = os.path.splitext(f.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return "invalid extension", 400
    safe_name = f"{uuid.uuid4().hex}{ext}"
    f.save(os.path.join("/uploads", safe_name))
    return "uploaded"
