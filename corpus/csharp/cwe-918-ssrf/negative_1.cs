using System;
using System.Net.Http;
using System.Threading.Tasks;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe918
{
    public class Negative1
    {
        private readonly HttpClient _client = new HttpClient();
        private static readonly HashSet<string> AllowedHosts = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            "api.example.com",
            "cdn.example.com"
        };

        public async Task<string> FetchExternalResourceSafe(string targetUrl)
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
