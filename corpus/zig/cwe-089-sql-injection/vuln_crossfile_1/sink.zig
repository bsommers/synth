extern fn dbExec(query: [*:0]const u8) c_int;

// Receives an already-composed query, so this file alone looks unremarkable.
pub fn runQuery(query: [*:0]const u8) c_int {
    // GOLD: CWE-089
    return dbExec(query);
}
