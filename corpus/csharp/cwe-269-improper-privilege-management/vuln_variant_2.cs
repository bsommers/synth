using System;

namespace Synth.Corpus.Csharp.Cwe269
{
    public class UserAccount
    {
        public string Role { get; set; } = "User";
    }

    public class VulnVariant2
    {
        // Vulnerable: Allows unprivileged user to assign admin role directly
        public void EscalateSelf(UserAccount account, string requestedRole)
        {
            // GOLD: CWE-269
            account.Role = requestedRole;
        }
    }
}
