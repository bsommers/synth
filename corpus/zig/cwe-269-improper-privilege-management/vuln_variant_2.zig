const std = @import("std");

fn runAsService() void {
    handleUntrustedRequests();
    // GOLD: CWE-269
    _ = dropPrivileges();
}

fn dropPrivileges() bool {
    return true;
}
fn handleUntrustedRequests() void {}
