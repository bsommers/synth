const std = @import("std");

fn transferFunds(account_id: []const u8, amount: i64, submitted_token: []const u8, session_token: []const u8) !void {
    if (!std.mem.eql(u8, submitted_token, session_token)) {
        return error.InvalidCsrfToken;
    }
    performTransfer(account_id, amount);
}

fn performTransfer(account_id: []const u8, amount: i64) void {
    _ = account_id;
    _ = amount;
}
