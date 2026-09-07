const std = @import("std");

extern fn dbExecParams(query: [*:0]const u8, param: i64) c_int;

fn runQuery(param: i64) c_int {
    return dbExecParams("SELECT * FROM users WHERE id = ?", param);
}

/// Sanitizer lives here, one hop before the sink: a non-numeric id never reaches the query.
fn coerceAndLookup(user_id: []const u8) !c_int {
    const numeric_id = try std.fmt.parseInt(i64, user_id, 10);
    return runQuery(numeric_id);
}

pub fn handleProfileRequest(user_id: []const u8) !c_int {
    return coerceAndLookup(user_id);
}
