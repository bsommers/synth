from flask import Flask, request
import os
app = Flask(__name__)

def save_payload(dest_path, file_obj):
    # GOLD: CWE-434
    file_obj.save(dest_path)

@app.route("/interproc_upload", methods=["POST"])
def handle_upload():
    # SOURCE: CWE-434
    uploaded_file = request.files["file"]
    target = os.path.join("/uploads", uploaded_file.filename)
    save_payload(target, uploaded_file)
    return "ok"
