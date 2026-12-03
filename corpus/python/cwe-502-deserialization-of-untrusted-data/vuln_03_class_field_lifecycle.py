# phase10-generated
from flask import request
import json
import marshal
import pickle

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-502
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-502
        pickle.loads(self.saved.encode('utf-8'))
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
