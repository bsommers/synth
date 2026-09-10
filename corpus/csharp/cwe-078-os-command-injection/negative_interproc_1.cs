using System;
using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class NegativeInterproc1
    {
        private void RunSafeDiagnostic(string host)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/bin/ping",
                UseShellExecute = false
            };
            psi.ArgumentList.Add("-c");
            psi.ArgumentList.Add("1");
            psi.ArgumentList.Add(host);
            Process.Start(psi);
        }

        public void ExecuteDiagnostic(string untrustedHost)
        {
            if (Regex.IsMatch(untrustedHost, @"^[a-zA-Z0-9\.-]+$"))
            {
                RunSafeDiagnostic(untrustedHost);
            }
        }
    }
}
