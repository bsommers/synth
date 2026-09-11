using System;
using System.Diagnostics;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class Negative1
    {
        public async Task SafeExecutePingAsync(string targetHost)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/bin/ping",
                UseShellExecute = false
            };
            psi.ArgumentList.Add("-c");
            psi.ArgumentList.Add("1");
            psi.ArgumentList.Add(targetHost);

            await Task.Run(() =>
            {
                using (var proc = Process.Start(psi))
                {
                    proc?.WaitForExit();
                }
            });
        }
    }
}
