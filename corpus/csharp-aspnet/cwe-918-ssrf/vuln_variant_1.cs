using System;
using System.Net.Http;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class ResourceController : ControllerBase
    {
        private readonly HttpClient _client = new HttpClient();

        [HttpGet("fetch")]
        public async Task<string> FetchExternalResource([FromQuery] string userUrl)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(userUrl);
        }
    }
}
