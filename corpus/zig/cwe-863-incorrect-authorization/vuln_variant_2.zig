const std = @import("std");

fn deleteComment(requester_id: []const u8, comment_id: []const u8) !void {
    _ = requester_id;
    if (!commentExists(comment_id)) {
        return error.CommentNotFound;
    }
    // GOLD: CWE-863
    performDelete(comment_id);
}

fn commentExists(comment_id: []const u8) bool {
    _ = comment_id;
    return true;
}
fn performDelete(comment_id: []const u8) void {
    _ = comment_id;
}
