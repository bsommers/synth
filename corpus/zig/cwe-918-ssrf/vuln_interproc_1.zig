const std = @import("std");

fn fetch(allocator: std.mem.Allocator, host: []const u8, port: u16) !std.net.Stream {
    // GOLD: CWE-918
    return std.net.tcpConnectToHost(allocator, host, port);
}

fn buildPreview(allocator: std.mem.Allocator, target: []const u8, port: u16) !std.net.Stream {
    return fetch(allocator, target, port);
}

pub fn handlePreviewRequest(allocator: std.mem.Allocator, user_supplied_host: []const u8, port: u16) !std.net.Stream {
    // SOURCE: CWE-918
    return buildPreview(allocator, user_supplied_host, port);
}
