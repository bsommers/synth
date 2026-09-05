const std = @import("std");

const ALLOWED_HOSTS = [_][]const u8{ "images.example.com", "cdn.example.com" };

fn fetchPreview(allocator: std.mem.Allocator, user_supplied_host: []const u8, port: u16) !std.net.Stream {
    var allowed = false;
    for (ALLOWED_HOSTS) |host| {
        if (std.mem.eql(u8, host, user_supplied_host)) {
            allowed = true;
            break;
        }
    }
    if (!allowed) {
        return error.HostNotInAllowlist;
    }
    return std.net.tcpConnectToHost(allocator, user_supplied_host, port);
}
