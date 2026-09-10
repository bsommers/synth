using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class VulnVariant2
    {
        public bool ValidateEmailAddress(string rawEmail)
        {
            // Catastrophic backtracking vulnerability without regex timeout
            // GOLD: CWE-020
            return Regex.IsMatch(rawEmail, @"^([a-zA-Z0-9]+)+$");
        }
    }
}
