# Cross-file CWE-611: XML parser sink resolving external entities
from lxml import etree


def parse_untrusted_document(xml_bytes: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True)
    # GOLD: CWE-611
    return etree.fromstring(xml_bytes, parser=parser)
