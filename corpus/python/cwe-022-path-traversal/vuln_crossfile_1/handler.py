"""Request handler. The tainted filename enters here and leaves for another module."""
from storage import read_document


def handle_download_request(request):
    filename = request["query"]["file"]
    return read_document(filename)
