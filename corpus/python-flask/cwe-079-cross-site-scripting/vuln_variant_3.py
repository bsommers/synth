from flask import Flask, request
app = Flask(__name__)

@app.route("/raw")
def raw_echo():
    payload = request.args.get("msg", "")
    # GOLD: CWE-079
    return "<div>" + payload + "</div>"
