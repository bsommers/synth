using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918
{
    public class NegativeInterproc1
    {
        private readonly HttpClient _client = new HttpClient();
        private static readonly HashSet<string> AllowedHosts = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            "partner.example.com"
        };

        private async Task<string> RequestEndpointAsync(string verifiedUrl)
        {
            return await _client.GetStringAsync(verifiedUrl);
        }

        public async Task<string> DispatchSafeWebhookAsync(string untrustedUrl)
        {
            if (!Uri.TryCreate(untrustedUrl, UriKind.Absolute, out var uri))
            {
                throw new ArgumentException("Invalid URI");
            }
            if (uri.Scheme != Uri.UriSchemeHttps || !AllowedHosts.Contains(uri.Host))
            {
                throw new UnauthorizedAccessException("Destination not permitted");
            }
            return await RequestEndpointAsync(untrustedUrl);
        }
    }
}
