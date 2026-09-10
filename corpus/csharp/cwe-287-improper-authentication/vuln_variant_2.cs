using System;

namespace Synth.Corpus.Csharp.Cwe287
{
    public class VulnVariant2
    {
        // Vulnerable: Compares plaintext password directly
        public bool ValidateCredentials(string providedPassword, string storedPassword)
        {
            // GOLD: CWE-287
            return providedPassword == storedPassword;
        }
    }
}
