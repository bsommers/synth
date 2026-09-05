const std = @import("std");

const DB_PASSWORD: []const u8 = "SuperSecretPassword123!";

fn connectToDatabase() void {
    // GOLD: CWE-798
    openConnection("db.internal", DB_PASSWORD);
}

fn openConnection(host: []const u8, password: []const u8) void {
    _ = host;
    _ = password;
}
