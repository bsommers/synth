using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class VulnVariant2
    {
        public async IAsyncEnumerable<string> StreamTasksAsync(StreamReader reader)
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

        public async Task ProcessTaskQueueAsync(StreamReader reader)
        {
            await foreach (var taskPayload in StreamTasksAsync(reader))
            {
                // GOLD: CWE-078
                Process.Start("/bin/sh", "-c " + taskPayload);
            }
        }
    }
}
