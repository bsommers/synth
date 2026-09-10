using System;

namespace Synth.Corpus.Csharp.Cwe863
{
    public class Invoice
    {
        public string Id { get; set; }
        public string TenantId { get; set; }
        public decimal Amount { get; set; }
    }

    public class Negative1
    {
        public Invoice GetInvoiceSafe(string invoiceId, string callerTenantId)
        {
            Invoice inv = InvoiceDatabase.FindById(invoiceId);
            if (inv == null || inv.TenantId != callerTenantId)
            {
                throw new UnauthorizedAccessException("Cross-tenant access forbidden");
            }
            return inv;
        }
    }

    internal static class InvoiceDatabase
    {
        public static Invoice FindById(string id) => new Invoice { Id = id, TenantId = "tenant_xyz", Amount = 500m };
    }
}
