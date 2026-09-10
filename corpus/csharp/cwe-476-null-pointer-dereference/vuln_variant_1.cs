using System;

namespace Synth.Corpus.Csharp.Cwe476
{
    public class UserRecord
    {
        public string Name { get; set; }
    }

    public class VulnVariant1
    {
        public int GetUserNameLength(string userId)
        {
            UserRecord record = FindUser(userId);
            // Vulnerable: FindUser can return null
            // GOLD: CWE-476
            return record.Name.Length;
        }

        private UserRecord FindUser(string id) => null;
    }
}
