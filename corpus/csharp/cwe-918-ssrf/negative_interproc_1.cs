using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.Csharp.Cwe918
{
    public class NegativeInterproc1
    {
        private readonly HttpClient _client = new HttpClient();

        private async Task<string> PerformGet(Uri validatedUri)
        {
            return await _client.GetStringAsync(validatedUri);
        }

        public async Task<string> ProxyRequest(string untrustedUrl)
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
