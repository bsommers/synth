from flask import Flask, request, abort
import secrets
app = Flask(__name__)
VALID_TOKEN = secrets.token_hex(16)

@app.route("/safe_transfer", methods=["POST"])
def safe_transfer():
    token = request.form.get("csrf_token")
    if not token or token != VALID_TOKEN:
        abort(403)
    amount = request.form.get("amount")
    return f"safely transferred {amount}"
