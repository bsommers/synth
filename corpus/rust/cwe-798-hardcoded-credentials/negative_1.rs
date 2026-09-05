use std::env;

fn connect(dsn_prefix: &str) -> Result<String, &'static str> {
    let password = env::var("DB_PASSWORD").map_err(|_| "DB_PASSWORD environment variable not set")?;
    Ok(format!("{}{}", dsn_prefix, password))
}
