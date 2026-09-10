using System;

namespace Synth.Corpus.Csharp.Cwe306
{
    public class VulnVariant2
    {
        // Vulnerable: Modifies core billing preferences without authenticating the requesting user
        public void UpdateBillingAddress(string accountId, string newAddress)
        {
            // GOLD: CWE-306
            BillingService.UpdateRecord(accountId, newAddress);
        }
    }

    internal static class BillingService
    {
        public static void UpdateRecord(string id, string address) { }
    }
}
