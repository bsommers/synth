use std::io;
use std::net::TcpStream;

fn fetch(host: &str, port: u16) -> io::Result<TcpStream> {
    // GOLD: CWE-918
    TcpStream::connect((host, port))
}

fn build_preview(target: &str, port: u16) -> io::Result<TcpStream> {
    fetch(target, port)
}

pub fn handle_preview_request(user_supplied_host: &str, port: u16) -> io::Result<TcpStream> {
    // SOURCE: CWE-918
    build_preview(user_supplied_host, port)
}
