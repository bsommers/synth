using System;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022
{
    public class VulnVariant2
    {
        private readonly string _storageRoot = "/mnt/storage";

        public async IAsyncEnumerable<string> StreamFileNamesAsync(StreamReader reader)
        {
            while (!reader.EndOfStream)
            {
                var line = await reader.ReadLineAsync();
                if (!string.IsNullOrEmpty(line))
                {
                    yield return line;
                }
            }
        }

        public async Task ProcessFileStreamAsync(StreamReader reader)
        {
            await foreach (var filename in StreamFileNamesAsync(reader))
            {
                string target = Path.Combine(_storageRoot, filename);
                // GOLD: CWE-022
                await File.ReadAllBytesAsync(target);
            }
        }
    }
}
