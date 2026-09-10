using System;

namespace Synth.Corpus.Csharp.Cwe287
{
    public class VulnVariant1
    {
        // Vulnerable: Client-provided admin flag accepted without verifying session credentials
        public bool AuthenticateUser(string username, bool isAdminClaimFromHeader)
        {
            // GOLD: CWE-287
            return isAdminClaimFromHeader;
        }
    }
}
