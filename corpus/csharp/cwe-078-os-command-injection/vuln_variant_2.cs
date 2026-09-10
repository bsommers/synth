using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class VulnVariant2
    {
        public void PingHost(string host)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "ping",
                Arguments = "-c 4 " + host,
                UseShellExecute = true
            };
            // GOLD: CWE-078
            Process.Start(psi);
        }
    }
}
