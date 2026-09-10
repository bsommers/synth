using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078.NegativeCrossfile
{
    public class SystemExecutor
    {
        public void RunAction(string action)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/usr/local/bin/maintenance.sh",
                UseShellExecute = false
            };
            psi.ArgumentList.Add(action);
            Process.Start(psi);
        }
    }
}
