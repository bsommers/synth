# CWE-776: XML Entity Expansion (Billion Laughs / Exponential Expansion) via huge_tree
from lxml import etree


def parse_xml_entity_expansion(xml_data: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True, huge_tree=True)
    # GOLD: CWE-776
    return etree.fromstring(xml_data, parser=parser)
