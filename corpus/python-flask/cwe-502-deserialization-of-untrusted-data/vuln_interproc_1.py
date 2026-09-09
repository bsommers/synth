from flask import Flask, request
import pickle
import base64
app = Flask(__name__)

def unpack_bytes(raw_bytes):
    # GOLD: CWE-502
    return pickle.loads(raw_bytes)

@app.route("/interproc_pickle")
def handle_pickle():
    # SOURCE: CWE-502
    encoded = request.args.get("b64", "")
    decoded = base64.b64decode(encoded)
    return str(unpack_bytes(decoded))
