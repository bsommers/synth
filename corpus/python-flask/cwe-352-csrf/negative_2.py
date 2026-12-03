# phase10-generated
from flask import Flask, request, abort
app = Flask(__name__)

@app.route("/phase10/csrf", methods=["POST"])
def csrf_allow():
    token = request.form.get("csrf_token", "")
    expected = "phase10-static-token"
    if token == expected:
        return "ok"
    elif token == "":
        abort(403)
    else:
        abort(403)
