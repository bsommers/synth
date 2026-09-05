struct Connection;

impl Connection {
    fn execute(&self, _query: &str) {}
}

fn find_user(conn: &Connection, user_id: &str) {
    // GOLD: CWE-089
    conn.execute(&("SELECT * FROM users WHERE id = ".to_string() + user_id));
}
