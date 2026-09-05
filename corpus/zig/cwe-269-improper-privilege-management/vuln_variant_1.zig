const std = @import("std");

fn runAsService() void {
    performPrivilegedSetup();
    _ = dropPrivileges();
    // GOLD: CWE-269
    handleUntrustedRequests();
}

fn performPrivilegedSetup() void {}
fn dropPrivileges() bool {
    return false;
}
fn handleUntrustedRequests() void {}
