const std = @import("std");

fn fetchPreview(allocator: std.mem.Allocator, user_supplied_host: []const u8, port: u16) !std.net.Stream {
    // GOLD: CWE-918
    return std.net.tcpConnectToHost(allocator, user_supplied_host, port);
}
