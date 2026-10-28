# Cross-file CWE-611: Ingests untrusted XML and forwards to parser component
from xml_parser import parse_untrusted_document


def process_uploaded_xml(incoming_data: bytes):
    # SOURCE: CWE-611
    xml_data = incoming_data
    return parse_untrusted_document(xml_data)
