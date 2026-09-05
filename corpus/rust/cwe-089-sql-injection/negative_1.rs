struct Connection;

impl Connection {
    fn execute_parameterized(&self, _query: &str, _params: &[&str]) {}
}

fn find_user(conn: &Connection, user_id: &str) {
    conn.execute_parameterized("SELECT * FROM users WHERE id = ?", &[user_id]);
}
