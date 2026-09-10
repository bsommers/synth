using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class Negative1
    {
        public void RunSystemStatus()
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/usr/bin/uptime",
                UseShellExecute = false
            };
            Process.Start(psi);
        }
    }
}
