# CWE-611: XML External Entity (XXE) Injection via lxml parser with entity resolution
from lxml import etree


def parse_user_xml(xml_content: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True)
    # GOLD: CWE-611
    return etree.fromstring(xml_content, parser=parser)
