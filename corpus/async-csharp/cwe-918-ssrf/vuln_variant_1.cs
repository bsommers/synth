using System;
using System.Linq;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918
{
    public class VulnVariant1
    {
        private readonly HttpClient _client = new HttpClient();

        public async Task<string> FetchUrlAsync(string targetUrl)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(targetUrl);
        }

        public async Task<string[]> FetchMultipleUrlsAsync(string[] urls)
        {
            var tasks = urls.Select(u => FetchUrlAsync(u));
            return await Task.WhenAll(tasks);
        }
    }
}
