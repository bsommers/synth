using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022
{
    public class NegativeInterproc1
    {
        private readonly string _baseDir = "/var/app/reports";

        private async Task<string> LoadContentAsync(string path)
        {
            return await File.ReadAllTextAsync(path);
        }

        public async Task<string> FetchSafeReportAsync(string untrustedReportName)
        {
            string safeBase = Path.GetFullPath(_baseDir);
            string fullPath = Path.GetFullPath(Path.Combine(safeBase, untrustedReportName));
            if (!fullPath.StartsWith(safeBase + Path.DirectorySeparatorChar))
            {
                throw new UnauthorizedAccessException("Path traversal detected");
            }
            return await LoadContentAsync(fullPath);
        }
    }
}
