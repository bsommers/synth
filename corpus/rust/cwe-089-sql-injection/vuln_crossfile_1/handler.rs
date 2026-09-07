mod sink;

pub struct Connection;

// The tainted query is composed here and leaves for another module.
pub fn handle_profile_request(conn: &Connection, user_id: &str) {
    // SOURCE: CWE-089
    let query = format!("SELECT * FROM users WHERE id = {}", user_id);
    sink::run_query(conn, &query);
}
