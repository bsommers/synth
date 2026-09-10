using System;
using System.Net.Http;
using System.Threading.Tasks;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeResourceController : ControllerBase
    {
        private readonly HttpClient _client = new HttpClient();
        private static readonly HashSet<string> AllowedHosts = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            "api.example.com",
            "cdn.example.com"
        };

        [HttpGet("fetch-safe")]
        public async Task<string> FetchExternalResourceSafe([FromQuery] string targetUrl)
        {
            if (Uri.TryCreate(targetUrl, UriKind.Absolute, out var uri) &&
                (uri.Scheme == Uri.UriSchemeHttps) &&
                AllowedHosts.Contains(uri.Host))
            {
                return await _client.GetStringAsync(uri);
            }
            throw new ArgumentException("Forbidden host destination");
        }
    }
}
