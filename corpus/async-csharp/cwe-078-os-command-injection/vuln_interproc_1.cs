using System;
using System.Diagnostics;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class VulnInterproc1
    {
        private async Task InvokeShellAsync(string shellCommand)
        {
            await Task.Yield();
            // GOLD: CWE-078
            Process.Start("/bin/sh", shellCommand);
        }

        // SOURCE: CWE-078
        public async Task ExecuteScriptAsync(string untrustedArgument)
        {
            string fullCommand = "-c run_tool.sh " + untrustedArgument;
            await InvokeShellAsync(fullCommand);
        }
    }
}
