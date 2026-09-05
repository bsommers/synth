// GOLD: CWE-798
const DB_PASSWORD: &str = "hunter2_placeholder_password";

fn connect(dsn_prefix: &str) -> String {
    format!("{}{}", dsn_prefix, DB_PASSWORD)
}
