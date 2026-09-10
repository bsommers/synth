using System;
using System.IO;
using System.Runtime.Serialization;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe502
{
    [ApiController]
    [Route("api/[controller]")]
    public class ComplexObjectController : ControllerBase
    {
        [HttpPost("complex-object")]
        public object ReadComplexObject()
        {
            #pragma warning disable SYSLIB0011
            var serializer = new NetDataContractSerializer();
            // GOLD: CWE-502
            return serializer.Deserialize(Request.Body);
            #pragma warning restore SYSLIB0011
        }
    }
}
