using System;

namespace Synth.Corpus.Csharp.Cwe862
{
    public class VulnVariant1
    {
        // Vulnerable: Deletes user record without checking if caller has admin authorization
        public void DeleteUser(string targetUserId)
        {
            // GOLD: CWE-862
            DatabaseService.RemoveUser(targetUserId);
        }
    }

    internal static class DatabaseService
    {
        public static void RemoveUser(string id) { }
    }
}
