const std = @import("std");

fn deleteAccount(caller_id: []const u8, account_id: []const u8, caller_is_admin: bool) !void {
    if (!caller_is_admin and !std.mem.eql(u8, caller_id, account_id)) {
        return error.NotAuthorized;
    }
    performDelete(account_id);
}

fn performDelete(account_id: []const u8) void {
    _ = account_id;
}
