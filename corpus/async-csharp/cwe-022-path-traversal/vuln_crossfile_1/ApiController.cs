using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();
        private readonly string _uploadDir = "/var/www/uploads";

        // SOURCE: CWE-022
        public async Task<string> DownloadUserFileAsync(string requestedFile)
        {
            string combined = Path.Combine(_uploadDir, requestedFile);
            return await _service.ReadFileAsync(combined);
        }
    }
}
