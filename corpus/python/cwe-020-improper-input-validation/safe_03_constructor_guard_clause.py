# phase10-generated
from flask import request

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        buf = [0] * (int(self.saved) if str(self.saved).isdigit() and int(self.saved) <= 64 else 0)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
