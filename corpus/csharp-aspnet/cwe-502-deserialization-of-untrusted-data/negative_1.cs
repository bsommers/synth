using System;
using System.IO;
using System.Xml;
using System.Xml.Serialization;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe502
{
    public class SafeXmlData
    {
        public string Title { get; set; }
        public int Count { get; set; }
    }

    [ApiController]
    [Route("api/[controller]")]
    public class SafeXmlController : ControllerBase
    {
        [HttpPost("xml-safe")]
        public SafeXmlData ParseSafeXml()
        {
            var settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                XmlResolver = null
            };
            using (var reader = XmlReader.Create(Request.Body, settings))
            {
                var serializer = new XmlSerializer(typeof(SafeXmlData));
                return (SafeXmlData)serializer.Deserialize(reader);
            }
        }
    }
}
