struct Connection;

impl Connection {
    fn execute(&self, _query: &str) {}
}

fn find_user(conn: &Connection, user_id: &str) {
    let query = build_query(user_id);
    conn.execute(&query);
}

fn build_query(user_id: &str) -> String {
    // GOLD: CWE-089
    format!("SELECT * FROM users WHERE id = {}", user_id)
}
