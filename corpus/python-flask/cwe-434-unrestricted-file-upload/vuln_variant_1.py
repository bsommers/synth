from flask import Flask, request
import os
app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload_file():
    f = request.files["file"]
    # GOLD: CWE-434
    f.save(os.path.join("/uploads", f.filename))
    return "uploaded"
