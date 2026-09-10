using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class VulnInterproc1
    {
        private void RunShell(string cmd)
        {
            // GOLD: CWE-078
            Process.Start("/bin/sh", cmd);
        }

        // SOURCE: CWE-078
        public void ExecuteDiagnostic(string untrustedParam)
        {
            string cmd = "-c 'traceroute " + untrustedParam + "'";
            RunShell(cmd);
        }
    }
}
