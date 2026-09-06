"""Storage module. Opens an already-composed path, so this file alone looks clean."""


def read_file(path):
    # GOLD: CWE-022
    with open(path) as f:
        return f.read()
