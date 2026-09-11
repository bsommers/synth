using System;
using System.Net.Http;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918.Crossfile
{
    public class AsyncService
    {
        private readonly HttpClient _client = new HttpClient();

        public async Task<string> DownloadAsync(string requestUri)
        {
            // GOLD: CWE-918
            return await _client.GetStringAsync(requestUri);
        }
    }
}
