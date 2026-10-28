# Inter-procedural CWE-611 Negative: Ingestion caller disables external entities before helper parses
from lxml import etree


def ingest_xml_request_safe(raw_payload: bytes) -> etree._Element:
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        dtd_validation=False,
        load_dtd=False,
    )
    return _parse_xml_payload_safe(raw_payload, parser)


def _parse_xml_payload_safe(xml_bytes: bytes, parser: etree.XMLParser) -> etree._Element:
    return etree.fromstring(xml_bytes, parser=parser)
