use std::net::TcpStream;

fn fetch_preview(user_supplied_host: &str, port: u16) -> std::io::Result<TcpStream> {
    connect_to_host(user_supplied_host, port)
}

fn connect_to_host(host: &str, port: u16) -> std::io::Result<TcpStream> {
    // GOLD: CWE-918
    TcpStream::connect((host, port))
}
