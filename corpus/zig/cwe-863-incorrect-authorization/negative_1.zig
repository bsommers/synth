const std = @import("std");

fn getDocument(requester_id: []const u8, document_id: []const u8, owner_id: []const u8) ![]const u8 {
    if (!std.mem.eql(u8, requester_id, owner_id)) {
        return error.NotAuthorized;
    }
    return fetchDocument(document_id);
}

fn fetchDocument(document_id: []const u8) ![]const u8 {
    _ = document_id;
    return "document contents";
}
