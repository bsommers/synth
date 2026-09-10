using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe502
{
    [ApiController]
    [Route("api/[controller]")]
    public class PayloadController : ControllerBase
    {
        [HttpPost("deserialize")]
        public object UnserializePayload()
        {
            #pragma warning disable SYSLIB0011
            var formatter = new BinaryFormatter();
            // GOLD: CWE-502
            return formatter.Deserialize(Request.Body);
            #pragma warning restore SYSLIB0011
        }
    }
}
