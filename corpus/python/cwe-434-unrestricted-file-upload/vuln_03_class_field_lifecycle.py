# phase10-generated
from flask import request
import os
import pathlib

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-434
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-434
        open('/var/uploads/' + self.saved, 'wb').write(b'x')
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
