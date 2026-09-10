using System;

namespace Synth.Corpus.Csharp.Cwe352
{
    public class VulnVariant2
    {
        // Vulnerable: Email change endpoint lacks CSRF token validation
        // GOLD: CWE-352
        public void UpdateEmail(string newEmail)
        {
            ProfileManager.SetEmail(newEmail);
        }
    }

    internal static class ProfileManager
    {
        public static void SetEmail(string email) { }
    }
}
