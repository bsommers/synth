using System;
using System.Security.Claims;

namespace Synth.Corpus.Csharp.Cwe306
{
    public class Negative1
    {
        public void DispatchWireTransferSafe(string targetIban, decimal amount, ClaimsPrincipal caller)
        {
            if (caller?.Identity == null || !caller.Identity.IsAuthenticated)
            {
                throw new UnauthorizedAccessException("Authentication required to execute wire transfers");
            }
            PaymentGateway.ProcessWire(targetIban, amount);
        }
    }

    internal static class PaymentGateway
    {
        public static void ProcessWire(string iban, decimal amount) { }
    }
}
