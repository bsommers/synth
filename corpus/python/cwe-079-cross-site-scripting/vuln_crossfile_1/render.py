"""Response module. Writes an already-composed body, so this file alone looks clean."""


def send_response(response, body):
    # GOLD: CWE-079
    response.write(body)
