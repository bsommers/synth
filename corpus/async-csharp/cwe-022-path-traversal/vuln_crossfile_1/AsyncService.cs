using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022.Crossfile
{
    public class AsyncService
    {
        public async Task<string> ReadFileAsync(string filePath)
        {
            // GOLD: CWE-022
            return await File.ReadAllTextAsync(filePath);
        }
    }
}
