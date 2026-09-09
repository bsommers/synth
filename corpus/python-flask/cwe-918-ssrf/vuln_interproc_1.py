from flask import Flask, request
import urllib.request
app = Flask(__name__)

def request_remote(uri_target):
    # GOLD: CWE-918
    return urllib.request.urlopen(uri_target).read().decode()

@app.route("/interproc_ssrf")
def handle_ssrf():
    # SOURCE: CWE-918
    user_url = request.args.get("target", "")
    return request_remote(user_url)
