using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918
{
    public class Negative1
    {
        private readonly HttpClient _client = new HttpClient();
        private static readonly HashSet<string> AllowedHosts = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            "api.example.com",
            "data.example.com"
        };

        public async Task<string> FetchSafeResourceAsync(string requestedUrl)
        {
            if (!Uri.TryCreate(requestedUrl, UriKind.Absolute, out var uri))
            {
                throw new ArgumentException("Invalid URI format");
            }
            if (uri.Scheme != Uri.UriSchemeHttps || !AllowedHosts.Contains(uri.Host))
            {
                throw new UnauthorizedAccessException("Forbidden host destination");
            }
            return await _client.GetStringAsync(uri);
        }
    }
}
