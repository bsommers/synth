using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class VulnVariant1
    {
        public bool ValidateRedirectUrl(string targetUrl)
        {
            // GOLD: CWE-020
            return Regex.IsMatch(targetUrl, "example\\.com");
        }
    }
}
