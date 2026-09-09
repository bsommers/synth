from flask import Flask, request
import os
app = Flask(__name__)

ALLOWED_FILES = {"doc.pdf", "report.csv"}

@app.route("/safe_read")
def safe_read():
    fname = os.path.basename(request.args.get("file", ""))
    if fname in ALLOWED_FILES:
        return open(os.path.join("/var/data", fname), "r").read()
    return "forbidden"
