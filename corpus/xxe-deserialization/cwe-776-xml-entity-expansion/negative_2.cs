// CWE-776 Negative: Safe XmlReaderSettings with DtdProcessing.Prohibit
using System.IO;
using System.Xml;

namespace XxeDeserialization.Cwe776
{
    class SafeEntityReader
    {
        public XmlDocument ParseXmlSafely(string xmlContent)
        {
            var settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                MaxCharactersFromEntities = 1024
            };
            using var stringReader = new StringReader(xmlContent);
            using var xmlReader = XmlReader.Create(stringReader, settings);
            var doc = new XmlDocument();
            doc.Load(xmlReader);
            return doc;
        }
    }
}
