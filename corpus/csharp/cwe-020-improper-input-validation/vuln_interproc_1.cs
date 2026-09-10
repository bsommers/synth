using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class VulnInterproc1
    {
        private bool CheckDomain(string host)
        {
            // GOLD: CWE-020
            return Regex.IsMatch(host, "trusted\\.org");
        }

        // SOURCE: CWE-020
        public bool AuthorizeHost(string untrustedHost)
        {
            return CheckDomain(untrustedHost);
        }
    }
}
