const std = @import("std");

fn login(client_claims_authenticated: bool, username: []const u8) bool {
    _ = username;
    // GOLD: CWE-287
    return client_claims_authenticated;
}
