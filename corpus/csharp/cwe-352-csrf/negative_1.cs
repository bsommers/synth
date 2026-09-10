using System;

namespace Synth.Corpus.Csharp.Cwe352
{
    public class Negative1
    {
        public void TransferFundsSafe(string recipient, decimal amount, string antiForgeryToken, string expectedToken)
        {
            if (string.IsNullOrEmpty(antiForgeryToken) || antiForgeryToken != expectedToken)
            {
                throw new InvalidOperationException("Anti-forgery token mismatch");
            }
            AccountService.ExecuteTransfer(recipient, amount);
        }
    }

    internal static class AccountService
    {
        public static void ExecuteTransfer(string recipient, decimal amount) { }
    }
}
