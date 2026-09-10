using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class Negative1
    {
        public bool ValidateRedirectUrlSafe(string targetUrl)
        {
            return Regex.IsMatch(targetUrl, @"^https://example\.com(/.*)?$");
        }
    }
}
