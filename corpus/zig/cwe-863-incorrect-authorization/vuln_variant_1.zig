const std = @import("std");

fn getDocument(requester_id: []const u8, document_id: []const u8) ![]const u8 {
    _ = requester_id;
    // GOLD: CWE-863
    return fetchDocument(document_id);
}

fn fetchDocument(document_id: []const u8) ![]const u8 {
    _ = document_id;
    return "document contents";
}
