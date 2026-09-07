const std = @import("std");

const ALLOWED_HOSTS = [_][]const u8{ "images.example.com", "cdn.example.com" };

fn fetch(allocator: std.mem.Allocator, host: []const u8, port: u16) !std.net.Stream {
    return std.net.tcpConnectToHost(allocator, host, port);
}

/// Sanitizer lives here, one hop before the sink: a host outside the allowlist never reaches it.
fn checkAndFetch(allocator: std.mem.Allocator, host: []const u8, port: u16) !std.net.Stream {
    for (ALLOWED_HOSTS) |allowed| {
        if (std.mem.eql(u8, allowed, host)) {
            return fetch(allocator, host, port);
        }
    }
    return error.HostNotInAllowlist;
}

pub fn handlePreviewRequest(allocator: std.mem.Allocator, user_supplied_host: []const u8, port: u16) !std.net.Stream {
    return checkAndFetch(allocator, user_supplied_host, port);
}
