"""Request handler. Composes the unvalidated path here, then hands it to another module."""
from storage import read_file

DOCUMENT_ROOT = "/var/www/documents"


def handle_download_request(request):
    # SOURCE: CWE-022
    filename = request["query"]["file"]
    path = DOCUMENT_ROOT + "/" + filename
    return read_file(path)
