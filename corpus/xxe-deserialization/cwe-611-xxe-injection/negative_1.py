# CWE-611 Negative: Safe XML parsing with entity resolution and network disabled
from lxml import etree


def parse_user_xml_safe(xml_content: bytes) -> etree._Element:
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        dtd_validation=False,
        load_dtd=False,
    )
    return etree.fromstring(xml_content, parser=parser)
