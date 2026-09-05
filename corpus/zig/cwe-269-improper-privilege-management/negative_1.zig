const std = @import("std");

fn runAsService() !void {
    performPrivilegedSetup();
    if (!dropPrivileges()) {
        return error.FailedToDropPrivileges;
    }
    handleUntrustedRequests();
}

fn performPrivilegedSetup() void {}
fn dropPrivileges() bool {
    return true;
}
fn handleUntrustedRequests() void {}
