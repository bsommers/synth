const std = @import("std");

// State-changing handler with no anti-CSRF token check at all.
fn transferFunds(account_id: []const u8, amount: i64) void {
    // GOLD: CWE-352
    performTransfer(account_id, amount);
}

fn performTransfer(account_id: []const u8, amount: i64) void {
    _ = account_id;
    _ = amount;
}
