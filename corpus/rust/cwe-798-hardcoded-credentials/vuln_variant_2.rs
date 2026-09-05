fn connect(dsn_prefix: &str) -> String {
    format!("{}{}", dsn_prefix, db_password())
}

fn db_password() -> &'static str {
    // GOLD: CWE-798
    "hunter2_placeholder_password"
}
