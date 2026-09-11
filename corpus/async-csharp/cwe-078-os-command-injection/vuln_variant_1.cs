using System;
using System.Diagnostics;
using System.Linq;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class VulnVariant1
    {
        public async Task RunCommandAsync(string commandArg)
        {
            await Task.Run(() =>
            {
                // GOLD: CWE-078
                Process.Start("/bin/sh", "-c " + commandArg);
            });
        }

        public async Task DispatchCommandsAsync(string[] commands)
        {
            var tasks = commands.Select(cmd => RunCommandAsync(cmd));
            await Task.WhenAll(tasks);
        }
    }
}
