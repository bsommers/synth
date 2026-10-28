# Cross-file CWE-611 Negative: XML parser component with external entities disabled
from lxml import etree


def parse_safe_document(xml_bytes: bytes) -> etree._Element:
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        dtd_validation=False,
        load_dtd=False,
    )
    return etree.fromstring(xml_bytes, parser=parser)
