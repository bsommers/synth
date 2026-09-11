using System;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-020
        public async Task<bool> ProcessRedirectAsync(string targetRedirect)
        {
            return await _service.VerifyHostAsync(targetRedirect);
        }
    }
}
