from flask import Flask, request
app = Flask(__name__)

@app.route("/store", methods=["POST"])
def store_avatar():
    data = request.get_data()
    fname = request.args.get("name", "avatar")
    # GOLD: CWE-434
    open(f"/var/www/uploads/{fname}", "wb").write(data)
    return "saved"
