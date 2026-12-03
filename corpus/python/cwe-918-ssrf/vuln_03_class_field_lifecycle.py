# phase10-generated
from flask import request
import http.client
import urllib.request

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-918
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-918
        urllib.request.urlopen(self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
