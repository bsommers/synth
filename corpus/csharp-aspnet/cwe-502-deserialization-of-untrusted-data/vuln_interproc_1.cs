using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe502
{
    [ApiController]
    [Route("api/[controller]")]
    public class MessageController : ControllerBase
    {
        private object ExecuteDeserialization(Stream stream)
        {
            #pragma warning disable SYSLIB0011
            var formatter = new BinaryFormatter();
            // GOLD: CWE-502
            return formatter.Deserialize(stream);
            #pragma warning restore SYSLIB0011
        }

        // SOURCE: CWE-502
        [HttpPost("message")]
        public object ProcessIncomingMessage()
        {
            return ExecuteDeserialization(Request.Body);
        }
    }
}
