using System;

namespace Synth.Corpus.Csharp.Cwe306
{
    public class VulnVariant1
    {
        // Vulnerable: High-value wire transfer endpoint callable by anonymous caller
        public void DispatchWireTransfer(string targetIban, decimal amount)
        {
            // GOLD: CWE-306
            PaymentGateway.ProcessWire(targetIban, amount);
        }
    }

    internal static class PaymentGateway
    {
        public static void ProcessWire(string iban, decimal amount) { }
    }
}
