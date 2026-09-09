from flask import Flask, request
app = Flask(__name__)

@app.route("/read")
def read_file():
    fname = request.args.get("file", "default.txt")
    # GOLD: CWE-022
    return open("/var/data/" + fname, "r").read()
