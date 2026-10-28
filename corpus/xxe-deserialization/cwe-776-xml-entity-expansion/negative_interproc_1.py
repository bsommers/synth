# Inter-procedural CWE-776 Negative: Caller enforces entity prohibition before helper parses
import io
import defusedxml.ElementTree as DefusedET


def process_incoming_stream_safe(stream: io.BytesIO):
    xml_bytes = stream.read()
    return _parse_defused(xml_bytes)


def _parse_defused(xml_content: bytes):
    return DefusedET.fromstring(xml_content, forbid_dtd=True, forbid_entities=True)
