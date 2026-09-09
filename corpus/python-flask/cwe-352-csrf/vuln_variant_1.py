from flask import Flask, request
app = Flask(__name__)

@app.route("/transfer", methods=["POST"])
def transfer_funds():
    amount = request.form.get("amount")
    recipient = request.form.get("to")
    # GOLD: CWE-352
    return f"transferred {amount} to {recipient}"
