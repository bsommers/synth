using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class VulnVariant3
    {
        public async Task ExecuteBatchAsync(IEnumerable<string> scripts, CancellationToken ct)
        {
            await Parallel.ForEachAsync(scripts, ct, async (script, token) =>
            {
                await Task.Yield();
                // GOLD: CWE-078
                Process.Start("/bin/bash", "-c " + script);
            });
        }
    }
}
