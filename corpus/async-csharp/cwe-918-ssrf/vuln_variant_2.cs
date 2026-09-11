using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Threading;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918
{
    public class VulnVariant2
    {
        private readonly HttpClient _client = new HttpClient();

        public async Task CrawlWebhooksAsync(IEnumerable<string> endpoints, CancellationToken ct)
        {
            await Parallel.ForEachAsync(endpoints, ct, async (endpoint, token) =>
            {
                // GOLD: CWE-918
                await _client.GetAsync(endpoint, token);
            });
        }
    }
}
