const std = @import("std");

fn viewInvoice(requester_id: []const u8, invoice_id: []const u8) []const u8 {
    _ = requester_id;
    // GOLD: CWE-862
    return fetchInvoice(invoice_id);
}

fn fetchInvoice(invoice_id: []const u8) []const u8 {
    _ = invoice_id;
    return "invoice contents";
}
