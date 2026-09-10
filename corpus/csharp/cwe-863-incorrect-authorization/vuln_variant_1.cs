using System;

namespace Synth.Corpus.Csharp.Cwe863
{
    public class Invoice
    {
        public string Id { get; set; }
        public string TenantId { get; set; }
        public decimal Amount { get; set; }
    }

    public class VulnVariant1
    {
        // Vulnerable IDOR: Fetches invoice by ID without checking caller tenancy
        public Invoice GetInvoice(string invoiceId, string callerTenantId)
        {
            Invoice inv = InvoiceDatabase.FindById(invoiceId);
            // GOLD: CWE-863
            return inv;
        }
    }

    internal static class InvoiceDatabase
    {
        public static Invoice FindById(string id) => new Invoice { Id = id, TenantId = "tenant_xyz", Amount = 500m };
    }
}
