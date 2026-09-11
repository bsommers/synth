using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022
{
    public class VulnInterproc1
    {
        private readonly string _baseDir = "/var/app/reports";

        private async Task<string> LoadContentAsync(string resolvedPath)
        {
            // GOLD: CWE-022
            return await File.ReadAllTextAsync(resolvedPath);
        }

        // SOURCE: CWE-022
        public async Task<string> FetchReportAsync(string untrustedReportName)
        {
            string targetPath = Path.Combine(_baseDir, untrustedReportName);
            return await LoadContentAsync(targetPath);
        }
    }
}
