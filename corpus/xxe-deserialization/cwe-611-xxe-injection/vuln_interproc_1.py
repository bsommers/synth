# Inter-procedural CWE-611: Raw XML payload passed from ingestion caller to parser helper
from lxml import etree


def ingest_xml_request(raw_payload: bytes) -> etree._Element:
    # SOURCE: CWE-611
    payload = raw_payload
    return _parse_xml_payload(payload)


def _parse_xml_payload(xml_bytes: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True)
    # GOLD: CWE-611
    return etree.fromstring(xml_bytes, parser=parser)
