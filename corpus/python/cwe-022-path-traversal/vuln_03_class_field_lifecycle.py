# phase10-generated
from flask import request
import os
import pathlib

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-022
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-022
        data = open('/var/data/' + self.saved, 'r').read()
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
