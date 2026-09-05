use std::net::TcpStream;

const ALLOWED_HOSTS: &[&str] = &["images.example.com", "cdn.example.com"];

fn fetch_preview(user_supplied_host: &str, port: u16) -> Result<TcpStream, String> {
    if !ALLOWED_HOSTS.contains(&user_supplied_host) {
        return Err(format!("host not in allowlist: {}", user_supplied_host));
    }
    TcpStream::connect((user_supplied_host, port)).map_err(|e| e.to_string())
}
