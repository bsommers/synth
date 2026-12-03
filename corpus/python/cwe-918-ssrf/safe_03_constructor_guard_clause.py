# phase10-generated
from flask import request
import http.client
import urllib.request

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        urllib.request.urlopen(self.saved if str(self.saved).startswith("https://example.test/") else "https://example.test/health")
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
