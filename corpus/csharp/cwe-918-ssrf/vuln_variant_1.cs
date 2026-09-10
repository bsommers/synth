using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.Csharp.Cwe918
{
    public class VulnVariant1
    {
        private readonly HttpClient _client = new HttpClient();

        public async Task<string> FetchExternalResource(string userUrl)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(userUrl);
        }
    }
}
