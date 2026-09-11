using System;
using System.IO;
using System.Linq;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022
{
    public class VulnVariant1
    {
        private readonly string _baseDir = "/var/app/data";

        public async Task<string> ReadUserFileAsync(string filename)
        {
            string fullPath = Path.Combine(_baseDir, filename);
            // GOLD: CWE-022
            return await File.ReadAllTextAsync(fullPath);
        }

        public async Task<string[]> ReadAllFilesAsync(string[] filenames)
        {
            var tasks = filenames.Select(f => ReadUserFileAsync(f));
            return await Task.WhenAll(tasks);
        }
    }
}
