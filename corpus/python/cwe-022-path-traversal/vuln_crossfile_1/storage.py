"""Storage module. The sink lives here, one module away from the untrusted source."""

DOCUMENT_ROOT = "/var/www/documents"


def read_document(filename):
    # GOLD: CWE-022
    with open(DOCUMENT_ROOT + "/" + filename) as f:
        return f.read()
