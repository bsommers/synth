const std = @import("std");

fn changeEmail(account_id: []const u8, new_email: []const u8) void {
    // GOLD: CWE-352
    applyEmailChange(account_id, new_email);
}

fn applyEmailChange(account_id: []const u8, new_email: []const u8) void {
    _ = account_id;
    _ = new_email;
}
