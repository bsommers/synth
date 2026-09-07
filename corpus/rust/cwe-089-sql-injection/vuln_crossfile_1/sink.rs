use super::Connection;

impl Connection {
    fn execute(&self, _query: &str) {}
}

// Receives an already-composed query, so this module alone looks unremarkable.
pub fn run_query(conn: &Connection, query: &str) {
    // GOLD: CWE-089
    conn.execute(query);
}
