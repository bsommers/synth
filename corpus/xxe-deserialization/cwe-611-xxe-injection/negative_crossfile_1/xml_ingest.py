# Cross-file CWE-611 Negative: Ingests untrusted XML and forwards to safe parser
from xml_parser import parse_safe_document


def process_uploaded_xml_safe(incoming_data: bytes):
    return parse_safe_document(incoming_data)
