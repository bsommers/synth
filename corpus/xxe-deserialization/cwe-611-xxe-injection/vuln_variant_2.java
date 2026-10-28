// CWE-611: XML External Entity (XXE) Injection via unconfigured DocumentBuilder
import java.io.StringReader;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.xml.sax.InputSource;

class VulnerableXmlParser {
    Document parseXml(String untrustedXml) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        DocumentBuilder db = dbf.newDocumentBuilder();
        InputSource is = new InputSource(new StringReader(untrustedXml));
        // GOLD: CWE-611
        return db.parse(is);
    }
}
