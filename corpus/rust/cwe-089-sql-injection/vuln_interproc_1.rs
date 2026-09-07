struct Connection;
impl Connection {
    fn execute(&self, _query: &str) {}
}

fn run_query(conn: &Connection, query: &str) {
    // GOLD: CWE-089
    conn.execute(query);
}

fn lookup(conn: &Connection, user_id: &str) {
    run_query(conn, &format!("SELECT * FROM users WHERE id = {}", user_id));
}

pub fn handle_profile_request(conn: &Connection, user_id: &str) {
    // SOURCE: CWE-089
    lookup(conn, user_id);
}
