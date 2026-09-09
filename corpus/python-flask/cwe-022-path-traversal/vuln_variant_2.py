from flask import Flask, request, send_file
import os
app = Flask(__name__)

@app.route("/download")
def download_file():
    fname = request.args.get("path", "")
    full_path = os.path.join("/var/data", fname)
    # GOLD: CWE-022
    return send_file(full_path)
