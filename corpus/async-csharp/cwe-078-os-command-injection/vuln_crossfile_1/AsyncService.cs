using System;
using System.Diagnostics;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078.Crossfile
{
    public class AsyncService
    {
        public async Task ExecuteSystemCommandAsync(string commandPayload)
        {
            await Task.Yield();
            // GOLD: CWE-078
            Process.Start("/bin/bash", commandPayload);
        }
    }
}
