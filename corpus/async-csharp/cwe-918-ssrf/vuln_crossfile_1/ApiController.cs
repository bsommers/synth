using System;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe918.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-918
        public async Task<string> HandleDownloadRequestAsync(string userUrl)
        {
            return await _service.DownloadAsync(userUrl);
        }
    }
}
