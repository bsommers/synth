// CWE-776: XML Entity Expansion via unlimited MaxCharactersFromEntities in XmlReaderSettings
using System.IO;
using System.Xml;

namespace XxeDeserialization.Cwe776
{
    class VulnerableEntityExpander
    {
        public XmlDocument ParseXmlWithExpansion(string xmlContent)
        {
            var settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Parse,
                MaxCharactersFromEntities = 0
            };
            using var stringReader = new StringReader(xmlContent);
            using var xmlReader = XmlReader.Create(stringReader, settings);
            var doc = new XmlDocument();
            // GOLD: CWE-776
            doc.Load(xmlReader);
            return doc;
        }
    }
}
