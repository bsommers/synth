using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-502
        public async Task<object> ImportConfigurationAsync(byte[] untrustedBlob)
        {
            return await _service.UnpackObjectAsync(untrustedBlob);
        }
    }
}
