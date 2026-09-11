using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918
{
    public class VulnInterproc1
    {
        private readonly HttpClient _client = new HttpClient();

        private async Task<string> RequestEndpointAsync(string endpoint)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(endpoint);
        }

        // SOURCE: CWE-918
        public async Task<string> DispatchWebhookAsync(string untrustedWebhookUrl)
        {
            return await RequestEndpointAsync(untrustedWebhookUrl);
        }
    }
}
