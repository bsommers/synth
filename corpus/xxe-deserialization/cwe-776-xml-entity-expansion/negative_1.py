# CWE-776 Negative: DefusedXML parser preventing recursive entity expansion
import defusedxml.ElementTree as DefusedET


def parse_xml_defused(xml_data: bytes):
    return DefusedET.fromstring(xml_data, forbid_dtd=True, forbid_entities=True)
