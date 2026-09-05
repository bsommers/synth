const std = @import("std");

fn fetchWebhook(allocator: std.mem.Allocator, user_supplied_url_host: []const u8) !std.net.Stream {
    // GOLD: CWE-918
    return std.net.tcpConnectToHost(allocator, user_supplied_url_host, 443);
}
