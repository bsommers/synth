# Inter-procedural CWE-776: Caller reads untrusted stream and forwards to entity expanding sink
import io
from lxml import etree


def process_incoming_stream(stream: io.BytesIO) -> etree._Element:
    # SOURCE: CWE-776
    xml_bytes = stream.read()
    return _expand_and_parse(xml_bytes)


def _expand_and_parse(xml_content: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True, huge_tree=True)
    # GOLD: CWE-776
    return etree.fromstring(xml_content, parser=parser)
