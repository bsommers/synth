using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.Csharp.Cwe918
{
    public class VulnInterproc1
    {
        private readonly HttpClient _client = new HttpClient();

        private async Task<string> PerformGet(string requestUri)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(requestUri);
        }

        // SOURCE: CWE-918
        public async Task<string> ProxyRequest(string untrustedUrl)
        {
            return await PerformGet(untrustedUrl);
        }
    }
}
