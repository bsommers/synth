using System;
using System.Net.Http;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class ProxyController : ControllerBase
    {
        private readonly HttpClient _client = new HttpClient();

        private async Task<string> PerformGet(string requestUri)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(requestUri);
        }

        [HttpGet("proxy")]
        // SOURCE: CWE-918
        public async Task<string> ProxyRequest([FromQuery] string untrustedUrl)
        {
            return await PerformGet(untrustedUrl);
        }
    }
}
