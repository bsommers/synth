// CWE-611 Negative: Hardened DocumentBuilder with disallow-doctype-decl feature
import java.io.StringReader;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.xml.sax.InputSource;

class SafeXmlParser {
    private static final String DISALLOW_DTD = "http:" + "//apache.org/xml/features/disallow-doctype-decl";

    Document parseXmlSafe(String untrustedXml) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        dbf.setFeature(DISALLOW_DTD, true);
        dbf.setExpandEntityReferences(false);
        DocumentBuilder db = dbf.newDocumentBuilder();
        InputSource is = new InputSource(new StringReader(untrustedXml));
        return db.parse(is);
    }
}
