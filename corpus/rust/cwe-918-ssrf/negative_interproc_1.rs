use std::net::TcpStream;

const ALLOWED_HOSTS: &[&str] = &["images.example.com", "cdn.example.com"];

fn fetch(host: &str, port: u16) -> Result<TcpStream, String> {
    TcpStream::connect((host, port)).map_err(|e| e.to_string())
}

/// Sanitizer lives here, one hop before the sink: a host outside the allowlist never reaches it.
fn check_and_fetch(host: &str, port: u16) -> Result<TcpStream, String> {
    if !ALLOWED_HOSTS.contains(&host) {
        return Err("host not permitted".to_string());
    }
    fetch(host, port)
}

pub fn handle_preview_request(user_supplied_host: &str, port: u16) -> Result<TcpStream, String> {
    check_and_fetch(user_supplied_host, port)
}
