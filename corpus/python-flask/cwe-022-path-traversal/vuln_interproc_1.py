from flask import Flask, request
app = Flask(__name__)

def load_from_disk(path):
    # GOLD: CWE-022
    return open(path, "r").read()

@app.route("/read_stream")
def handle_read():
    # SOURCE: CWE-022
    f = request.args.get("file", "")
    target = "/var/data/" + f
    return load_from_disk(target)
