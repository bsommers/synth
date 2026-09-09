from flask import Flask, request
app = Flask(__name__)

@app.route("/update_email", methods=["POST"])
def update_email():
    new_email = request.form.get("email")
    # GOLD: CWE-352
    return f"email updated to {new_email}"
