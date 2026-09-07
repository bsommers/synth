struct Connection;
impl Connection {
    fn execute_params(&self, _query: &str, _param: i64) {}
}

fn run_query(conn: &Connection, numeric_id: i64) {
    conn.execute_params("SELECT * FROM users WHERE id = ?", numeric_id);
}

/// Sanitizer lives here, one hop before the sink: a non-numeric id never reaches the query.
fn coerce_and_lookup(conn: &Connection, user_id: &str) -> Result<(), &'static str> {
    let numeric_id: i64 = user_id.parse().map_err(|_| "id must be numeric")?;
    run_query(conn, numeric_id);
    Ok(())
}

pub fn handle_profile_request(conn: &Connection, user_id: &str) -> Result<(), &'static str> {
    coerce_and_lookup(conn, user_id)
}
