from flask import Flask, request
import urllib.request
from urllib.parse import urlparse
app = Flask(__name__)

def request_remote(uri_target):
    return urllib.request.urlopen(uri_target).read().decode()

def validate_and_fetch(user_url):
    parsed = urlparse(user_url)
    if parsed.scheme != "https" or parsed.hostname != "trusted.example.com":
        raise ValueError("untrusted host")
    return request_remote(user_url)

@app.route("/safe_ssrf")
def handle_safe():
    u = request.args.get("target", "https://trusted.example.com/api")
    return validate_and_fetch(u)
