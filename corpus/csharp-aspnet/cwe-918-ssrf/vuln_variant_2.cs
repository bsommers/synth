using System;
using System.IO;
using System.Net;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class WebhookController : ControllerBase
    {
        [HttpGet("webhook")]
        public string DownloadWebhook([FromQuery] string endpoint)
        {
            #pragma warning disable SYSLIB0014
            // GOLD: CWE-918
            var request = WebRequest.Create(endpoint);
            using (var response = request.GetResponse())
            using (var reader = new StreamReader(response.GetResponseStream()))
            {
                return reader.ReadToEnd();
            }
            #pragma warning restore SYSLIB0014
        }
    }
}
