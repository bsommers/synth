const std = @import("std");

const API_KEY: []const u8 = "sk_live_51Hxxxxxxxxxxxxxxxxxxxxxxxxx";

fn connectToApi() void {
    // GOLD: CWE-798
    authenticate(API_KEY);
}

fn authenticate(key: []const u8) void {
    _ = key;
}
