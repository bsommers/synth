using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class NegativeInterproc1
    {
        private static readonly Regex DomainRegex = new Regex(
            @"^https?://([a-zA-Z0-9-]+\.)*trusted\.org(/.*)?$",
            RegexOptions.Compiled,
            TimeSpan.FromSeconds(1)
        );

        private bool CheckDomain(string host)
        {
            return DomainRegex.IsMatch(host);
        }

        public bool AuthorizeHost(string untrustedHost)
        {
            if (string.IsNullOrWhiteSpace(untrustedHost) || untrustedHost.Length > 256)
            {
                return false;
            }
            return CheckDomain(untrustedHost);
        }
    }
}
