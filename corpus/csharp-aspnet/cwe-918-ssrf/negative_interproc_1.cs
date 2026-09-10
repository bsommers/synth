using System;
using System.Net.Http;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeProxyController : ControllerBase
    {
        private readonly HttpClient _client = new HttpClient();

        private async Task<string> PerformGet(Uri validatedUri)
        {
            return await _client.GetStringAsync(validatedUri);
        }

        [HttpGet("proxy-safe")]
        public async Task<string> ProxyRequest([FromQuery] string untrustedUrl)
        {
            if (Uri.TryCreate(untrustedUrl, UriKind.Absolute, out var uri) &&
                uri.Scheme == Uri.UriSchemeHttps &&
                uri.Host == "api.trustedservice.com")
            {
                return await PerformGet(uri);
            }
            throw new ArgumentException("Untrusted target URI");
        }
    }
}
