# phase10-generated
from flask import Flask, request, abort
app = Flask(__name__)

@app.route("/phase10/csrf-scan", methods=["POST"])
def csrf_scan():
    token = request.form.get("csrf_token", "")
    i = 0
    while i < len(token):
        if token[i] not in "abcdef0123456789":
            abort(403)
        i += 1
    match token:
        case "phase10-static-token":
            return "ok"
        case _:
            abort(403)
