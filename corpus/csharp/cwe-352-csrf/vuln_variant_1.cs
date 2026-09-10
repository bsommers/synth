using System;

namespace Synth.Corpus.Csharp.Cwe352
{
    public class VulnVariant1
    {
        // Vulnerable: State-changing POST action without anti-forgery validation
        // GOLD: CWE-352
        public void TransferFunds(string recipient, decimal amount)
        {
            AccountService.ExecuteTransfer(recipient, amount);
        }
    }

    internal static class AccountService
    {
        public static void ExecuteTransfer(string recipient, decimal amount) { }
    }
}
