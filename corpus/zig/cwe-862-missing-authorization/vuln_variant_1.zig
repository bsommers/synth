const std = @import("std");

fn deleteAccount(account_id: []const u8) void {
    // GOLD: CWE-862
    performDelete(account_id);
}

fn performDelete(account_id: []const u8) void {
    _ = account_id;
}
