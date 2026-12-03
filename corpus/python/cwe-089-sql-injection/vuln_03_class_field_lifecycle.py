# phase10-generated
from flask import request
import sqlite3

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-089
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-089
        sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = '" + self.saved + "'")
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
