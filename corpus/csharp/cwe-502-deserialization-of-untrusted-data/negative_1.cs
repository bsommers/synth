using System;
using System.IO;
using System.Xml;
using System.Xml.Serialization;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class SafeXmlData
    {
        public string Title { get; set; }
        public int Count { get; set; }
    }

    public class Negative1
    {
        public SafeXmlData ParseSafeXml(Stream xmlStream)
        {
            var settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                XmlResolver = null
            };
            using (var reader = XmlReader.Create(xmlStream, settings))
            {
                var serializer = new XmlSerializer(typeof(SafeXmlData));
                return (SafeXmlData)serializer.Deserialize(reader);
            }
        }
    }
}
