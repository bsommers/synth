# phase10-generated
from flask import request

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-020
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-020
        buf = [0] * int(self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
